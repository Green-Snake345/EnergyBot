import disnake
from disnake.ext import commands
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class Logger(commands.Cog):
    def __init__(self, bot, log_channel_id):
      self.bot=bot
      self.log_channel_id=log_channel_id
    @commands.Cog.listener()
    async def on_ready(self):
        print("Модуль {} загружен".format(self.__class__.__name__))

    async def log_event(self, message, guild):
      if self.log_channel_id is not None:
          channel=self.bot.get_channel(self.log_channel_id)
          if channel:
              await channel.send(message)
          else:
              logging.warning("Канал для журнала аудита не найден")
              logs_category=await guild.create_category("Логи сервера")
              log_channel=await guild.create_text_channel("Логи", category=logs_category)
              self.log_channel_id=log_channel.id
              await log_channel.send(message)
      else:
          logging.warning(
          "ID канала для логирования не установлен")

  
    @commands.command()
    async def set_log(self, ctx, channel:disnake.TextChannel):
        self.bot.log_channel_id=channel.id
        await ctx.send(
        f"Канал логирования установлен: {channel.mention}")


    @commands.command()
    async def delete_log(self, ctx, channel:disnake.TextChannel):
        self.bot.log_channel_id=None
        await ctx.send(
        f"Канал логирования удалён: {channel.mention}")

    
    @commands.Cog.listener()
    async def on_guild_emojis_update(self, guild, before, after):
      for emoji in after:
          if emoji not in before:
              await self.bot.log_event(
              embed=disnake.Embed(title="Добавление эмодзи",description=f"Добавлен эмодзи: {emoji.name}",colour=000000))
          else:
              await self.bot.log_event(
              embed=disnake.Embed(title="Обновление эмодзи",description=f"Эмодзи обновлён: {emoji.name}",colour=000000))
      for emoji in before:
          if emoji not in after:
              await self.bot.log_event(
              embed=disnake.Embed(title="Удаление эмодзи",description=f"Эмодзи удалён: {emoji.name}",colour=000000))


    @commands.Cog.listener()
    async def on_member_ban(self, guild, member):
        await self.bot.log_event(
        embed=disnake.Embed(title="Бан",description=f"Пользователь {member.name}был забанен\nСервер: {member.guild.name}",colour=000000))

  
    @commands.Cog.listener()
    async def on_member_kick(self, guild, member):
        await self.bot.log_event(
        embed=disnake.Embed(title="Кик",description=f"Пользователь {member.name} был кикнут\nСервер: {member.guild.name}",colour=000000))
  
    @commands.Cog.listener()
    async def on_member_unban(self, guild, member):
        await self.bot.log_event(
        embed=disnake.Embed(title="Разбан",description=f"Пользователь {member.name} был разбанен\nСервер: {member.guild.name}",colour=000000))

    
    @commands.Cog.listener()
    async def on_member_remove(self, member):
        await self.bot.log_event(
        embed=disnake.Embed(description=f"Пользователь {member.display_name} покинул сервер {member.guild.name}",colour=000000))

    
    @commands.Cog.listener()
    async def on_member_join(self, member):
        await self.bot.log_event(
        embed=disnake.Embed(description=f"Пользователь {member.display_name} присоединяется к серверу {member.guild.name}",colour=000000))

    
    @commands.Cog.listener()
    async def on_member_update(self, before, after):
        if before.nick != after.nick:
            await self.bot.log_event(
            embed=disnake.Embed(description=f"Никнейм изменён: {before.display_name} -> {after.display_name}",colour=000000))
        if before.roles != after.roles:
            await self.bot.log_event(
            embed=disnake.Embed(description=f"Роли изменены у {before.display_name} -> {','.join(role.name for role in after.roles)}",colour=000000))

    
    @commands.Cog.listener()
    async def on_message_delete(self, message):
        if message.author.bot:
            return
        await self.bot.log_event(
        embed=disnake.Embed(description=f"Сообщение удалено: {message.content}\nАвтор: {message.author.display_name}",colour=000000))


    @commands.Cog.listener()
    async def on_message_edit(self, before, after):
        if before.author.bot:
            return
        await self.bot.log_event(
        embed=disnake.Embed(description=f"До: {before.content}\nПосле: {after.content}\nАвтор: {before.author.display_name}",colour=000000))


    @commands.Cog.listener()
    async def on_voice_state_update(self, member, before, after):
        if before.channel != after.channel:
            if before.channel:
                await self.bot.log_event(
                embed=disnake.Embed(description=f"Пользователь {member.display_name} вышел из голосового канала: {before.channel.name}",colour=000000))
            if after.channel:
               await self.bot.log_event(
               embed=disnake.Embed(description=f"Пользователь {member.name} вышел из голосового канала: {after.channel.name}",colour=000000))


    @commands.Cog.listener()
    async def on_guild_channel_create(self, channel):
        await self.bot.log_event(
        embed=disnake.Embed(description=f"Канал создан: {channel.name}",colour=000000))


    @commands.Cog.listener()
    async def on_guild_channel_delete(self, channel):
        await self.bot.log_event(
        embed=disnake.Embed(title="Удаление канала",description=f"Канал удалён: {channel.mention}",colour=000000))


    @commands.Cog.listener()
    async def on_guild_channel_update(self, before, after):
        if before.name != after.name:
           await self.bot.log_event(
           embed=disnake.Embed(title="Изменение названия канала",description=f"До: {before.mention}\nПосле: {after.mentiob}",colour=000000))
        if before.topic != after.topic:
           await self.bot.log_event(
           embed=disnake.Embed(title="Изменение темы канала",description=f"До: {before.topic}\nПосле: {after.topic}",colour=000000))
        if before.category != after.category:
           await self.bot.log_event(
           embed=disnake.Embed(title="Изменение категории канала",description=f"До: {before.category.mention}\nПосле: {after.category.mention}",colour=000000))


    @commands.Cog.listener()
    async def on_guild_role_create(self, role):
        await self.bot.log_event(
        embed=disnake.Embed(title="Создание роли",description=f"Роль создана: {role.mention}",colour=000000))


    @commands.Cog.listener()
    async def on_guild_role_delete(self, role):
        await self.bot.log_event(
        embed=disnake.Embed(title="Удаление роли",description=f"Роль удалена: {role.mention}",colour=000000))


    @commands.Cog.listener()
    async def on_guild_role_update(self, before, after):
        if before.name != after.name:
           await self.bot.log_event(
           embed=disnake.Embed(title="Изменение названия роли",description=f"До: {before.mention}\nПосле: {after.mention}",colour=000000))
        if before.permissions != after.permissions:
           await self.bot.log_event(
           embed=disnake.Embed(title="Изменение прав роли",description=f"До: {before.permissions}\nПосле: {after.permissions}",colour=000000))
        if before.color != after.color:
           await self.bot.log_event(
           embed=disnake.Embed(title="Изменение цвета роли",description=f"До: {before.permissions}\nПосле: {after.permissions}",colour=000000))
        if before.position != after.position:
           await self.bot.log_event(
           embed=disnake.Embed(title="Изменение позиции роли",description=f"До: {before.position}\nПосле: {after.position}",colour=000000))
        if before.hoist != after.hoist:
           await self.bot.log_event(
           embed=disnake.Embed(title="Изменение видимости роли",description=f"До: {before.hoist}\nПосле: {after.hoist}",colour=000000))
        if before.mentionable != after.mentionable:
           await self.bot.log_event(
           embed=disnake.Embed(title="Изменение упоминаний роли",description=f"До: {before.mentionable}\nПосле: {after.mentionable}",colour=000000))

def setup(bot):
    bot.add_cog(Logger(bot, log_channel_id=None))