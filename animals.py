import disnake
from disnake.ext import commands
import aiohttp

class Animals(commands.Cog):
    def __init__(self, bot):
        self.bot=bot
    @commands.Cog.listener()
    async def on_ready(self):
        print("Модуль {} загружен".format(self.__class__.__name__))

    
    @commands.command()
    async def dog(self, ctx):
        if isinstance(ctx.channel, disnake.DMChannel):
            return
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://some-random-api.ml/img/dog')
            dogjson=await request.json()
        embed=disnake.Embed(
        title="Милые пёсики",
        colour=000000
        )
        embed.set_image(url=dogjson['link'])
        await ctx.send(embed=embed)


    @commands.command()
    async def cat(self, ctx):
        if isinstance(ctx.channel, disnake.DMChannel):
            return
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://some-random-api.ml/img/cat')
            catjson=await request.json()
            embed=disnake.Embed(
            title="Пушистые котики",
            colour=000000
            )
            embed.set_image(url=catjson['link'])
            await ctx.send(embed=embed)


    @commands.command()
    async def bird(self, ctx):
        if isinstance(ctx.channel, disnake.DMChannel):
            return
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://some-random-api.ml/img/bird')
            birdjson=await request.json()
            embed=disnake.Embed(
            title="Порхающая птица",
            colour=000000
            )
            embed.set_image(url=birdjson['link'])
            await ctx.send(embed=embed)


    @commands.command()
    async def fox(self, ctx):
        if isinstance(ctx.channel, disnake.DMChannel):
            return
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://some-random-api.ml/img/fox')
            foxjson=await request.json()
            embed=disnake.Embed(
            title="Коварная лиса",
            colour=000000
            )
            embed.set_image(url=foxjson['link'])
            await ctx.send(embed=embed)


    @commands.command()
    async def kangaroo(self, ctx):
        if isinstance(ctx.channel, disnake.DMChannel):
            return
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://some-random-api.com/animal/kangaroo')
            kangaroojson=await request.json()
            embed=disnake.Embed(
            title="Прыгающий кенгуру",
            colour=000000
            )
            embed.set_image(url=kangaroojson['link'])
            await ctx.send(embed=embed)


    @commands.command()
    async def koala(self, ctx):
        if isinstance(ctx.channel, disnake.DMChannel):
            return
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://some-random-api.com/animal/koala')
            koalajson=await request.json()
            embed=disnake.Embed(
            title="Миленькая коала",
            colour=000000
            )
            embed.set_image(url=koalajson['link'])
            await ctx.send(embed=embed)


    @commands.command()
    async def panda(self, ctx):
        if isinstance(ctx.channel, disnake.DMChannel):
            return
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://some-random-api.com/animal/panda')
            pandajson=await request.json()
            embed=disnake.Embed(
            title="Большой медведь",
            colour=000000
            )
            embed.set_image(url=pandajson['link'])
            await ctx.send(embed=embed)


    @commands.command()
    async def raccoon(self, ctx):
        if isinstance(ctx.channel, disnake.DMChannel):
            return
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://some-random-api.com/animal/raccoon')
            raccoonjson=await request.json()
            embed=disnake.Embed(
            title="Дружелюбный енотик",
            colour=000000
            )
            embed.set_image(url=raccoonjson['link'])
            await ctx.send(embed=embed)

    
    @commands.command()
    async def redpanda(self, ctx):
        if isinstance(ctx.channel, disnake.DMChannel):
            return
        async with aiohttp.ClientSession() as session:
            request=await session.get('https://some-random-api.com/animal/red_panda')
            redpandajson=await request.json()
            embed=disnake.Embed(
            title="Красненькая милашка",
            colour=000000
            )
            embed.set_image(url=redpandajson['link'])
            await ctx.send(embed=embed)

def setup(bot):
    bot.add_cog(Animals(bot))
