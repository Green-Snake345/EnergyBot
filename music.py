import disnake
from disnake.ext import commands
import wavelink
import humanize
import datetime

class Music(commands.Cog):
    def __init__(self, bot):
        self.bot=bot
        async def start_nodes(self):
            await self.bot.wait_until_ready()
            await self.bot.wavelink.initiate_node(
                host='127.0.0.1',
                port="2333",
                password="youshallnotpass",
                region="russia")
        self.bot.loop.create_task(start_nodes(self))
        if not hasattr(self.bot, 'wavelink'):
            self.bot.wavelink=wavelink.Client(bot=self.bot)            
            self.bot.loop.create_task(start_nodes(self))
        async def setup_hook(self):
            nodes=[wavelink.Node(host='127.0.0.1', password='youshallnotpass', region='russia')]
            await wavelink.Pool.connect(nodes=nodes, client=self, cache_capacity=None)
    @commands.Cog.listener()
    async def on_ready(self):
        print("Модуль {} загружен".format(self.__class__.__name__))


    @commands.Cog.listener()
    async def on_wavelink_node_ready(self, payload:wavelink.NodeReadyEventPayload):
        print(f"Узел подключён: {payload.node} | Возобновлено: {payload.resumed}")

    
    @commands.Cog.listener()
    async def on_wavelink_track_start(self, payload: wavelink.TrackStartEventPayload):
        embed=disnake.Embed(
        title=f"Сейчас играет: {payload.track.title}",
        description=f"Длина: {MusicService.mil_to_time(payload.track.length)}\nСсылка: {}",
        colour=000000
        )
        if payload.track.artwork:
           embed.set_image(url=payload.track.artwork)
           await ctx.send(embed=embed)

    
    @commands.Cog.listener()
    async def on_wavelink_track_end(self, payload:wavelink.TrackEndEventPayload):   
        print(f'Трек {payload.track.title} завершён')
        if len(self.player.queue):
            track=self.player.queue.get()
            await self.player.play(track, start=track.pass_sec*1000)

    
    @commands.Cog.listener()
    async def on_wavelink_inactive_player(self, payload:wavelink.Player):
        print('Отключено из-за неактивности')
        await self.stop(None)

    
    @commands.command()
    async def join(self, ctx, channel:disnake.VoiceChannel):
        if isinstance(ctx.channel, disnake.DMChannel):
            return
        if channel is None:
            channel=ctx.author.voice.channel
        node=await self.bot.wavelink.get_node()
        player=node.get_player(ctx.guild)
        if player is not None:
            if player.is_connected():
                return await ctx.send(
                "Я уже нахожусь в голосовом канале")
            await player.connect(channel.id)
            await ctx.message.add_reaction('🎵')
            await ctx.send(
            f"Подключён к голосовому каналу {channel.mention}")

        
        @commands.command()
        async def leave(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if player is not None:
                if not player.is_connected():
                    return await ctx.send(
                    "Я не нахожусь в голосовом канале")
                await player.disconnect()
                await ctx.send(
                "Отключился от голосового канала")

        
        @commands.command()
        async def play(self, ctx, *, search:str=None):
            try:
                if not ctx.author.voice:
                    return await ctx.send(
                    "Вы должны присоединиться к голосовому каналу, чтобы начать прослушивание музыки")
            except wavelink.NoNodesAvailable as error:
                   return await ctx.send(
                   "Упс...Кажется, нет доступных музыкальных серверов, повторите попытку позже или обратитесь на сервер поддержки")
            
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            service_blacklist={"www.youtube.com", "twitch.tv", "www.deezer.com", "www.jango.com"}
            if any(service in search for service in service_blacklist):
                return await ctx.send(
                "Данный сервис не поддерживается, используйте другой")
            if not player.is_connected:
                await ctx.invoke(self.join)
            track=await node.get_tracks(search)
            if not track:
                return await ctx.send(
                "Трек не найден")
            if not search:
                return await ctx.send(
                "По вашему запросу ничего не найдено")
            if search is None:
               return await ctx.send(
               "Укажите запрос")
            
            await player.play(track)
            await ctx.message.add_reaction('🎸')
            await ctx.send(
            f"Играет: {track.title}")

        
        @commands.command()
        async def pause(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                    "Я не нахожусь в голосовом канале")
            if not player.is_playing:
                return await ctx.send(
                "Ничего не играет")
            await player.pause()
            await ctx.message.add_reaction('⏸️')
            await ctx.send(
            "Музыка поставлена на паузу")

        
        @commands.command()
        async def resume(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.is_paused:
                return await ctx.send(
                "Музыка не поставлена на паузу")
            await player.resume()
            await ctx.message.add_reaction('⏯️')
            await ctx.send(
            "Музыка возобновлена")

        
        @commands.command()
        async def stop(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.is_stopped:
                return await ctx.send(
                "Музыка не остановлена")
            await player.stop()
            await ctx.message.add_reaction('⛔️')
            await ctx.send(
            "Музыка остановлена")

        
        @commands.command()
        async def volume(self, ctx, vol:int=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            try:
               vol=int(vol)
            except ValueError:
                return await ctx.send(
                "Объём должен быть числом")
            if vol not in range(0, 101):
               return await ctx.send(
               "Громкость может находиться только в диапазоне 0-100")
            if vol is None:
               return await ctx.send(
               "Укажите громкость")
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            await player.set_volume(vol)
            await ctx.message.add_reaction('📶')
            await ctx.send(
            f"Громкость установлена на {volume}%")

        
        @commands.command()
        async def skip(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send("Я не нахожусь в голосовом канале")
            if not player.is_playing:
                return await ctx.send(
                    "Ничего не играет")
            await player.skip()
            await ctx.message.add_reaction('➡️')
            await ctx.send(
            "Текущий трек пропущен")

        
        @commands.command()
        async def queue(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.is_playing:
                return await ctx.send(
                    "Ничего не играет")
            await ctx.send(
            f"Очередь: {','.join([track.title for track in player.queue])}")

        
        @commands.command()
        async def remove(self, ctx, index:int=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.is_playing:
                return await ctx.send(
                    "Ничего не играет")
            if index > len(player.queue):
                return await ctx.send(
                "Трек не найден")
            if index is None:
               return await ctx.send(
               "Укажите индекс")
            track=player.queue[index]
            player.queue.remove(track)
            await ctx.message.add_reaction('🗑')
            await ctx.send(
            f"Трек {track.title} удалён из очереди")

        
        @commands.command()
        async def add(self, ctx, index:int=None, *, search:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.is_playing:
                return await ctx.send(
                    "Ничего не играет")
            if index is None:
               return await ctx.send(
               "Укажите индекс")
            if search is None:
               return await ctx.send(
               "Укажите запрос")
            track=await node.get_tracks(search)
            if not track:
                return await ctx.send(
                "Трек не найден")
            try:
               track=player.queue[index]
               player.queue.insert(index, track)
               await ctx.message.add_reaction('✅')
               await ctx.send(
               f"Трек {track.title} добавлен в очередь")
            except IndexError:
                await ctx.send(
                "Неверный индекс")

        
        @commands.command()
        async def delete(self, ctx, index:int=None, *, search:str=None):
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.is_playing:
                return await ctx.send(
                "Ничего не играет")
            if index is None:
               return await ctx.send(
               "Укажите индекс")
            if search is None:
               return await ctx.send(
               "Укажите запрос")
            track=await node.get_tracks(search)
            if not track:
                return await ctx.send(
                "Трек не найден")
            try:
                track=player.queue[index]
                player.queue.remove(track)
                await ctx.message.add_reaction('🗑')
                await ctx.send(
                f"Трек {track.title} удалён из очереди")
            except IndexError:
                await ctx.send(
                "Неверный индекс")

        
        @commands.command()
        async def lyrics(self, ctx, *, search:str=None):
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.is_playing:
                return await ctx.send(
                "Ничего не играет")
            lyrics=await player.lyrics(search)
            if not lyrics:
                return await ctx.send(
                "Ничего не найдено")
            await ctx.message.add_reaction('📃')
            await ctx.send(
            f"Текст песни {search.title}|{lyrics.url}")

        
        @commands.command()
        async def shuffle(self, ctx):
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.is_playing:
                return await ctx.send(
                "Ничего не играет")
            player.queue.shuffle()
            await ctx.message.add_reaction('🔄')
            await ctx.send(
            "Очередь перемешана")
            
        @commands.command()
        async def np(self, ctx):
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.is_playing:
                return await ctx.send(
                "Ничего не играет")
            await ctx.send(
            f"Сейчас играет: {player.track.title}")

        
        @commands.command()
        async def playlist(self, ctx, *, search:str=None):
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.is_playing:
                return await ctx.send(
                "Ничего не играет")
            if search is None:
               return await ctx.send(
               "Укажите запрос")
            tracks=await node.get_tracks(search)
            if not tracks:
                return await ctx.send(
                "Трек не найден")
            player.queue.extend(tracks)
            await ctx.send(
            f"Плейлист {search} добавлен в очередь")

        
        @commands.command()
        async def add_playlist(self, ctx, *, search:str=None):
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.is_playing:
                return await ctx.send(
                "Ничего не играет")
            if search is None:
               return await ctx.send(
               "Укажите запрос")
            tracks=await node.get_tracks(search)
            if not tracks:
                return await ctx.send(
                "Трек не найден")
            player.queue.extend(tracks)
            await ctx.send(
            f"Плейлист {search} добавлен")

        
        @commands.command()
        async def remove_playlist(self, ctx, *, search:str=None):
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.is_playing:
                return await ctx.send(
                "Ничего не играет")
            if search is None:
                return await ctx.send(
               "Укажите запрос")
            tracks=await node.get_tracks(search)
            if not tracks:
                return await ctx.send(
                "Трек не найден")
            player.queue.remove(tracks)
            await ctx.send(
            f"Плейлист {search} удалён")

        
        @commands.command()
        async def clear_playlist(self, ctx):
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.is_playing:
                return await ctx.send(
                "Ничего не играет")
            player.queue.clear()
            await ctx.message.add_reaction('🧹')
            await ctx.send(
            "Плейлист очищен")

        
        @commands.command()
        async def promote(self, ctx, position:int=None):
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.queue:
                return await ctx.send(
                "Очередь пуста")
            if position < 1 or position > len(player.queue):
                return await ctx.send(
                "Некорректный номер трека")
            if position is None:
               return await ctx.send(
               "Укажите позицию")
            track=player.queue[position - 1]
            player.queue.remove(track)
            player.queue.insert(0, track)
            await ctx.message.add_reaction('➡️')
            await ctx.send(
            f"Трек {track.title} продвинут в начало очереди")

        
        @commands.command()
        async def current(self, ctx):
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.current:
                return await ctx.send(
                "Сейчас ничего не играет")
            track=player.current
            await ctx.send(
            f"Сейчас играет: {track.title} ({track.uri})")
            if hasattr(ctx, 'last_message'):
                try:
                    await ctx.last_message.delete()
                except Exception as error:
                    await ctx.send(f"Не удалось удалить предыдущее сообщение: {error}")
                ctx.last_message=await ctx.send(
                f"Сейчас играет: {track.title} ({track.uri})")

        
        @commands.command()
        async def repeat(ctx, mode:str=None):
            valid_modes=['Этот', 'Все', 'Выключено']
            if mode not in valid_modes:
                return await ctx.send(
                "Недопустимый режим! Используйте: этот, все, выключено")
            if mode is None:
               return await ctx.send(
               "Укажите режим")
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if mode == 'Этот':
                player.repeat_mode='Этот'
                await ctx.send(
                "Режим повторения установлен на: повтор текущей композиции")
            elif mode == 'Все':
                player.repeat_mode='Все'
                await ctx.send(
                "Режим повторения установлен на: повтор всей очереди")
            elif mode == 'Выключено':
                player.repeat_mode=None
                await ctx.message.add_reaction('⚙️')
                await ctx.send(
                "Режим повторения отключен")
                
        
        @commands.command()
        async def restart(ctx):
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.is_paused:
                return await ctx.send(
                "Музыка не на паузе")
            await player.set_pause(False)
            await ctx.send(
            "Музыка снова играет")

        
        @commands.command()
        async def search(self, ctx, *, query: str):
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.is_playing:
                return await ctx.send(
                "Ничего не играет")
            track=await node.get_tracks(query)
            if not track:
                return await ctx.send(
                "Трек не найден")
            track=track
            await ctx.message.add_message('🔍')
            await ctx.send(
            f"Найден трек: {track.title}\\nСсылка: {track.url}")

    
        @commands.command()
        async def rewind(ctx, position:int=None):
            if position is None:
               return await ctx.send(
               "Укажите позицию")
            if not position:
                return await ctx.send(
                "Позиция не найдена")
            node=await self.bot.wavelink.get_node()
            player=node.get_player(ctx.guild)
            if not player.is_connected:
                return await ctx.send(
                "Я не нахожусь в голосовом канале")
            if not player.is_playing:
                return await ctx.send(
                "Ничего не играет")
            if position < 0:
               return await ctx.send(
               "Некорректная позиция")
            player.rewind(position * 1000)
            await ctx.message.add_reaction('')
            await ctx.send(
            f"Трек перемотан на {position} секунд назад")


        @commands.command()
        async def seek(self, ctx, time:str=None):
            try:
               node=await self.bot.wavelink.get_node()
               player=node.get_player(ctx.guild)
               if time is None:
                  return await ctx.send(
                  "Укажите время")
               if not time:
                   return await ctx.send(
                   "Время не найдено")
               if not player.is_connected:
                   return await ctx.send(
                   "Я не нахожусь в голосовом канале")
               if not player.is_playing:
                   return await ctx.send(
                   "Ничего не играет")
            except Exception:
                return await ctx.send(
        "Не удалось определить время, пожалуйста, используйте правильный формат! И убедитесь, что оно указано не в отрицательных значениях")
            as_milli=time*1000
            if as_milli > player.current.duration:
               return await ctx.send(
               "Эта продолжительность больше, чем продолжительность песни")
            if int(time) < 0:
               return await ctx.send(
               "Некорректное время")
            player.seek(as_milli)
            await ctx.send(
            f"Трек перемотан на {position} секунд" % await self.pretty_convert(int(seconds)),)


@commands.command()
async def loop(self, ctx):
     node=await self.bot.wavelink.get_node()
     player=node.get_player(ctx.guild)
     if not player.is_connected:
         return await ctx.send(
        "Я не нахожусь в голосовом канале")
     if not player.is_playing:
         return await ctx.send(
         "Ничего не играет")
     if not player.repeat:
         player.repeat=True
         await ctx.send(
         "Повтор включён")
         await ctx.message.add_reaction('🔁')
     else:
        player.repeat=False
        await ctx.send(
        "Повтор выключен")
        await ctx.message.add_reaction('🔂')


@commands.command()
async def musicinfo(self, ctx):
    node=self.bot.wavelink
    used=humanize.naturalsize(node.stats.memory_used)
    total=humanize.naturalsize(node.stats.memory_allocated)
    free=humanize.naturalsize(node.stats.memory_free)
    cpu=node.stats.cpu_cores
    fmt=f"WaveLink: `{wavelink.__version__}`\n"
    f"{len(self.bot.wavelink.players)} игроки распределены по узлам\n"
    f"{node.stats.players} игроки распределены по серверу\n"
    f"`{node.stats.playing_players}` игроки играют на сервере\n\n"
    f"Серверная память: {used}/{total} | ({free} бесплатно)\n"
    f"Центральный процессор сервера: {cpu}\n"
    f"Время безотказной работы сервера: {datetime.timedelta(milliseconds=node.stats.uptime)}\n"
    f"Подключённый к {len(self.bot.wavelink.node)} узлам\n"
    f"Наилучший доступный узел: {self.bot.wavelink.get_best_node().__repr__()}"
    await ctx.send(fmt)

@commands.command()
async def forward(self, ctx, seconds: int=None):
    if seconds is None or seconds < 0:
       return await ctx.send(
       "Укажите корректное количество секунд для перемотки вперёд")
    node=await self.bot.wavelink.get_node()
    player=node.get_player(ctx.guild)
    if not player.is_connected:
        return await ctx.send(
        "Я не нахожусь в голосовом канале")
    if not player.is_playing:
        return await ctx.send(
        "Ничего не играет")
    new=player.position + (seconds * 1000)
    player.seek(new)
    await ctx.send(
    f"Трек перемотан вперёд на {seconds} секунд")
    
def setup(bot):
    bot.add_cog(Music(bot))
