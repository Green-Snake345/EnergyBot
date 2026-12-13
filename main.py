import disnake
from disnake.ext import commands
from config import settings
import random2
import json
from pathlib import Path
from webserver import keep_awake
from disnake.ui import Button, View

def load_answers():
    path = Path("answers.json")
    if not path.exists():
        return {"общее": {}}
    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, dict):
                return {"общее": {}}
            return data
    except (json.JSONDecodeError, IOError):
        print("Ошибка чтения answers.json, используется пустой набор ответов.")
        return {"общее": {}}

answers = load_answers()

bot = commands.Bot(
    command_prefix=">",
    intents=disnake.Intents.all(),
    case_insensitive=True
)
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
    channel = member.guild.system_channel
    if channel is None:
        return

    embed = disnake.Embed(
        title="Добро пожаловать",
        description=f"Привет, {member.mention}! Добро пожаловать на сервер {member.guild.name}",
        colour=0x000000
    )
    embed.add_field(name="Никнейм", value=member.display_name, inline=True)
    embed.add_field(name="Имя", value=member.name, inline=True)
    embed.add_field(name="ID", value=member.id, inline=True)

    if member.activity is not None and member.activity.name:
        embed.add_field(name="Активность", value=member.activity.name, inline=True)
    if member.joined_at is not None:
        embed.add_field(
            name="Дата присоединения",
            value=member.joined_at.strftime("%d.%m.%Y %H:%M:%S"),
            inline=True
        )
    if member.created_at is not None:
        embed.add_field(
            name="Дата создания аккаунта",
            value=member.created_at.strftime("%d.%m.%Y %H:%M:%S"),
            inline=True
        )

    role_id = 123456789012345678  # <-- замени на настоящий числовой ID роли
    role = disnake.utils.get(member.guild.roles, id=role_id)
    if role:
        try:
            await member.add_roles(role)
        except disnake.Forbidden:
            pass

    await channel.send(embed=embed)


@bot.event
async def on_guild_join(guild):
    prefix_path = Path("prefix.json")
    prefixes = {}
    if prefix_path.exists():
        try:
            with prefix_path.open("r", encoding="utf-8") as f:
                prefixes = json.load(f)
        except (json.JSONDecodeError, IOError):
            prefixes = {}

    prefixes[str(guild.id)] = ">"
    with prefix_path.open("w", encoding="utf-8") as f:
        json.dump(prefixes, f, indent=4)

    embed = disnake.Embed(
        title=f"Приветствую! Спасибо, что добавили меня на сервер {guild.name}!",
        description=(
            f"Я — {bot.user.name}, многофункциональный бот. "
            f"Помогу весело провести время, узнать полезную информацию о пользователях или сервере, "
            f"посмотреть погоду и многое другое!\n"
            f"Введите `{bot.command_prefix}help` для дальнейших инструкций. Удачи!"
        ),
        colour=0x000000
    )
    if guild.icon:
        embed.set_footer(text=f"{guild.name} | {guild.id}", icon_url=guild.icon.url)
        embed.set_thumbnail(url=guild.icon)
    else:
        embed.set_footer(text=f"{guild.name} | {guild.id}")

    if guild.system_channel:
        await guild.system_channel.send(embed=embed)


@bot.event
async def on_guild_remove(guild):
    prefix_path = Path("prefix.json")
    prefixes = {}
    if prefix_path.exists():
        try:
            with prefix_path.open("r", encoding="utf-8") as f:
                prefixes = json.load(f)
        except (json.JSONDecodeError, IOError):
            prefixes = {}

    prefixes.pop(str(guild.id), None)
    with prefix_path.open("w", encoding="utf-8") as f:
        json.dump(prefixes, f, indent=4)

    embed = disnake.Embed(
        title=f"Меня удалили с сервера {guild.name}",
        description="Очень жаль, что я не пригодился. Если захотите вернуть — добавьте снова!",
        colour=0xFF0000
    )
    if guild.icon:
        embed.set_footer(text=f"{guild.name} | {guild.id}", icon_url=guild.icon.url)
        embed.set_thumbnail(url=guild.icon)
    else:
        embed.set_footer(text=f"{guild.name} | {guild.id}")

    if guild.system_channel:
        await guild.system_channel.send(embed=embed)


@bot.event
async def on_member_remove(member):
    channel = member.guild.system_channel
    if channel is None:
        return

    embed = disnake.Embed(
        title="До свидания",
        description=f"{member.mention}, нам будет тебя не хватать. Возвращайся! 👋",
        colour=0x000000
    )
    embed.add_field(name="Отображаемое имя", value=member.display_name, inline=True)

    role_id = 123456789012345678
    role = disnake.utils.get(member.guild.roles, id=role_id)
    if role:
        try:
            await member.remove_roles(role)
        except disnake.Forbidden:
            pass

    await channel.send(embed=embed)


@bot.command()
async def help(ctx):
    embed = disnake.Embed(
        title="Список команд",
        description="Ниже представлены доступные команды бота",
        colour=0x000000
    )
    embed.add_field(
        name="Информация",
        value=(
            "`>help` `>userinfo` `>serverinfo` `>roleinfo` `>backupinfo` `>stats` "
            "`>emojiinfo` `>ownerinfo` `>channelinfo` `>botinfo`"
        ),
        inline=False
    )
    embed.add_field(
        name="Утилиты",
        value=(
            "`>avatar` `>set_gender` `>set_prefix` `>create_invite` `>delete_invite` "
            "`>restore` `>deny` `>approve` `>servericon` `>feedback` `>translate` "
            "`>translit` `>set_timer` `>save` `>recover` `>say` `>sayembed` `>edit`"
        ),
        inline=False
    )
    embed.add_field(
        name="Модерация",
        value=(
            "`>ban` `>unban` `>kick` `>mute` `>unmute` `>muted` `>tempmute` `>tempban` "
            "`>addrole` `>removerole` `>temprole` `>temproles` `>warn` `>unwarn` `>warns` "
            "`>tempwarn` `>resetwarn` `>warnsearch` `>timeout` `>untimeout` `>report` "
            "`>lockdown` `>unlockdown` `>voicelockdown` `>voiceunlockdown` `>autorole` `>slowmode`"
        ),
        inline=False
    )
    embed.add_field(
        name="Развлечение",
        value=(
            "`>dice` `>coinflip` `>fish` `>lenny` `>ascii` `>riddle` `>reverse` `>reverseembed` `>insult`"
        ),
        inline=False
    )
    embed.add_field(
        name="Игры",
        value="`>random` `>8ball` `>quote` `>8ballembed` `>start_guess` `>guess` `>rps`",
        inline=False
    )
    embed.add_field(
        name="Животные",
        value=(
            "`>dog` `>cat` `>bird` `>fox` `>kangaroo` `>koala` `>panda` `>raccoon` `>redpanda`"
        ),
        inline=False
    )
    embed.add_field(
        name="Ролевые игры",
        value=(
            "`>hug` `>kiss` `>kill` `>bite` `>cuddle` `>bonk` `>blush` `>cry` `>dance` `>wink` `>pat` `>lick` "
            "`>smug` `>smile` `>yeet` `>wave` `>higfive` `>handhold` `>nom` `>slap` `>poke` `>leg` `>cringe` "
            "`>happy` `>bully` `>angry` `>love` `>laugh` `>run` `>shoot` `>shrug` `>sip` `>sleepy` `>stab` "
            "`>stare` `>sicide` `>tease` `>think` `>midfing` `>nervous` `>nuzzle` `>peck` `>pout` `>wag` "
            "`>yes` `>no` `>tickle` `>facepalm` `>sad` `>punch` `>lurk` `>panic` `>hold` `>bored` `>disgust` "
            "`>hi` `>bye` `>cheer` `>die` `>chase` `>yawn` `>sleep` `>nod` `>handshake` `>baka` `>triggered` "
            "`>blowkiss` `>confused` `>dab`"
        ),
        inline=False
    )
    embed.add_field(
        name="Экономика",
        value=(
            "`>balance` `>award` `>pay` `>take` `>rob` `>add_shop` `>remove_shop` `>shop` `>buy` `>exchange` "
            "`>crime` `>transfer` `>work` `>add_money` `>deposit` `>sell` `>remove_money` `>mine`"
        ),
        inline=False
    )

    view = View()
    docs_button = Button(
        label="📖 Документация",
        style=disnake.ButtonStyle.url,
        url="https://gitflic.ru/project/_green_snake_/energybot"
    )
    view.add_item(docs_button)

    embed.set_footer(text="EnergyBot | Информация")
    await ctx.send(embed=embed, view=view)


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        embed = disnake.Embed(
            title="Команда не найдена",
            description=f"Используйте `{bot.command_prefix}help`, чтобы посмотреть список команд.",
            colour=0xFF0000
        )
        await ctx.send(embed=embed)
        return
    elif isinstance(error, commands.UserInputError):
        usage = ctx.command.usage or ""
        embed = disnake.Embed(
            title="Неправильное использование команды",
            description=f"Правильное использование: `{ctx.prefix}{ctx.command.name} {usage}`",
            colour=0xFF0000
        )
        await ctx.send(embed=embed)
        return
    elif isinstance(error, disnake.HTTPException):
        embed = disnake.Embed(
            title="Произошла ошибка при запросе",
            description=f"{error.status} {error.text}",
            colour=0xFF0000
        )
        await ctx.send(embed=embed)
        return
    elif isinstance(error, commands.BotMissingPermissions):
        missing = ", ".join(error.missing_permissions)
        embed = disnake.Embed(
            title="У бота недостаточно прав",
            description=f"Недостаточно прав: {missing}",
            colour=0xFF0000
        )
        await ctx.send(embed=embed)
        return


@bot.event
async def on_message(message: disnake.Message):
    if message.author == bot.user:
        return

    msg=message.content.lower()
    response=None
    answers=answers.get("общее", {})
    for key, value in answers.items():
        if key in msg:
            response = random2.choice(value)
            break
    if response:
        try:
            await message.reply(response, mention_author=False)
        except disnake.Forbidden:
            await message.channel.send(response)
    await bot.process_commands(message)


cog_list = [
    "cogs.bot",
    "cogs.music",
    "cogs.animals",
    "cogs.roleplay",
    "cogs.logger",
    "cogs.economy",
    "cogs.image"
]

for cog in cog_list:
    try:
        bot.load_extension(cog)
        print(f"Ког загружен: {cog}")
    except Exception as e:
        print(f"Не удалось загрузить ког {cog}: {e}")

try:
    keep_awake()
    token=settings.get("token")
    if not token:
        print("Токен не найден! Проверь переменную окружения TOKEN в Railway или запусти локально с set TOKEN=...")
        exit(1)
    bot.run(token)
except disnake.errors.LoginFailure as e:
    print(f"Ошибка входа (неверный токен): {e}")
except disnake.errors.HTTPException as e:
    print(f"HTTP ошибка: {e}")
except ConnectionError as e:
    print(f"Ошибка соединения: {e}")
except Exception as e:
    print(f"Общая ошибка: {e}")
