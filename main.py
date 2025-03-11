import disnake
from disnake.ext import commands
from config import settings
import random2
import json
from webserver import keep_awake
from Cybernator import Paginator as pag

bot=commands.Bot(settings['prefix'],intents=disnake.Intents.all(),case_insensitive=True)
bot.remove_command("help")

bot.load_extension("cogs.bot")
bot.load_extension("cogs.music")
bot.load_extension("cogs.animals")
bot.load_extension("cogs.roleplay")
bot.load_extension("cogs.logger")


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
    embed1=disnake.Embed(
    title="Модерация",
    description="Ban - Забанить пользователя\n"
                "Kick - Выгнать пользователя\n"
                "Mute - Заглушить пользователя\n"
                "Unmute - Разглушить пользователя\n"
                "Tempmute - Временно заглушить пользователя\n"
                "Tempban - Временно забанить пользователя\n"
                "Clear - Очистить количество сообщений\n"
                "Unban - Разбанить пользователя по ID\n"
                "Warn - Выдать предупреждение пользователю\n"
                "Unwarn - Убрать предупреждение с пользователя\n"
                "Warns - Посмотреть все предупреждения пользователя\n"
                "Resetwarn - Сбросить все предупреждения пользователя\n"
                "Timeout - Отправить пользователя подумать над своим поведением\n"
                "Untimeout - Убрать с пользователя тайм-аут")
    embed2=disnake.Embed(
    title="Животные",
    description="Cat - Отправить случайную картинку кошек\n"
                "Dog - Отправить случайную картинку собак\n"
                "Fox - Отправить случайную картинку лис\n"
                "Bird - Отправить случайную картинку птиц\n"
                "Kangaroo - Отправить случайную картинку кенгуру\n"
                "Panda - Отправить случайную картинку панд\n"
                "Koala - Отправить случайную картинку коал\n"
                "Raccoon - Отправить случайную картинку енота\n"
                "Red panda - Отправить случайную картинку красной панды"
                "Pikachu - Отправить случайную картинку пикачу\n"
                "Whale - Отправить случайную картинку кита")
    embed3=disnake.Embed(
    title="Информация",
    description="Userinfo - Посмотреть информацию о пользователе\n"
                "Serverinfo - Посмотреть информацию о сервере\n"
                "Channelinfo - Посмотреть информацию о текстовом канале\n"
                "Voichannelinfo - Посмотреть информацию о голосовом канале\n"
                "Roleinfo - Посмотреть информацию о роли\n"
                "Emojiinfo - Посмотреть информацию о эмодзи\n"
                "Botinfo - Посмотреть информацию о боте\n"
                "Ping - Посмотреть пинг бота\n"
                "Stats - Посмотреть статистику бота")
    embed4=disnake.Embed(
    title="Ролевые игры:",
    description="Hug - Обнять пользователя\n"
                "Kiss - Поцеловать пользователя\n"
                "Pat - Погладить пользователя\n"
                "Slap - Дать пощёчину пользователю\n"
                "Wink - Подмигнуть пользователю\n"
                "Lick - Облизнуть пользователя\n"
                "Cuddle - Прижаться к пользователю\n"
                "Kill - Устранить пользователя\n"
                "Bite - Укусить пользователя\n"
                "Highfive - Дать пять пользователю\n"
                "Smug - Самодовольничать\n"
                "Bonk - Стукнуть пользователя\n"
                "Bully - Похулиганить с пользователем\n"
                "Blush - Покраснеть\n"
                "Glomp - Прыгнуть на пользователя\n"
                "Handhold - Подержать руку пользователю\n"
                "Happy - Радоваться\n"
                "Nom - Покормить пользователя\n"
                "Smile - Улыбаться\n"
                "Wave - Помахать пользователю\n"
                "Leg - Выпнуть пользователя\n"
                "Dance - Потанцевать\n"
                "Poke - Тыкнуть в пользователя\n"
                "Cringe - Съёживаться\n"
                "Yeet - Выкинуть пользователя\n"
                "Face palm - Фейспалм\n"
                "Bored - Скучать\n"
                "Angry - Злиться на пользователя\n"
                "Bye - Попрощаться\n"
                "Dab - Нанести вред пользователю\n"
                "Die - Умереть\n"
                "Disgust - Отвращение\n"
                "Feed - Подать еду пользователю\n"
                "Hold - Удержаться\n"
                "Laugh - Посмеяться\n"
                "Love - Признаться пользователю в любви\n"
                "Lurk - Притвориться\n"
                "Midfing - Показать пользователю средний палец\n"
                "Nervous - Нервничать\n"
                "Nope - Отказать пользователю\n"
                "Nuzzle - Прижаться\n"
                "Peck - Клюнуть в пользователя\n"
                "Pout - Надуться\n"
                "Run - Бежать\n"
                "Sad - Печалиться\n"
                "Shoot - Выстрелить в пользователя\n"
                "Shrug - Пожать плечами\n"
                "Tease - Дразнить пользователя\n"
                "Think - Подумать\n"
                "Tickle - Пощекотать пользователя\n"
                "Triggered - Вызвать\n"
                "Cheer - Погнаться\n"
                "Baka - Обзывать\n"
                "Panic - Паниковать\n"
                "Punch - Ударить пользователя\n"
                "Sleepy - Уснуть\n"
                "Thumbsup - Поднять большой палец\n"
                "Yes - Согласиться с пользователем")
    embeds=[embed1, embed2, embed3, embed4]
    message=await ctx.send(embed=embed1)
    reactions=["⬆️",
               "⬇️"]
    page=pag(
    bot,
    message,
    only=ctx.author, 
    use_more=False,
    embeds=embeds,
    footer=False,
    reactions=reactions)
    await page.start()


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
