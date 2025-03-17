import disnake
from disnake.ext import commands
import sqlite3

class Economy(commands.Cog):
    def __init__(self, bot):
        self.bot=bot
        self.connection=sqlite3.connect('economy.db')
      
    @commands.Cog.listener()
    async def on_ready(self):
        print("Модуль {} загружен".format(self.__class__.__name__))
        cursor.execute("""CREATE TABLE IF NOT EXISTS users (
                        name TEXT,
                        id INT,
                        cash BIGINT,
                        rep INT,
                        lvl INT,
                        server_id INT)""")
        cursor.execute("""CREATE TABLE IF NOT EXISTS shop (
                        role_id INT,
                        id INT,
                        cost BIGINT)""")
        for guild in client.guilds:
            for member  guild.members:
                if cursor.execute(f"SELECT id FROM users WHERE id = {member.id}").fetchone() is None:
                    cursor.execute(f"INSERT INTO users VALUES ('{member}', {member.id}, 0, 0, 1, {guild.id})")
                else:
                    pass
        connection.commit()


@commands.Cog.listener()
async def on_member_join(member):
    if cursor.execute(f"SELECT id FROM users WHERE id = {member.id}").fetchone() is None:
        cursor.execute(f"INSERT INTO users VALUES ('{member}', {member.id}, 0, 0, 1, {member.guild.id})")
        connection.commit()
    else:
        pass


@commands.command()
async def balance(self, ctx, member:discord.Member=None):
    if member is None:
        await ctx.send(embed=disnake.Embed(
        description=f"""Баланс пользователя **{ctx.author}** составляет: **{cursor.execute("SELECT cash FROM users WHERE id = {}".format(ctx.author.id)).fetchone()[0]} денег""",
        colour=000000))
        embed.set_footer(text="ForzaBot|Экономика")
        await ctx.send(embed=embed)
    else:
        await ctx.send(embed=disnake.Embed(
        description=f"""Баланс пользователя **{member}** составляет: {cursor.execute("SELECT cash FROM users WHERE id = {}".format(member.id)).fetchone()[0]} денег""",
        colour=000000))


@commands.command()
async def award(self, ctx, member:disnake.Member=None, amount:int=None):
    if member is None:
        await ctx.send(
        f"{ctx.author.mention}, укажите пользователя, которому желаете выдать определённую сумму")
    else:
        if amount is None:
            await ctx.send(
            embed=disnake.Embed(description=f"{ctx.author.mention}, укажите сумму, которую желаете начислить на счёт пользователя",colour=000000))
            embed.set_footer(text="ForzaBot|Экономика")
            await ctx.send(embed=embed)
        elif amount < 1:
            await ctx.send(
            embed=disnake.Embed(description=f"{ctx.author.mention}, укажите сумму больше одного",colour=000000))
            embed.set_footer(text="ForzaBot|Экономика")
            await ctx.send(embed=embed)
        else:
            cursor.execute("UPDATE users SET cash = cash + {} WHERE id = {}".format(amount, member.id))
            connection.commit()


@commands.command()
async def pay(self, ctx, member:disnake.Member=None, amount:int=None):
    if member is None:
        await ctx.send(
        embed=disnake.Emded(description=f"{ctx.author.mention}, укажите пользователя, которому желаете выдать определённую сумму",colour=000000))
        embed.set_footer(text="ForzaBot|Экономика")
        await ctx.send(embed=embed)
    else:
        if amount is None:
            await ctx.send(
            embed=disnake.Embed(description=f"{ctx.author.mention}, укажите сумму, которую желаете начислить на счёт пользователя",colour=000000))
            embed.set_footer(text="ForzaBot|Экономика")
            await ctx.send(embed=embed)
        elif amount < 1:
            await ctx.send(
            embed=disnake.Embed(description=f"{ctx.author.mention}, укажите сумму больше одного",colour=000000))
            embed.set_footer(text="ForzaBot|Экономика")
            await ctx.send(embed=embed)
        else:
            cursor.execute("UPDATE users SET cash = cash + {} WHERE id = {}".format(amount, member.id))
            connection.commit()


@commands.command()
async def take(self, ctx, member:disnake.Member=None, amount=None):
    if member is None:
        await ctx.send(
        embed=disnake.Embed(description=f"{ctx.author.mention}, укажите пользователя, у которого желаете отнять сумму денег",colour=000000))
        embed.set_footer(text="ForzaBot|Экономика")
        await ctx.send(embed=embed)
    else:
        if amount is None:
            await ctx.send(
            embed=disnake.Embed(description=f"{ctx.author.mention}, укажите сумму, которую желаете отнять у пользователя",colour=000000))
            embed.set_footer(text="ForzaBot|Экономика")
            await ctx.send(embed=embed)
        elif amount == 'все':
            cursor.execute("UPDATE users SET cash = {} WHERE id = {}".format(0, member.id))
            connection.commit()
        elif int(amount) < 1:
            await ctx.send(
            embed=disnake.Embed(description=f"{ctx.author}, укажите сумму больше одного",colour=000000))
            embed.set_footer(text="ForzaBot|Экономика")
            await ctx.send(embed=embed)
        else:
            cursor.execute("UPDATE users SET cash = cash - {} WHERE id = {}".format(int(amount), member.id))
            connection.commit()


@commands.command()
async def rob(ctx, member:disnake.Member=None, amount=None):
    if member is None:
        await ctx.send(
        embed=disnake.Embed(description=f"{ctx.author.mention}, укажите пользователя, которого хотите ограбить сумму денег",colour=000000))
        embed.set_footer(text="ForzaBot|Экономика")
        await ctx.send(embed=embed)
    else:
        if amount is None:
            await ctx.send(
            embed=disnake.Embed(description=f"{ctx.author.mention}, укажите сумму денег, которую желаете ограбить у пользователя",colour=000000))
            embed.set_footer(text="ForzaBot|Экономика")
            await ctx.send(embed=embed)
        elif amount == 'все':
            cursor.execute("UPDATE users SET cash = {} WHERE id = {}".format(0, member.id))
            connection.commit()
        elif int(amount) < 1:
            await ctx.send(
            embed=disnake.Embed(description=f"{ctx.author.mention}, укажите больше денег",colour=000000))
            embed.set_footer(text="ForzaBot|Экономика")
            await ctx.send(embed=embed)
        else:
            cursor.execute("UPDATE users SET cash = cash - {} WHERE id = {}".format(int(amount), member.id))
            connection.commit()


@client.command()
async def add_shop(ctx, role: discord.Role=None, cost:int=None):
    if role is None:
        await ctx.send(
        embed=disnake.Embed(description=f"{ctx.author.mention}, укажите роль, которую вы желаете внести в магазин",colour=000000))
        embed.set_footer(text="ForzaBot|Экономика")
        await ctx.send(embed=embed)
    else:
        if cost is None:
            await ctx.send(
            embed=disnake.Embed(description=f"{ctx.author.mention}, укажите стоимость для даннойй роли",colour=000000))
            embed.set_footer(text="ForzaBot|Экономика")
            await ctx.send(embed=embed)
        elif cost < 0:
            await ctx.send(
            embed=disnake.Embed(description=f"{ctx.author.mention}, стоимость роли не может быть такой маленькой",colour=000000))   
        else:
            cursor.execute("INSERT INTO shop VALUES ({}, {}, {})".format(role.id, ctx.guild.id, cost))
            connection.commit()
 
 
@client.command()
async def remove_shop(ctx, role:disnake.Role=None):
    if role is None:
        await ctx.send(
        embed=disnake.Embed(description=f"{ctx.author.mention}, укажите роль, которую вы желаете удалить из магазина")
    else:
        cursor.execute("DELETE FROM shop WHERE role_id = {}".format(role.id))
        connection.commit()
 
 
@commands.command(])
async def shop(self, ctx):
    embed=discord.Embed(title='Магазин ролей')
    for row in cursor.execute("SELECT role_id, cost FROM shop WHERE id = {}".format(ctx.guild.id)):
        if ctx.guild.get_role(row[0]) != None:
            embed.add_field(
            name=f"Стоимость {row[1]} денег",
            value=f"Вы приобрете роль {ctx.guild.get_role(row[0]).mention}",
            inline=True)
        else:
            pass
    await ctx.send(embed=embed)
 
 
@commands.command()
async def buy(self, ctx, role:disnake.Role=None):
    if role is None:
        await ctx.send(f"{ctx.author.mention}, укажите роль, которую вы желаете приобрести")
    else:
        if role in ctx.author.roles:
            await ctx.send(f"{ctx.author.mention}, у вас уже имеется данная роль"
            )
        elif cursor.execute("SELECT cost FROM shop WHERE role_id = {}".format(role.id)).fetchone()[0] > cursor.execute("SELECT cash FROM users WHERE id = {}".format(ctx.author.id)).fetchone()[0]:
            await ctx.send(
            f"{ctx.author.mention}, у вас недостаточно средств для покупки данной роли")
        else:
            await ctx.author.add_roles(role)
            cursor.execute("UPDATE users SET cash = cash - {} WHERE id = {}".format(cursor.execute("SELECT cost FROM shop WHERE role_id = {}".format(role.id)).fetchone()[0], ctx.author.id))
            connection.commit()


 @commands.command()
 async def exchange(self, ctx, member:disnake.Member=None, amount:int=None):
     if member is None:
        await ctx.send(f"{ctx.author.mention}, укажите пользователя, с которым хотите обменяться")
            return
        if amount is None:
            await ctx.send(f"{ctx.author.mention}, укажите сумму для обмена")
        elif cursor.execute("SELECT cash FROM users WHERE id = ?", (ctx.author.id,)).fetchone()[0]
             await ctx.send(f"{ctx.author.mention}, у вас недостаточно средств для обмена")
             return
        cursor.execute("UPDATE users SET cash = cash - ? WHERE id = ?", (amount, ctx.author.id))
        cursor.execute("UPDATE users SET cash = cash + ? WHERE id = ?", (amount, member.id))
        cursor.execute("UPDATE users SET cash = cash + ? WHERE id = ?", (amount, ctx.author.id))
        connection.commit()


@commands.command()
async def sell(self, ctx, role:disnake.Role=None):
    if role is None:
        await ctx.send(f"{ctx.author.mention}, укажите роль, которую вы желаете приобрести")
    else:
        if role in ctx.author.roles:
            await ctx.send(
            f"{ctx.author.mention}, у вас больше не имеется данная роль"
            )
        elif cursor.execute("SELECT cost FROM shop WHERE role_id = {}".format(role.id)).fetchone()[0] > cursor.execute("SELECT cash FROM users WHERE id = {}".format(ctx.author.id)).fetchone()[0]:
            await ctx.send(
            f"{ctx.author.mention}, у вас недостаточно средств для продажи данной роли")
        else:
            await ctx.author.remove_roles(role)
             cursor.execute("UPDATE users SET cash = cash - {} WHERE id = {}".format(cursor.execute("SELECT cost FROM shop WHERE role_id = {}".format(role.id)).fetchone()[0], ctx.author.id))
             connection.commit()

def setup(bot):
    bot.add_cog(Economy(bot))
