import disnake
from disnake.ext import commands
import aiohttp
from datetime import datetime

class Image(commands.Cog):
    def __init__(self, bot):
        self.bot=bot
    @commands.Cog.listener()
    async def on_ready(self):
        print("Модуль {} загружен".format(self.__class__.__name__))

@commands.command()
async def minion(self, ctx):
    if isinstance(ctx.channel, disnake.DMChannel):
        return
    async with aiohttp.ClientSession() as session:
        request=await session.get('https://benny.fun/api/minion?json=true')
        minionjson=await request.json()
        embed=disnake.Embed(
        title="Милые пёсики",
        colour=000000
        )
        embed.set_image(url=minionjson['url'])
        timestamp=datetime.now()
        await ctx.send(embed=embed)


@commands.command()
async def waifu(self, ctx):
    if isinstance(ctx.channel, disnake.DMChannel):
        return
    async with aiohttp.ClientSession() as session:
        request=await session.get('https://waifu.pics/sfw/waifu')
        waifujson=await request.json()
        embed=disnake.Embed(
        title="Вайфу",
        colour=000000
        )
        embed.set_image(url=waifujson['url'])
        timestamp=datetime.now()
        await ctx.send(embed=embed)


@commands.command()
async def neko(self, ctx):
    if isinstance(ctx.channel, disnake.DMChannel):
        return
    async with aiohttp.ClientSession() as session:
        request=await session.get('https://waifu.pics/sfw/neko')
        nekojson=await request.json()
        embed=disnake.Embed(
        title="Нэко",
        colour=000000
        )
        embed.set_image(url=nekojson['url'])
        timestamp=datetime.now()
        await ctx.send(embed=embed)


@commands.command()
async def megumin(self, ctx):
    if isinstance(ctx.channel, disnake.DMChannel):
        return
    async with aiohttp.ClientSession() as session:
        request=await session.get('https://waifu.pics/sfw/megumin')
        meguminjson=await request.json()
        embed=disnake.Embed(
        title="Вайфу",
        colour=000000
        )
        embed.set_image(url=meguminjson['url'])
        timestamp=datetime.now()
        await ctx.send(embed=embed)


@commands.command()
async def sninobu(self, ctx):
    if isinstance(ctx.channel, disnake.DMChannel):
        return
    async with aiohttp.ClientSession() as session:
        request=await session.get('https://waifu.pics/sfw/sninobu')
        sninobujson=await request.json()
        embed=disnake.Embed(
        title="Синобу",
        colour=000000
        )
        embed.set_image(url=sninobujson['url'])
        timestamp=datetime.now()
        await ctx.send(embed=embed)

def setup(bot):
    bot.add_cog(Image(bot))