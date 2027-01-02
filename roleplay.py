import disnake
from disnake.ext import commands
import aiohttp

class RolePlay(commands.Cog):
    def __init__(self, bot):
        self.bot=bot
        @commands.Cog.listener()
        async def on_ready(self):
            print("Модуль {} загружен".format(self.__class__.__name__))


    @commands.command()
    async def hug(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы обнять")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете обнять самого себя")
        if member.bot:
           return await ctx.send(
           "Вы не можете обнять бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://api.waifu.pics/sfw/hug')
            hugjson=await request.json()
            embed=disnake.Embed(
            title="Обнимашки",
            description=f"{ctx.author.mention} обнимает {member.mention}",
            colour=000000
            )
            embed.set_image(url=hugjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def kiss(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы поцеловать")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете поцеловать самого себя")
        if member.bot is True:
           return await ctx.send(
           "Вы не можете обнять бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://api.waifu.pics/sfw/hug')
            hugjson=await request.json()
            embed=disnake.Embed(
            title="Обнимашки",
            description=f"{ctx.author.mention} целует {member.mention}",
            colour=000000
            )
            embed.set_footer(text="ForzaBot|Ролевые игры")
            embed.set_image(url=hugjson['url'])
            await ctx.send(embed=embed)


    @commands.command()
    async def kill(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы устранить")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете устранить самого себя")
        if member.bot is True:
             return await ctx.send(
             "Вы не можете обнять бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://api.waifu.pics/sfw/kill')
            hugjson=await request.json()
            embed=disnake.Embed(
            title="Устранить",
            description=f"{ctx.author.mention} устраняет {member.mention}",
            colour=000000
            )
            embed.set_image(url=hugjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def bite(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы укусить")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете устранить самого себя")
        if member.bot is True:
             return await ctx.send(
             "Вы не можете обнять бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://api.waifu.pics/sfw/bite')
            hugjson=await request.json()
            embed=disnake.Embed(
            title="Укусить",
            description=f"{ctx.author.mention} укусил {member.mention}",
            colour=000000
            )
            embed.set_image(url=hugjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def cuddle(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы прижаться")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете прижиматься к самому себе")
        if member.bot is True:
           return await ctx.send(
            "Вы не можете прижиматься к боту")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://api.waifu.pics/sfw/cuddle')
            cuddlejson=await request.json()
            embed=disnake.Embed(
            title="Прижаться",
            description=f"{ctx.author.mention} прижимается к {member.mention}",
            colour=000000
            )
            embed.set_image(url=cuddlejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def bonk(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы стукнуть")
        if member == ctx.author:
            return await ctx.send(
            "Вы не можете стукнуть самого себя")
        if member.bot is True:
            return await ctx.send(
             "Вы не можете стукнуть бота")
        async with aiohttp.ClientSession() as session:
             request=await session.get('https://api.waifu.pics/sfw/bonk')
             bonkjson=await request.json()
             embed=disnake.Embed(
             title="Стукнуть",
             description=f"{ctx.author.mention} стукнул {member.mention}",
             colour=000000
             )
             embed.set_image(url=bonkjson['url'])
             embed.set_footer(text="ForzaBot|Ролевые игры")
             await ctx.send(embed=embed)


    @commands.command()
    async def blush(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://api.waifu.pics/sfw/blush')
            blushjson=await request.json()
            embed=disnake.Embed(
            title="Покраснеть",
            description=f"{ctx.author.mention} покраснел",
            colour=000000
            )
            embed.set_image(url=blushjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def cry(self, ctx):
         async with aiohttp.ClientSession() as session:
             request=await session.get('https://api.waifu.pics/sfw/cry')
             cryjson=await request.json()
             embed=disnake.Embed(
             title="Плакать",
             description=f"{ctx.author.mention} грустит",
             colour=000000
             )
             embed.set_image(url=cryjson['url'])
             embed.set_footer(text="ForzaBot|Ролевые игры")
             await ctx.send(embed=embed)


    @commands.command()
    async def dance(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://api.waifu.pics/sfw/dance')
            dancejson=await request.json()
            embed=disnake.Embed(
            title="Танцевать",
            description=f"{ctx.author.mention} грустит",
            colour=000000
            )
            embed.set_image(url=dancejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def wink(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы подмигнуть")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете подмигивать самому себе")
        if member.bot:
           return await ctx.send(
           "Вы не можете подмигивать боту")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.pics/sfw/wink')
            hugjson=await request.json()
            embed=disnake.Embed(
            title="Обнимашки",
            description=f"{ctx.author.mention} обнимает {member.mention}",
            colour=000000
            )
            embed.set_image(url=hugjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def pat(self, ctx, member:disnake.Member=None):
         async with aiohttp.ClientSession() as session:
             request=await session.get('https://api.waifu.pics/sfw/pat')
             patjson=await request.json()
             embed=disnake.Embed(
             title="Гладит",
             description=f"{ctx.author.mention} гладит {member.mention}",
             colour=000000
             )
             embed.set_image(url=patjson['url'])
             embed.set_footer(text="ForzaBot|Ролевые игры")
             await ctx.send(embed=embed)

             
    @commands.command()
    async def lick(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
            "Укажите пользователя чтобы облизнуть")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете облизывать самого себя")
        if member.bot is True:
           return await ctx.send(
           "Вы не можете облизывать бота")
        async with aiohttp.ClientSession() as session:
             request=await session.get('https://api.waifu.pics/sfw/lick')
             lickjson=await request.json()
             embed=disnake.Embed(
             title="Облизать",
             description=f"{ctx.author.mention} облизнул {member.mention}",
             colour=000000
             )
             embed.set_image(url=lickjson['url'])
             embed.set_footer(text="ForzaBot|Ролевые игры")
             await ctx.send(embed=embed)


    @commands.command()
    async def smug(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://api.waifu.pics/sfw/smug')
            smugjson=await request.json()
            embed=disnake.Embed(
            title="Самодовольничать",
            description=f"{ctx.author.mention} самодовольничает",
            colour=000000
            )
            embed.set_image(url=smugjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def smile(self, ctx):
         async with aiohttp.ClientSession() as session:
             request=await session.get('https://api.waifu.pics/sfw/smile')
             smilejson=await request.json()
             embed=disnake.Embed(
             title="Улыбаться",
             description=f"{ctx.author.mention} улыбается",
             colour=000000
             )
             embed.set_image(url=smilejson['url'])
             embed.set_footer(text="ForzaBot|Ролевые игры")
             await ctx.send(embed=embed)


    @commands.command()
    async def yeet(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы выкинуть")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете выкинуть самого себя")
        if member.bot is True:
           return await ctx.send(
           "Вы не можете выкинуть бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.pics/sfw/yeet')
            yeetjson=await request.json()
            embed=disnake.Embed(
            title="Выкинуть",
            description=f"{ctx.author.mention} выкинул {member.mention}",
            colour=000000
            )
            embed.set_image(url=yeetjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def wave(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы поприветствовать")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете приветствовать самого себя")
        if member.bot:
           return await ctx.send(
           "Вы не можете приветствовать бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://api.waifu.pics/sfw/wave')
            wavejson=await request.json()
            embed=disnake.Embed(
            title="Приветствие",
            description=f"{ctx.author.mention} приветствует {member.mention}",
            colour=000000
            )
            embed.set_image(url=wavejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def highfive(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы дать пять")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете дать пять самому себе")
        if member.bot:
           return await ctx.send(
           "Вы не можете дать пять боту")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.pics/sfw/highfive')
            highfivejson=await request.json()
            embed=disnake.Embed(
            title="Приветствие",
            description=f"{ctx.author.mention} даёт пять {member.mention}",
            colour=000000
            )
            embed.set_image(url=highfivejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def handhold(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы подержаться за руку")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете держать руку самому себе")
        if member.bot:
           return await ctx.send(
           "Вы не можете держать руку боту")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.pics/sfw/handhold')
            handholdjson=await request.json()
            embed=disnake.Embed(
            title="Приветствие",
            description=f"{ctx.author.mention} держится за руку {member.mention}",
            colour=000000
            )
            embed.set_image(url=handholdjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def nom(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы покормить")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете покормить самого себя")
        if member.bot:
           return await ctx.send(
           "Вы не можете покормить бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.pics/sfw/nom')
            nomjson=await request.json()
            embed=disnake.Embed(
            title="Приветствие",
            description=f"{ctx.author.mention} кормит {member.mention}",
            colour=000000
            )
            embed.set_image(url=nomjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def slap(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы дать пощёчину")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете дать пощёчину самому себе")
        if member.bot:
           return await ctx.send(
           "Вы не можете дать пощёчину боту")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.pics/sfw/slap')
            slapjson=await request.json()
            embed=disnake.Embed(
            title="Приветствие",
            description=f"{ctx.author.mention} даёт пощёчину {member.mention}",
            colour=000000
            )
            embed.set_image(url=slapjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def poke(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы тыкнуть")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете тыкнуть самого себя")
        if member.bot:
           return await ctx.send(
           "Вы не можете тыкнуть бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.pics/sfw/poke')
            slapjson=await request.json()
            embed=disnake.Embed(
            title="Приветствие",
            description=f"{ctx.author.mention} тыкает {member.mention}",
            colour=000000
            )
            embed.set_image(url=slapjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def leg(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы выпнуть")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете выпнуть самого себя")
        if member.bot:
           return await ctx.send(
           "Вы не можете выпнуть бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.pics/sfw/kick')
            kickjson=await request.json()
            embed=disnake.Embed(
            title="Выпнуть",
            description=f"{ctx.author.mention} выпнул {member.mention}",
            colour=000000
            )
            embed.set_image(url=kickjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)

    
    @commands.command()
    async def cringe(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.pics/sfw/cringe')
            cringejson=await request.json()
            embed=disnake.Embed(
            title="Съёживаться",
            description=f"{ctx.author.mention} съёживается",
            colour=000000
            )
            embed.set_image(url=cringejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def happy(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.pics/sfw/happy')
            happyjson=await request.json()
            embed=disnake.Embed(
            title="Съёживаться",
            description=f"{ctx.author.mention} счастлив",
            colour=000000
            )
            embed.set_image(url=happyjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def bully(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы похулиганить")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете похулиганить с самим собой")
        if member.bot:
           return await ctx.send(
           "Вы не можете похулиганить с ботом")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.pics/sfw/bully')
            bullyjson=await request.json()
            embed=disnake.Embed(
            title="Хулиганить",
            description=f"{ctx.author.mention} хулиганит с {member.mention}",
            colour=000000
            )
            embed.set_image(url=bullyjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def angry(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/angry')
            angryjson=await request.json()
            embed=disnake.Embed(
            title="Злиться",
            description=f"{ctx.author.mention} злится",
            colour=000000
            )
            embed.set_image(url=angryjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def love(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы признаться в любви")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете признаваться в любви с самим собой")
        if member.bot:
           return await ctx.send(
           "Вы не можете похулиганить с ботом")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/love')
            lovejson=await request.json()
            embed=disnake.Embed(
            title="Любовь",
            description=f"{ctx.author.mention} признаётся в любви {member.mention}",
            colour=000000
            )
            embed.set_image(url=lovejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def laugh(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/laugh')
            laughjson=await request.json()
            embed=disnake.Embed(
            title="Смеяться",
            description=f"{ctx.author.mention} смеётся",
            colour=000000
            )
            embed.set_image(url=laughjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def run(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/run')
            runjson=await request.json()
            embed=disnake.Embed(
            title="Бежать",
            description=f"{ctx.author.mention} бежит",
            colour=000000
            )
            embed.set_image(url=runjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def shoot(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы стрелять")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете стрелять в себя")
        if member.bot:
           return await ctx.send(
           "Вы не можете стрелять в бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/shoot')
            shootjson=await request.json()
            embed=disnake.Embed(
            title="Стрелять",
            description=f"{ctx.author.mention} стреляет в {member.mention}",
            colour=000000
            )
            embed.set_image(url=shootjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def shrug(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/shrug')
            shrugjson=await request.json()
            embed=disnake.Embed(
            title="Пожимать плечами",
            description=f"{ctx.author.mention} пожимает плечами",
            colour=000000
            )
            embed.set_image(url=shrugjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def sip(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/sip')
            sipjson=await request.json()
            embed=disnake.Embed(
            title="Пить",
            description=f"{ctx.author.mention} пьёт",
            colour=000000
            )
            embed.set_image(url=sipjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def sleepy(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/sleepy')
            sleepyjson=await request.json()
            embed=disnake.Embed(
            title="Засыпать",
            description=f"{ctx.author.mention} засыпает",
            colour=000000
            )
            embed.set_image(url=sleepyjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def stab(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы ударить ножом")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете ударить ножом самого себя")
        if member.bot:
           return await ctx.send(
           "Вы не можете ударить ножом в бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/stab')
            stabjson=await request.json()
            embed=disnake.Embed(
            title="Удар ножом",
            description=f"{ctx.author.mention} ударил ножом {member.mention}",
            colour=000000
            )
            embed.set_image(url=stabjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def stare(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы пристально смотреть")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете пристально смотреть на самого себя")
        if member.bot:
           return await ctx.send(
           "Вы не можете пристально смотреть на бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/stare')
            starejson=await request.json()
            embed=disnake.Embed(
            title="Пристальный взгляд",
            description=f"{ctx.author.mention} пристально смотрит на {member.mention}",
            colour=000000
            )
            embed.set_image(url=starejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def suicide(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/suicide')
            suicidejson=await request.json()
            embed=disnake.Embed(
            title="Самоубийство",
            description=f"{ctx.author.mention} совершил самоубийство",
            colour=000000
            )
            embed.set_image(url=suicidejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def tease(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы дразнить")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете дразнить самого себя")
        if member.bot:
           return await ctx.send(
           "Вы не можете дразнить бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/tease')
            teasejson=await request.json()
            embed=disnake.Embed(
            title="Дразнить",
            description=f"{ctx.author.mention} дразнит {member.mention}",
            colour=000000
            )
            embed.set_image(url=teasejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def think(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/think')
            thinkjson=await request.json()
            embed=disnake.Embed(
            title="Подумать",
            description=f"{ctx.author.mention} думает",
            colour=000000
            )
            embed.set_image(url=thinkjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def thumbsup(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы показать большой палец")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете показать большой палец самому себе")
        if member.bot:
           return await ctx.send(
           "Вы не можете показать большой палец боту")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/thumbsup')
            thumbsupjson=await request.json()
            embed=disnake.Embed(
            title="Большой палец вверх",
            description=f"{ctx.author.mention} показал большой палец {member.mention}",
            colour=000000
            )
            embed.set_image(url=thumbsupjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def midfing(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы показать средний палец")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете показать средний палец самому себе")
        if member.bot:
           return await ctx.send(
           "Вы не можете показать средний палец боту")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/midfing')
            midfingjson=await request.json()
            embed=disnake.Embed(
            title="Средний палец",
            description=f"{ctx.author.mention} показал средний палец {member.mention}",
            colour=000000
            )
            embed.set_image(url=midfingjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def nervous(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/nervous')
            nervousjson=await request.json()
            embed=disnake.Embed(
            title="Нервничать",
            description=f"{ctx.author.mention} нервничает",
            colour=000000
            )
            embed.set_image(url=nervousjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def nuzzle(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы прижаться носом")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете прижаться носом к самому себе")
        if member.bot:
           return await ctx.send(
           "Вы не можете прижаться носом к боту")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/nuzzle')
            nuzzlejson=await request.json()
            embed=disnake.Embed(
            title="Прижаться носом",
            description=f"{ctx.author.mention} прижимается носом к {member.mention}",
            colour=000000
            )
            embed.set_image(url=nuzzlejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def peck(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы клюнуть")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете клюнуть самого себя")
        if member.bot:
           return await ctx.send(
           "Вы не можете клюнуть в бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/peck')
            nuzzlejson=await request.json()
            embed=disnake.Embed(
            title="Клюнуть",
            description=f"{ctx.author.mention} клюёт {member.mention}",
            colour=000000
            )
            embed.set_image(url=nuzzlejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def pout(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы надуться")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете надуться на самого себя")
        if member.bot:
           return await ctx.send(
           "Вы не можете надуться на бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/pout')
            nuzzlejson=await request.json()
            embed=disnake.Embed(
            title="Надуться",
            description=f"{ctx.author.mention} надулся на {member.mention}",
            colour=000000
            )
            embed.set_image(url=nuzzlejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def wag(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы взмахнуть")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете взмахнуть самому себе")
        if member.bot:
           return await ctx.send(
           "Вы не можете надуться на бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/wag')
            wagjson=await request.json()
            embed=disnake.Embed(
            title="Взмахнуть",
            description=f"{ctx.author.mention} взмахнул на {member.mention}",
            colour=000000
            )
            embed.set_image(url=wagjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def yes(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы согласиться")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете согласиться с самим собой")
        if member.bot:
           return await ctx.send(
           "Вы не можете согласиться с ботом")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/yes')
            yesjson=await request.json()
            embed=disnake.Embed(
            title="Согласиться",
            description=f"{ctx.author.mention} согласился с {member.mention}",
            colour=000000
            )
            embed.set_image(url=yesjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def nope(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы отказаться")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете отказаться с самим собой")
        if member.bot:
           return await ctx.send(
           "Вы не можете сказать нет боту")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/nope')
            nopejson=await request.json()
            embed=disnake.Embed(
            title="Отказаться",
            description=f"{ctx.author.mention} отказался с {member.mention}",
            colour=000000
            )
            embed.set_image(url=nopejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def tickle(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы пощекотать")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете пощекотать самого себя")
        if member.bot:
           return await ctx.send(
           "Вы не можете сказать нет боту")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/tickle')
            ticklejson=await request.json()
            embed=disnake.Embed(
            title="Щекотка",
            description=f"{ctx.author.mention} щекотит {member.mention}",
            colour=000000
            )
            embed.set_image(url=ticklejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)

   
    @commands.command()
    async def facepalm(self, ctx):
        async with aiohttp.ClientSession() as session:
           request=await session.get('https://some-random-api.com/animu/face-palm')
           facepalmjson=await request.json()
           embed=disnake.Embed(
           title="Закрыть лицо",
           description=f"{ctx.author.mention} закрыл лицо",
           colour=000000
           )
           embed.set_image(url=facepalmjson['url'])
           embed.set_footer(text="ForzaBot|Ролевые игры")
           await ctx.send(embed=embed)

   
    @commands.command()
    async def sad(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/sad')
            sadjson=await request.json()
            embed=disnake.Embed(
            title="Грустить",
            description=f"{ctx.author.mention} грустит",
            colour=000000
            )
            embed.set_image(url=sadjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def punch(self, ctx, member:disnake.Member=None):
         if member is None:
            return await ctx.send(
            "Укажите пользователя чтобы ударить")
         if member == ctx.author:
            return await ctx.send(
            "Вы не можете ударить самого себя")
         if member.bot:
            return await ctx.send(
            "Вы не можете ударить бота")
         async with aiohttp.ClientSession() as session:
             request=await session.get('https://waifu.it/api/v4/punch')
             punchjson=await request.json()
             embed=disnake.Embed(
             title="Удар кулаком",
             description=f"{ctx.author.mention} ударяет {member.mention}",
             colour=000000
             )
             embed.set_image(url=punchjson['url'])
             embed.set_footer(text="ForzaBot|Ролевые игры")
             await ctx.send(embed=embed)

   
    @commands.command()
    async def lurk(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/lurk')
            lurkjson=await request.json()
            embed=disnake.Embed(
            title="Скрываться",
            description=f"{ctx.author.mention} скрылся",
            colour=000000
            )
            embed.set_image(url=lurkjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)

   
    @commands.command()
    async def panic(self, ctx):
         async with aiohttp.ClientSession() as session:
             request=await session.get('https://waifu.it/api/v4/panic')
             panicjson=await request.json()
             embed=disnake.Embed(
             title="Паника",
             description=f"{ctx.author.mention} паникует",
             colour=000000
             )  
             embed.set_image(url=panicjson['url'])
             embed.set_footer(text="ForzaBot|Ролевые игры")
             await ctx.send(embed=embed)

   
    @commands.command()
    async def hold(self, ctx, member:disnake.Member=None):
        if member is None:
          return await ctx.send(
          "Укажите пользователя чтобы удержать")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете удержать самого себя")
        if member.bot:
           return await ctx.send(
           "Вы не можете ударить бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/hold')
            holdjson=await request.json()
            embed=disnake.Embed(
            title="Удержать",
            description=f"{ctx.author.mention} удерживает {member.mention}",
            colour=000000
            )
            embed.set_image(url=holdjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def bored(self, ctx):
         async with aiohttp.ClientSession() as session:
             request=await session.get('https://waifu.it/api/v4/bored')
             boredjson=await request.json()
             embed=disnake.Embed(
             title="Скучно",
             description=f"{ctx.author.mention} стало скучно",
             colour=000000
             )
             embed.set_image(url=boredjson['url'])
             embed.set_footer(text="ForzaBot|Ролевые игры")
             await ctx.send(embed=embed)

   
    @commands.command()
    async def disgust(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы показать отвращение")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете показать отвращение самому себе")
        if member.bot:
           return await ctx.send(
           "Вы не можете показать отвращение боту")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/disgust')
            disgustjson=await request.json()
            embed=disnake.Embed(
            title="Отвращение",
            description=f"У {ctx.author.mention} отвращение от {member.mention}",
            colour=000000
            )
            embed.set_image(url=disgustjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def hi(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы поздороваться")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете здороваться с самим собой")
        if member.bot:
           return await ctx.send(
           "Вы не здороваться с ботом")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/hi')
            hijson=await request.json()
            embed=disnake.Embed(
            title="Поприветствовать",
            description=f"{ctx.author.mention} здоровается с {member.mention}",
            colour=000000
            )
            embed.set_image(url=hijson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def bye(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
            "Укажите пользователя чтобы попрощаться")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете прощаться с самим собой")
        if member.bot:
           return await ctx.send(
           "Вы не можете прощаться с ботом")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/bye')
            byejson=await request.json()
            embed=disnake.Embed(
            title="Попрощаться",
            description=f"{ctx.author.mention} прощается с {member.mention}",
            colour=000000
            )
            embed.set_image(url=byejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def cheer(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы попрощаться")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете подбадривать себя")
        if member.bot:
           return await ctx.send(
           "Вы не можете подбадривать бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/cheer')
            cheerjson=await request.json()
            embed=disnake.Embed(
            title="Подбадривать",
            description=f"{member.mention} подбадривает {ctx.author.mention}",
            colour=000000
            )
            embed.set_image(url=cheerjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)


    @commands.command()
    async def die(self, ctx):
          async with aiohttp.ClientSession() as session:
              request=await session.get('https://waifu.it/api/v4/die')
              diejson=await request.json()
              embed=disnake.Embed(
              title="Умирать",
              description=f"{ctx.author.mention} умирает",
              colour=000000
              )
              embed.set_image(url=diejson['url'])
              embed.set_footer(text="ForzaBot|Ролевые игры")
              await ctx.send(embed=embed)


    @commands.command()
    async def chase(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/chase')
            chasejson=await request.json()
            embed=disnake.Embed(
            title="Погнаться",
            description=f"{ctx.author.mention} гоняется",
            colour=000000
            )
            embed.set_image(url=chasejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)

    
    @commands.command()
    async def yawn(self, ctx):
        async with aiohttp.ClientSession() as session:
             request=await session.get('https://nekos.best/api/v2/yawn')
             yawnjson=await request.json()
             embed=disnake.Embed(
             title="Зевать",
             description=f"{ctx.author.mention} зевает",
             colour=000000
             )
             embed.set_image(url=yawnjson['url'])
             embed.set_footer(text="ForzaBot|Ролевые игры")
             await ctx.send(embed=embed)

    
    @commands.command()
    async def sleep(self, ctx):
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://nekos.best/api/v2/sleep')
            sleepjson=await request.json()
            embed=disnake.Embed(
            title="Спать",
            description=f"{ctx.author.mention} спит",
            colour=000000
            )
            embed.set_image(url=sleepjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)

    
    @commands.command()
    async def nod(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы кивнуть")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете кивнуть самому себе")
        if member.bot:
           return await ctx.send(
           "Вы не можете кивнуть боту")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://nekos.best/api/v2/nod')
            nodjson=await request.json()
            embed=disnake.Embed(
            title="Кивнуть",
            description=f"{ctx.author.mention} кивнул {member.mention}",
            colour=000000
            )
            embed.set_image(url=nodjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)

    
    @commands.command()
    async def handshake(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы пожать руку")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете пожимать руку самому себе")
        if member.bot:
           return await ctx.send(
           "Вы не можете пожимать руку боту")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://nekos.best/api/v2/handshake')
            handshakejson=await request.json()
            embed=disnake.Embed(
            title="Пожимать руку",
            description=f"{ctx.author.mention} пожимает руку {member.mention}",
            colour=000000
            )
            embed.set_image(url=handshakejson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)

    
    @commands.command()
    async def baka(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы назвать бакой")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете называть себя бакой")
        if member.bot is True:
             return await ctx.send(
             "Вы не можете называть бакой бота")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://waifu.it/api/v4/baka')
            hugjson=await request.json()
            embed=disnake.Embed(
            title="Бака",
            description=f"{ctx.author.mention} называет бакой {member.mention}",
            colour=000000
            )
            embed.set_image(url=hugjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)

    
    @commands.command()
    async def tail(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы спровоцировать")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете провоцировать самого себя")
        if member.bot:
           return await ctx.send(
           "Вы не можете вилять хвостом перед ботом")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://purrbot.site/api/img/sfw/tail/gif')
            tailjson=await request.json()
            embed=disnake.Embed(
            title="Провоцировать",
            description=f"{ctx.author.mention} провоцирует {member.mention}",
            colour=000000
            )
            embed.set_image(url=triggeredjson['url'])
            embed.set_footer(text="ForzaBot|Ролевые игры")
            await ctx.send(embed=embed)

    
    @commands.command()
    async def airkiss(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы послать воздушный поцелуй")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете послать воздушный поцелуй самому себе")
        if member.bot:
           return await ctx.send(
           "Вы не можете послать воздушный поцелуй боту")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://api.otakugifs.xyz/gif?reaction=airkiss')
            airkissjson=await request.json()
            embed=disnake.Embed(
            title="Воздушный поцелуй",
            description=f"{ctx.author.mention} посылает воздушный поцелуй {member.mention}",
            colour=000000
            )
            embed.set_image(url=airkissjson['url'])
            embed.set_footer(text="EnergyBot|Ролевые игры")
            await ctx.send(embed=embed)

    @commands.command()
    async def triggered(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы спровоцировать")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете провоцировать самого себя")
        if member.bot:
           return await ctx.send(
           "Вы не можете провоцировать бота")
        async with aiohttp.ClientSession() as session:
             request=await session.get('https://waifu.it/api/v4/triggered')
             triggeredjson=await request.json()
             embed=disnake.Embed(
             title="Провоцировать",
             description=f"{ctx.author.mention} провоцирует {member.mention}",
             colour=000000
             )
             embed.set_image(url=triggeredjson['url'])
             embed.set_footer(text="ForzaBot|Ролевые игры")
             await ctx.send(embed=embed)

    
    @commands.command()
    async def bleh(self, ctx, member:disnake.Member=None):
        if member is None:
           return await ctx.send(
           "Укажите пользователя чтобы сказать «Тьфу»")
        if member == ctx.author:
           return await ctx.send(
           "Вы не можете сказать «Тьфу» самому себе")
        if member.bot:
           return await ctx.send(
           "Вы не можете сказать боту «Тьфу»")
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://nekos.best/api/v2/bleh')
            blehjson=await request.json()
            embed=disnake.Embed(
            title="Тьфу",
            description=f"{ctx.author.mention} говорит «Тьфу» {member.mention}",
            colour=000000
            )
            embed.set_image(url=blehjson['results'][0]['url'])
            embed.set_footer(text="EnergyBot|Ролевые игры")
            await ctx.send(embed=embed)


def setup(bot):
    bot.add_cog(RolePlay(bot))
