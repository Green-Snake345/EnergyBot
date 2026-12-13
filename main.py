import disnake
from disnake.ext import commands
from config import settings
import random2
import json
from webserver import keep_awake
from fastapi import FastAPI

app=FastAPI()

bot=commands.Bot(command_prefix=settings=["prefix"],intents=disnake.Intents.all(),case_insensitive=True)
bot.remove_command("help")


@bot.event
async def on_ready():
    print("Бот онлайн")


@bot.event
async def on_disconnect():
    print("Бот отключился")


@bot.event
async def on_connect():
    print("Бот подключился")


@bot.event
async def on_resumed():
    print("Бот снова подключён")


@bot.event
async def on_member_join(member):
    channel=member.guild.system_channel
    embed=disnake.Embed(
    title="Добро пожаловать",
    description=f"Привет, {member.mention}! Добро пожаловать на сервер {member.guild.name}",
    colour=0x000000
    )
    role=disnake.utils.get(member.guild.roles, id="ID роли")
    if role:
        await member.add_roles(role)
        await channel.send(embed=embed)


@bot.event
async def on_guild_join(guild):
    embed=disnake.Embed(
    title=f"Приветствую! Спасибо что добавили меня на сервер {guild.name}!",
    description=f"Я - {bot.user.name}, многофункциональный бот, весело провести время, узнать полезную информацию о пользователях или сервере, посмотреть погоду и многое другое!\nВведите `{bot.command_prefix}help` для дальнейших инструкций. Удачи!"
    )
    embed.set_footer(text=f"{guild.name} | {guild.id}", icon_url=guild.icon.url)
    embed.set_thumbnail(url=guild.icon)
    await guild.system_channel.send(embed=embed)


@bot.event
async def on_guild_remove(guild):
    embed=disnake.Embed(
    title=f"Очень жаль что я не понравился серверу {guild.name}",
    description=f"Я не понравился серверу {guild.name}",
    colour=000000
    )
    embed.set_footer(text=f"{guild.name} | {guild.id}", icon_url=guild.icon.url)
    embed.set_thumbnail(url=guild.icon)
    await guild.system_channel.send(embed=embed)


@bot.event
async def on_member_remove(member):
    channel=member.guild.system_channel
    embed=disnake.Embed(
    title="Добро пожаловать",
    description=f"Привет, {member.mention}! Мы будем ждать тебя на сервере {member.guild.name}",
    colour=0x000000
    )
    role=disnake.utils.get(member.guild.roles, id="ID роли")
    if role:
        await member.add_roles(role)
        await channel.send(embed=embed)


@bot.command()
async def help(ctx):
    embed=disnake.Embed(
    title="Список команд",
    description="Ниже представлены доступные команды бота",
    colour=000000
    )
    embed.add_field(
    name="Информация",
    value="`f.help` `f.userinfo` `f.serverinfo` `f.roleinfo` `f.backupinfo` `f.stats` `f.emojiinfo` `f.ownerinfo` `f.channelinfo` `f.botinfo`"
    inline=False
    )
    embed.add_field(
    name="Утилиты",
    value="`f.avatar` `f.set_gender` `set_prefix` `f.create_invite` `f.delete_invite` `f.restore` `f.deny` `f.approve` `f.servericon` `f.feedback` `f.translate` `f.translit` `f.set_timer` `f.save` `f.recover` `f.say` `f.sayembed` `f.edit`",
    inline=False
    )
    embed.add_field(
    name="Модерация",
    value="`f.ban` `f.unban` `f.kick` `f.mute` `f.unmute` `f.muted` `f.tempmute` `f.tempban` `f.addrole` `f.removerole` `f.temprole` `f.temproles` `f.warn` `f.unwarn` `f.warns` `f.tempwarn` `f.resetwarn` `f.warnsearch` `f.timeout` `f.untimeout` `f.report` `f.lockdown` `f.unlockdown` `f.voicelockdown` `f.voiceunlockdown` `f.autorole` `f.slowmode",
    inline=False
    )
    embed.add_field(
    name="Развлечение",
    value="`f.dice` `f.coinflip` `f.fish` `f.lenny` `f.ascii` `f.riddle` `f.reverse` `f.reverseembed` `f.insult`",
    inline=False
    )
    embed.add_field(
    name="Игры",
    value="`f.random` `f.8ball` `f.quote` `f.8ballembed` `f.start_guess` `f.guess` `f.rps",
    inline=False
    )
    embed.add_field(
    name="Животные",
    value="`f.dog` `f.cat` `f.bird` `f.fox` `f.kangaroo` `f.koala` `f.panda` `f.raccoon` `f.redpanda`",
    inline=False
    )
    embed.add_field(
    name="Ролевые игры",
    value="`f.hug` `f.kiss` `f.kill` `f.bite` `f.cuddle` `f.bonk` `f.blush` `f.cry` `f.dance` `f.wink` `f.pat` `f.lick` `f.smug` `f.smile` `f.yeet` `f.wave` `f.higfive` `f.handhold` `f.nom` `f.slap` `f.poke` `f.leg` `f.cringe` `f.happy` `f.bully` `f.angry` `f.love` `f.laugh` `f.run` `f.shoot` `f.shrug` `f.sip` `f.sleepy` `f.stab` `f.stare` `f.sicide` `f.tease` `f.think` `f.midfing` `f.nervous` `f.nuzzle` `f.peck` `f.pout` `f.wag` `f.yes` `f.no` `f.tickle` `f.facepalm` `f.sad` `f.punch` `f.lurk` `f.panic` `f.hold` `f.bored` `f.disgust` `f.hi` `f.bye` `f.cheer` `f.die` `f.chase` `f.yawn` `f.sleep` `f.nod` `f.handshake` `f.baka` `f.triggered` `f.blowkiss` `f.confused` `f.dab`",
    inline=False
    )
    embed.set_footer(text="ForzaBot|Информация")
    await ctx.send(embed=embed)


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        embed=disnake.Embed(
        title="Команда не найдена",
        description=f"Используйте {bot.command_prefix}help чтобы посмотреть весь список доступных команд",
        colour=0xFF0000
        )
        await ctx.send(embed=embed)
    elif isinstance(error, commands.UserInputError):
          embed=disnake.Embed(
          title="Неправильное использование команды",
          description=f"Правильное использование команд: {bot.command_prefix}{ctx.command.name} {ctx.command.usage}",
          colour=0xff0000
          )
    elif isinstance(error, disnake.HTTPException):
          embed=disnake.Embed(
          title="Произошла ошибка при запросе",
          description=f"{error.status} {error.text}",
          colour=0xFF0000
          )
    elif isinstance(error, commands.BotMissingPermissions):
          embed=disnake.Embed(
          title="У бота недостаточно прав для использования команды",
          description=f"Недостаточно прав: {','.join(error.missing_permissions)}",
          colour=0xFF0000
          )
          await ctx.send(embed=embed)

@bot.event
async def on_message(message):
    print(f"Канал: {message.channel} | {message.channel.id}")
    print(f"Автор: {message.author} | {message.author.id}")
    print(f"Сообщение: {message.content} | {message.id}")
    print(f"Сервер: {message.guild.name} | {message.guild.id}")
    print(f"Владелец сервера: {message.guild.owner.display_name} | {message.guild.owner.id}")
    if message.author == bot.user:
        return
    else:
        if bot.user in message.mentions:
           embed=disnake.Embed(
           title=f"{bot.user.name} приветствует вас",
           description=f"Введите {bot.command_prefix}help",
           colour=000000
           )
           await message.channel.send(embed=embed)
    msg=message.content.lower()
    response=None
    with open('answers.json') as file:
        answers=json.load(file)
    if 'forza' in msg:
        for key, value in answers['Forza'].items():
            if key in msg:
                response=random2.choice(value)
    else:
        for key, value in answers['общее'].items():
            if key in msg:
                response=random2.choice(value)
    if response:
        await message.channel.send(response)
    await bot.process_commands(message)


try:
   keep_awake()
   bot.run(settings['token'])
except ConnectionError as error:
    print(f"Ошибка: {error}")
except disnake.errors.HTTPException as error:
    print(f"Ошибка: {error}")
except disnake.errors.LoginFailure as error:
     print(f"Ошибка: {error}")
except Exception as error:
    print(f"Ошибка: {error}")
