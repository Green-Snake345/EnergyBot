import disnake
from disnake.ext import commands
from random import randint
import random2
import asyncio
import requests
import json
import platform
import datetime
import time
import transliterate
from googletrans import Translator
import wikipedia
import psutil
from humanize import naturalsize
from os import getpid

warnings={}

backups={}

games={}

user_genders={}

status_bot={"online": "В сети",
            "offline": "Не в сети",
            "idle": "Не активен",
            "dnd": "Не беспокоить",
            "playing": "Играет в",
            "streaming": "Стримит",
            "competing": "Соревнуется в"}

status={"online": "В сети",
        "offline": "Не в сети",
        "idle": "Не активен",
        "dnd": "Не беспокоить"}

bot={"true": "Да",
     "false": "Нет"}

verification_level={
"none": "Отсутствует",
"low": "Низкий",
"medium": "Средний",
"high": "Высокий",
"highest": "Самый высокий"}

bot_activity={
"playing": "Играет",
"streaming": "Стримит",
"listening": "Слушает",
"watching": "Смотрит"}

system={
"windows": "Windows",
"linux": "Linux"}

status_owner={"online": "В сети",
              "offline": "Не в сети",
              "idle": "Не активен",
              "dnd": "Не беспокоить"}

owner_bot={"true": "Да",
           "false": "Нет"}

description_guild={
"none": "Отсутствует"}

def convert(time):
    pos=["с","м","ч","д"]
    time_dict={"с" : 1, "м" : 60, "ч" : 3600, "д": 3600*24}
    unit=time[-1]
    if unit not in pos:
       return -1
    try:
       val=int(time[:-1])
    except ValueError:
        return -2
    return val*time_dict[unit]
    
class Commands(commands.Cog):
    def __init__(self, bot):
        self.bot=bot
        @commands.Cog.listener()
        async def on_ready(self):
            print("Модуль {} загружен".format(self.__class__.__name__))


        @commands.command()
        async def ping(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            await ctx.send(f"Понг! {round(self.bot.latency*1000)}мс")


        @commands.command()
        async def random(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            await ctx.send(randint(1,100))


        @commands.command()
        async def say(self, ctx, *, message:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if message is None:
               return await ctx.send(
               "Укажите сообщение")
            await ctx.message.delete()
            await ctx.send(
            f"{message}".format(message))


        @commands.command()
        async def sayembed(self, ctx, *, message:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if message is None:
               return await ctx.send(
               "Укажите сообщение")
            await ctx.message.delete()
            embed=disnake.Embed(
            description=f"{message}".format(message),
            colour=000000
            )
            embed.set_footer(text="ForzaBot|Утилиты")
            await ctx.send(embed=embed)

        
        @commands.command()
        async def edit(self, ctx, *, message:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if ctx.message.reference is None:
                return await ctx.send(
                "Сначала необходимо сослаться на сообщение для редактирования")
            try:
                original=await ctx.channel.fetch_message(ctx.message.reference.message.id)
                if original is None:
                   return await ctx.send(
                   "Укажите новый текст для сообщения")
                if message is not None:                   
                    await original.edit(content=message)                
                    await ctx.send("Сообщение успешно отредактировано")
            except disnake.NotFound:
                await ctx.send(
                "Сообщение для редактирования не найдено")
            except AttributeError:
                await ctx.send(
                "Сначала используйте команду say")
            except Exception as error:
                await ctx.send(
                f"Произошла ошибка: {str(error)}")

        
        @commands.command()
        @commands.has_permissions(administrator=True)
        async def ban(self, ctx, member:disnake.Member=None, *, reason:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return    
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if member is None:
               return await ctx.send(
               "Укажите пользователя")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if reason is None:
               return await ctx.send(
               "Укажите причину")
            await member.ban(reason=reason)
            embed.set_footer(text="ForzaBot|Модерация")
            await ctx.send(
            embed=disnake.Embed(title="Пользователь забанен",description=f"Пользователь {member.mention} был забанен\nПричина: {reason}",colour==000000))
            

        @commands.command()
        @commands.has_permissions(administrator=True)
        async def kick(self, ctx, member:disnake.Member=None, *, reason:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return     
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if member is None:
               return await ctx.send(
               "Укажите пользователя")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if reason is None:
               return await ctx.send(
               "Укажите причину")
            if member == ctx.author:
               return await ctx.send(
               "Вы не можете выгнать себя")
            if member and member.top_role.position >= ctx.author.top_role.position:
               return await ctx.send(
               "Вы не можете выгнать пользователя, у которого роль выше вашей роли")
            await member.kick(reason=reason)
            embed.set_footer(text="ForzaBot|Модерация")
            await ctx.send(
            embed=disnake.Embed(title="Пользователь кикнут",description=f"Пользователь {member.mention} был кикнут\nПричина: {reason}",colour=000000))

                
        @commands.command()
        @commands.has_permissions(administrator=True)
        async def unban(self, ctx, id:int=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if id is None:
               return await ctx.send(
               "Укажите ID пользователя")
            if not id:
                return await ctx.send(
                "ID не найден")
            user=await self.bot.fetch_user(id)
            await ctx.guild.unban(user)
            embed.set_footer(text="ForzaBot|Модерация")
            await ctx.send(
            embed=disnake.Embed(title="Пользователь кикнут",description=f"Пользователь {member.mention} был разбанен",colour=000000))
            embed.set_footer(text="ForzaBot|Модерация")
            await ctx.send(embed=embed)
                
                
        @commands.command()
        @commands.has_permissions(administrator=True)
        async def mute(self, ctx, member:disnake.Member=None):        
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if member is None:
               return await ctx.send(
               "Укажите пользователя")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if member == ctx.author:
               return await ctx.send(
               "Вы не можете заглушить себя")
            if member and member.top_role.position >= ctx.author.top_role.position:
               return await ctx.send(
               "Вы не можете заглушить пользователя, у которого роль выше вашей роли")
            if member.bot is True:
               return await ctx.send(
               "Вы не можете заглушать ботов")
            await member.move_to(channel=None)
            muteRole=disnake.utils.get(ctx.guild.roles, id="ID роли")
            if muteRole:
               await member.add_roles(muteRole)
               await ctx.send(
               embed=disnake.Embed(title="Мут",description=f"Пользователь {member.mention} был заглушен",colour=000000))
               embed.set_footer(text="ForzaBot|Модерация")
               await ctx.send(embed=embed)

                
        @commands.command()
        @commands.has_permissions(administrator=True)
        async def unmute(self, ctx, member:disnake.Member=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return  
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if member is None:
               return await ctx.send(
               "Укажите пользователя")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if member == ctx.author:
               return await ctx.send(
               "Вы не можете разглушить себя")
            if member and member.top_role.position >= ctx.author.top_role.position:
               return await ctx.send(
               "Вы не можете разглушить пользователя, у которого роль выше вашей роли")
            muteRole=disnake.utils.get(ctx.guild.roles, id="ID роли")
            if muteRole:
               await member.remove_roles(muteRole)
               await ctx.send(
               embed=disnake.Embed(title="Размьют",description=f"Пользователь {member.mention} был разглушен",colour=000000))
               embed.set_footer(text="ForzaBot|Модерация")
               embed.set_footer(text="ForzaBot|Модерация")
                
        @commands.command()
        @commands.has_permissions(administrator=True)
        async def muted(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            muteRole=disnake.utils.get(ctx.guild.roles, id="ID роли")
            if muteRole:
                muted=[member for member in ctx.guild.members if muteRole in member.roles]
                if muted:
                   muted= ', '.join([member.mention for member in muted])
                   embed=disnake.Embed(
                   title="Заглушенные пользователи",
                   colour=000000
                   )
                   embed.add_field(
                   name="Заглушенные пользователи:",
                   value=muted,
                   inline=True
                   )
                   embed.set_footer(text="ForzaBot|Модерация")
                   await ctx.send(embed=embed)
                else:
                    await ctx.send(
                    "Нет заглушенных пользователей")
            else:
                await ctx.send(
                "Роль мута не найдена")


        @commands.command()
        @commands.has_permissions(administrator=True)
        async def tempmute(self, ctx, member:disnake.Member=None, time:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return 
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            time_letter=time[-1:]
            time_numbers=int(time[:-1])
            def t(time_letter):
                if time_letter == 's':
                    return 1
                if time_letter == 'm':
                    return 60
                if time_letter == 'h':
                    return 60*60
                if time_letter == 'd':
                    return 60*60*24
            if member is None:
                return await ctx.send(
                "Укажите пользователя")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if not time:
                return await ctx.send(
                "Продолжительность не найдена")
            if time is None:
               return await ctx.send(
               "Укажите продолжительность")
            if member == ctx.author:
               return await ctx.send(
               "Вы не можете заглушить себя на время")
            if member and member.top_role.position >= ctx.author.top_role.position:
               return await ctx.send(
               "Вы не можете заглушить пользователя на время, у которого роль выше вашей роли")
            muteRole=disnake.utils.get(ctx.guild.roles, id="ID роли")
            if not muteRole:
                return await ctx.send(
                "Роль для мута не найдена")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if not time:
                return await ctx.send(
                "Продолжительность не найдена")
            await member.add_roles(muteRole)
            await ctx.send(
            embed=disnake.Embed(title="Мут",description=f"Пользователь {member.mention} был заглушен\nВремя: {time}",colour=000000))
            embed.set_footer(text="ForzaBot|Модерация")
            await ctx.send(embed=embed)
            await asyncio.sleep(int(time_letter)*time_numbers)
            await member.remove_roles(muteRole)
            await ctx.send(
            embed=disnake.Embed(title="Размьют",description=f"Пользователь {member.mention} был разглушен",colour=000000))
            embed.set_footer(text="ForzaBot|Модерация")
            await ctx.send(embed=embed)

                
        @commands.command()
        @commands.has_permissions(administrator=True)
        async def tempban(self, ctx, member:disnake.Member=None, time:int=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if member is None:
               return await ctx.send(
                "Укажите пользователя")
            if time is None:
               return await ctx.send(
               "Укажите продолжительность")
            if member == ctx.author:
               return await ctx.send(
               "Вы не можете заблокировать себя")
            if member and member.top_role.position >= ctx.author.top_role.position:
               return await ctx.send(
               "Вы не можете заблокировать пользователя, у которого роль выше вашей роли")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if not time:
                return await ctx.send(
                "Продолжительность не найдена")
            time_str=str(time)
            time_letter=time_str[-1:]
            time_numbers=int(time_str[:-1])
            def t(time_letter):
                if time_letter == 's':
                    return 1
                if time_letter == 'm':
                    return 60
                if time_letter == 'h':
                    return 60*60
                if time_letter == 'd':
                    return 60*60*24
            await member.ban()
            await ctx.send(
            embed=disnake.Embed(title="Бан",description=f"Пользователь {member.mention} был забанен\nВремя {time}",colour=000000))
            embed.set_footer(text="ForzaBot|Модерация")
            await ctx.send(embed=embed)
            await asyncio.sleep(int(time_letter)*time_numbers)
            await member.unban()
            await ctx.send(
            embed=disnake.Embed(title="Разбан",description=f"Пользователь {member.mention} был разбанен",colour=000000))
            embed.set_footer(text="ForzaBot|Модерация")
            await ctx.send(embed=embed)

                
        @commands.command()
        @commands.has_permissions(administrator=True)
        async def addrole(self, ctx, member:disnake.Member=None, role:disnake.Role=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if member is None:
               return await ctx.send(
               "Укажите пользователя")
            if role is None:
               return await ctx.send(
               "Укажите роль")
            if role in member.roles:
               return await ctx.send(
               "У пользователя уже есть эта роль")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if not role:
                return await ctx.send(
                "Роль не найдена")
            if role not in member.roles:
               await member.add_roles(role)
               await ctx.send(
               embed=disnake.Embed(title="Получение роли",description=f"Пользователь {member.mention} получает роль {role.mention}",colour=000000))
               embed.set_footer(text="ForzaBot|Модерация")
               await ctx.send(embed=embed)
            else:
                await ctx.send(
                embed=disnake.Embed(title="Роль уже получена",description=f"У пользователя {member.mention} уже есть роль {role.mention}",colour=000000))
                embed.set_footer(text="ForzaBot|Модерация")
                await ctx.send(embed=embed)

                
        @commands.command()
        @commands.has_permissions(administrator=True)
        async def removerole(self, ctx, member:disnake.Member=None, role:disnake.Role=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if member is None:
               return await ctx.send(
               "Укажите пользователя")
            if role is None:
               return await ctx.send(
               "Укажите роль")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if not role:
                return await ctx.send(
                "Роль не найдена")
            if role in member.roles:
               await member.remove_roles(role)
               await ctx.send(
               embed=disnake.Embed(title="Отбирание роли",description=f"У пользователя {member.mention} убрана роль {role.mention}",colour=000000))
               embed.set_footer(text="ForzaBot|Модерация")
               await ctx.send(embed=embed)
            else:
                await ctx.send(
                embed=disnake.Embed(title="Роль уже убрана",description=f"У пользователя {member.mention} уже убрана роль {role.mention}",colour=000000))
                embed.set_footer(text="ForzaBot|Модерация")
                await ctx.send(embed=embed)

        @commands.command()
        @commands.has_permissions(administrator=True)
        async def temprole(self, ctx, member:disnake.Member=None, role:disnake.Role=None, duration:int=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав для использования этой команды")
            if member is None:
               return await ctx.send(
               "Укажите пользователя")
            if role is None:
               return await ctx.send(
               "Укажите роль")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if not duration:
                return await ctx.send(
                "Продолжительность не найдена")
            if not role:
                return await ctx.send(
                "Роль не найдена")
            if role in member.roles:
                return await ctx.send(
                "У пользователя уже есть эта роль")
            if duration is None:
               return await ctx.send(
               "Укажите продолжительность")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            time_str=str(time)
            time_letter=time_str[-1:]
            time_numbers=int(time_str[:-1])
            def t(time_letter):
                if time_letter == 's':
                    return 1
                if time_letter == 'm':
                    return 60
                if time_letter == 'h':
                    return 60*60
                if time_letter == 'd':
                    return 60*60*24
            await member.add_roles(role)
            await ctx.send(
            embed=disnake.Embed(title="Получение роли",description=f"Пользователь {member.mention} получает роль {role.mention} на {duration} минут",colour=000000))
            embed.set_footer(text="ForzaBot|Модерация")
            await ctx.send(embed=embed)        
            await asyncio.sleep(int(time_letter)*time_numbers)
            await member.remove_roles(role)
            await ctx.send(
            embed=disnake.Embed(title="Отбирание роли",description=f"У пользователя {member.mention} убрана роль {role.mention}",colour=000000))
            embed.set_footer(text="ForzaBot|Модерация")
            await ctx.send(embed=embed)

        @commands.command()
        @commands.has_permissions(administrator=True)
        async def temproles(self, ctx, member:disnake.Member=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return 
            if member is None:
                member=ctx.author
            roles=[role for role in member.roles if role.is_temporary()]
            if not roles:
                await ctx.send(
                "Не найдены активные временные роли")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            else:
                roles='\n'.join([role.mention for role in roles])
                await ctx.send(embed=disnake.Embed(title="Активные временные роли пользователя",description=f"Активные временные роли у {member.mention}:\n{roles}",colour=000000))
                embed.set_footer(text="ForzaBot|Модерация")
                await ctx.send(embed=embed)

                
        @commands.command()
        @commands.has_permissions(administrator=True)
        async def warn(self, ctx, member:disnake.Member=None, reason:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if member is None:
               return await ctx.send(
               "Укажите пользователя")
            if member == ctx.author:
               return await ctx.send(
               "Вы не можете выдавать себе предупреждение")
            if reason is None:
               return await ctx.send(
               "Укажите причину")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if member.id not in warnings:
                warnings[member.id] = 1
            else:
                warnings[member.id] += 1
            await ctx.send(f"Пользователь {member.mention} предупреждён\n"
                           f"Причина: {reason}\n"
                           f"Предупреждений: {warnings[member.id]}")
            if warnings[member.id] == 3:
               await ctx.send(
               f"У пользователя {member.mention} достигнуто максимальное количество предупреждений")


        @commands.command()
        @commands.has_permissions(administrator=True)
        async def unwarn(self, ctx, member:disnake.Member=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if member is None:
                return await ctx.send(
                "Укажите пользователя")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if member == ctx.author:
               return await ctx.send(
               "Вы не можете выдавать себе предупреждение")
            if member.id in warnings and warnings[member.id] > 0:
                warnings[member.id] -= 1
                await ctx.send(f"Предупреждение с пользователя {member.mention} снято"
                               f"Осталось предупреждений: {warnings[member.id]}")
            else:
                await ctx.send(
                "У пользователя нет предупреждений или он не найден")


        @commands.command()
        @commands.has_permissions(administrator=True)
        async def warns(self, ctx, member:disnake.Member=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if member is None:
                return await ctx.send(
                "Укажите пользователя")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if member.id in warnings:
                await ctx.send(
                f"У пользователя {member.mention} {warnings[member.id]} предупреждений")
            else:
                await ctx.send(
                f"У пользователя {member.mention} нет предупреждений")


        @commands.command()
        async def tempwarn(self, ctx, member:disnake.Member=None, duration:int=None, *, reason:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if member is None:
               return await ctx.send(
               "Укажите пользователя")
            if member == ctx.author:
               return await ctx.send(
               "Вы не можете выдавать себе предупреждение")
            if reason is None:
               return await ctx.send(
               "Укажите причину")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if member.id in warnings:
               warnings[member.id] += 1
            else:
                warnings[member.id] = 1
                await ctx.send(
                f"Пользователь {member.mention} был предупреждён\nПричина: {reason}\nВсего предупреждений: {warnings[member.id]}")
                if member.id in warnings:
                   warnings[member.id] -= 1
                if warnings[member.id] == 0:
                   del warnings[member.id]
                   await ctx.send(
                   f"У пользователя {member.mention} предупреждение убрано")


        @commands.command()
        @commands.has_permissions(administrator=True)
        async def resetwarn(self, ctx, member:disnake.Member=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if member is None:
                return await ctx.send(
                "Укажите пользователя")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if member.id in warnings:
                warnings[member.id] = 0
                await ctx.send(
                f"Предупреждения пользователя {member.mention} сброшены")
            else:
                await ctx.send(
                f"У пользователя {member.mention} нет предупреждений")


        @commands.command()
        async def reverse(self, ctx, *, text:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if text is None:
               return await ctx.send(
               "Укажите текст")
            reverse=text[::-1]
            await ctx.send(reverse)


        @commands.command()
        async def set_prefix(self, ctx, prefix:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return 
            if prefix is None:
               return await ctx.send(
               "Укажите префикс")
            if not prefix:
                return await ctx.send(
                "Указанный префикс не найден")
            with open('prefixes.json', 'r') as f:
                prefixes=json.load(f)
            prefixes[str(ctx.guild.id)]=prefix
            with open('prefixes.json', 'w') as f:
                json.dump(prefixes, f, indent=4)
            await ctx.send(
            f"Префикс изменён на {prefix}")


        @commands.command()
        @commands.has_permissions(administrator=True)
        async def timeout(self, ctx, member:disnake.Member=None, duration:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return  
            duration_map={
                "s": 60,
                "m": 10*60,
                "h": 60*60,
                "d": 24*60*60,
                "w": 7*24*60*60,
                "mo": 30*24*60*60}
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if member is None:
               return await ctx.send(
                "Укажите пользователя")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if not duration:
                return await ctx.send(
                "Продолжительность не найдена")
            if duration is None:
               return await ctx.send(
               "Укажите продолжительность")
            if duration not in duration_map:
                await ctx.send(
                "Неверная продолжительность тайм-аута! Используйте: s, m, m, h, d, w, mo")
                return
            seconds=duration_map[duration]
            await member.edit(timeout=disnake.utils.utcnow()+datetime.timedelta
                              (seconds=seconds))
            await ctx.send(
            embed=disnake.Embed(title="Тайм-аут",description=f"{member.mention} получил тайм-аут на {duration} минут",colour=000000))
            embed.set_footer(text="ForzaBot|Модерация")
            await ctx.send(embed=embed)


        @commands.command()
        @commands.has_permissions(administrator=True)
        async def untimeout(self, ctx, member:disnake.Member=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if member is None:
               return await ctx.send(
                "Укажите пользователя")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            await member.edit(timeout=None)
            await ctx.send(
            embed=disnake.Embed(title="Тайм-аут убран",description=f"{member.mention} получил тайм-аут на {duration} минут",colour=000000))
            embed.set_footer(text="ForzaBot|Модерация")
            await ctx.send(embed=embed)

                
        @commands.command()
        async def botinfo(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return 
            embed=disnake.Embed(
            title="Информация о боте",
            colour=000000
            )
            embed.add_field(
            name="Бот:",
            value=self.bot.user.name,
            inline=True
            )
            embed.add_field(
            name="ID:",
            value=self.bot.user.id,
            inline=True
            )
            embed.add_field(
            name="Серверов:",
            value=len(self.bot.guilds),
            inline=True
            )
            embed.add_field(
            name="Пользователей:",
            value=len(set(self.bot.get_all_members())),
            inline=True
            )
            embed.add_field(
            name="Задержка:",
            value={round(self.bot.latency * 1000)},
            inline=True
            )
            embed.add_field(
            name="Библиотека:",
            value=disnake.__name__,
            inline=True
            )
            embed.add_field(
            name="Версия Python:",
            value=platform.python_version(),
            inline=True
            )
            embed.add_field(
            name="Версия библиотеки:",
            value=disnake.__version__,
            inline=True
            )
            embed.add_field(
            name="Разработчик:",
            value=self.bot.owner,
            inline=True
            )
            embed.add_field(
            name="Количество команд:",
            value=len(self.bot.commands),
            inline=True
            )
            embed.add_field(
            name="Количество отправленных сообщений:",
            value=len(self.bot.cached_messages),
            inline=True
            )
            embed.add_field(
            name="Статус:",
            value=status_bot[str(self.bot.status)],
            inline=True
            )
            embed.add_field(
            name="Дата создания:",
            value=self.bot.user.created_at.strftime("%d.%m.%Y %H:%M:%S"),
            inline=True
            )
            embed.add_field(
            name="Дата присоединения:",
            value=self.bot.user.joined_at.strftime("%d.%m.%Y %H:%M:%S"),
            inline=True
            )
            embed.add_field(
            name="Дискриминатор:",
            value=self.bot.user.discriminator,
            inline=True
            )
            embed.add_field(
            name="Префикс:",
            value=self.bot.command_prefix,
            inline=True
            )
            embed.add_field(
            name="Тег:",
            value=self.bot.user,
            inline=True
            )
            embed.add_field(
            name="Ссылка на аватар:",
            value=self.bot.user.avatar.url,
            inline=True
            )
            embed.add_field(
            name="Ссылка на баннер:",
            value=self.bot.user.banner.url,
            inline=True
            )
            embed.add_field(
            name="Упоминание:",
            value=self.bot.user.mention,
            inline=True
            )
            embed.add_field(
            name="Время безотказной работы:",
            value=int(time.time()),
            inline=True
            )
            embed.add_field(
            name="Нагрузка:",
            value=psutil.cpu_percent(),
            inline=True
            )
            embed.add_field(
            name="ОЗУ:",
            value=psutil.virtual_memory().percent,
            inline=True
            )
            embed.add_field(
            name="Активность:",
            value=bot_activity[str(self.bot.activity)],
            inline=True
            )
            embed.set_footer(text="ForzaBot|Информация")
            await ctx.send(embed=embed)


        @commands.command()
        async def userinfo(self, ctx, member:disnake.Member=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if member is None:
               member=ctx.author
            roles=list(member.roles)
            embed=disnake.Embed(
            title="Информация о пользователе",
            colour=000000
            )
            embed.add_field(
            name="Имя:",
            value=member.name,
            inline=True
            )
            embed.add_field(
            name="ID:",
            value=member.id,
            inline=True
            )
            embed.add_field(
            name="Никнейм:",
            value=member.display_name,
            inline=True
            )
            embed.add_field(
            name="Статус",
            value=status[str(member.status)],
            inline=True
            )
            if member.activity is not None:
               embed.add_field(
               name="Активность:",
               value=member.activity.name,
               inline=True
               )
            if member.joined_at is not None:
               embed.add_field(
               name="Дата присоединения:",
               value=member.joined_at.strftime("%d.%m.%Y %H:%M:%S"),
               inline=True
               )
            if member.created_at is not None:
               embed.add_field(
               name="Дата создания:",
               value=member.created_at.strftime("%d.%m.%Y %H:%M:%S"),
               inline=True
               )
               embed.add_field(
               name="Роли:",
               value=",".join(role.mention for role in roles),
               inline=True
               )
               embed.add_field(
               name="Самая высокая роль:",
               value=member.top_role.mention,
               inline=True
               )
               embed.add_field(
               name="Бот?",
               value=bot[str(member.bot)],
               inline=True
               )
               if member.avatar is not None:
                  embed.add_field(
                  name="Ссылка на аватар:",
                  value=member.avatar.url,
                  inline=True
                  )
                  embed.add_field(
                  name="Упоминание:",
                  value=member.mention,
                  inline=True
                  )
                  embed.add_field(
                  name="Дискриминатор:",
                  value=member.discriminator,
                  inline=True
                  )
                  gender=user_genders.get(
                  member.id, "Пол не указан")
                  embed.add_field(
                  name="Пол:",
                  value=gender,
                  inline=True
                  )
                  embed.set_footer(text="ForzaBot|Информация")
                  await ctx.send(embed=embed)


        @commands.command()
        async def serverinfo(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            embed=disnake.Embed(
            title="Информация о сервере",
            colour=000000
            )
            embed.add_field(
            name="Название:",
            value=ctx.guild.name,
            inline=True
            )
            embed.add_field(
            name="ID:",
            value=ctx.guild.id,
            inline=True
            )
            embed.add_field(
            name="Владелец:",
            value=ctx.guild.owner.name,
            inline=True
            )
            embed.add_field(
            name="Никнейм владельца:",
            value=ctx.guild.owner.display_name,
            inline=True
            )
            embed.add_field(
            name="ID владельца:",
            value=ctx.guild.owner.id,
            inline=True
            )
            embed.add_field(
            name="Участников:",
            value=len(ctx.guild.members),
            inline=True
            )
            embed.add_field(
            name="Ролей:",
            value=len(ctx.guild.roles),
            inline=True
            )
            embed.add_field(
            name="Каналов:",
            value=len(ctx.guild.channels),
            inline=True
            )
            embed.add_field(
            name="Текстовых каналов:",
            value=len(ctx.guild.text_channels),
            inline=True
            )
            embed.add_field(
            name="Голосовых каналов:",
            value=len(ctx.guild.voice_channels),
            inline=True
            )
            embed.add_field(
            name="Категорий:",
            value=len(ctx.guild.categories),
            inline=True
            )
            embed.add_field(
            name="Эмодзи:",
            value=len(ctx.guild.emojis),
            inline=True
            )
            embed.add_field(
            name="Участников по статусам:",
            value=[len(list(filter(lambda m: str(m.status) == "Онлайн", ctx.guild.members))),
            len(list(filter(lambda m: str(m.status) == "Неактивен", ctx.guild.members))),
            len(list(filter(lambda m: str(m.status) == "Не беспокоить", ctx.guild.members))),
            len(list(filter(lambda m: str(m.status) == "Не в сети", ctx.guild.members)))],
            inline=True
            )
            embed.add_field(
            name="Людей:",
            value=len(list(filter(lambda m: not m.bot, ctx.guild.members))),
            inline=True
            )
            embed.add_field(
            name="Ботов:",
            value=len(list(filter(lambda m: m.bot, ctx.guild.members))),
            inline=True
            )
            embed.add_field(
            name="Упоминание владельца:",
            value=ctx.guild.owner.mention,
            inline=True
            )
            embed.add_field(
            name="Главная роль владельца:",
            value=ctx.guild.owner.top_role.mention,
            inline=True
            )
            embed.add_field(
            name="Дата создания:",
            value=ctx.guild.created_at.strftime("%d.%m.%Y %H:%M:%S"),
            inline=True
            )
            embed.add_field(
            name="Уровень проверки:",
            value=verification_level[str(ctx.guild.verification_level)],
            inline=True
            )
            embed.add_field(
            name="Уровень буста:",
            value=ctx.guild.premium_tier,
            inline=True
            )
            embed.add_field(
            name="Количество бустов:",
            value=ctx.guild.premium_subscription_count,
            inline=True
            )
            embed.add_field(
            name="Стикеры:",
            value=len(ctx.guild.stickers),
            inline=True
            )
            embed.add_field(
            name="Регион:",
            value=ctx.guild.region,
            inline=True
            )
            embed.add_field(
            name="Форум-каналы:",
            value=len(ctx.guild.forum_channels),
            inline=True
            )
            embed.add_field(
            name="Канал с правилами:",
            value=ctx.guild.rules_channel,
            inline=True
            )
            embed.add_field(
            name="Количество веток:",
            value=len(ctx.guild.threads),
            inline=True
            )
            embed.add_field(
            name="Системный канал:",
            value=ctx.guild.system_channel,
            inline=True
            )
            embed.add_field(
            name="Подписчики нитро:",
            value=ctx.guild.premium_subscribers,
            inline=True
            )
            embed.add_field(
            name="Премиум-роль:",
            value=ctx.guild.premium_subscriber_role,
            inline=True
            )
            embed.add_field(
            name="Описание:",
            value=bot_activity[str(ctx.guild.description)],
            inline=True
            )
            embed.set_footer(text="ForzaBot|Информация")
            await ctx.send(embed=embed)


        @commands.command()
        async def roleinfo(self, ctx, role:disnake.Role=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return    
            if role is None:
               return await ctx.send(
               "Укажите роль")
            if not role:
                return await ctx.send(
                "Роль не найдена")
            embed=disnake.Embed(
            title="Информация о роли",
            colour=000000
            )
            embed.add_field(
            name="Название роли:",
            value=role.name,
            inline=True
            )
            embed.add_field(
            name="ID роли:",
            value=role.id,
            inline=True
            )
            embed.add_field(
            name="Позиция роли:",
            value=role.position,
            inline=True
            )
            embed.add_field(
            name="Цвет роли:",
            value=role.color,
            inline=True
            )
            embed.add_field(
            name="Упоминание роли:",
            value=role.mention,
            inline=True
            )
            embed.add_field(
            name="Дата создания:",
            value=role.created_at.strftime("%d.%m.%Y %H:%M:%S"),
            inline=True
            )
            embed.add_field(
            name="Участников с ролью:",
            value=len(role.members),
            inline=True
            )
            embed.add_field(
            name="Людей с ролью:",
            value=len(list(filter(lambda m: not m.bot, role.members))),
            inline=True
            )
            embed.add_field(
            name="Ботов с ролью:",
            value=len(list(filter(lambda m: m.bot, role.members))),
            inline=True
            )
            embed.add_field(
            name="Права роли:",
            value=role.permissions,
            inline=True
            )
            embed.add_field(
            name="Интеграция:",
            value=role.is_integration(),
            inline=True
            )
            embed.set_footer(text="ForzaBot|Информация")
            await ctx.send(embed=embed)


        @commands.command()
        async def create_invite(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            try:
                invite=await ctx.channel.create_invite(max_age=0, max_uses=0)
                await ctx.send(
                f"Приглашение создано: {invite.url}")
            except Exception as error:
                await ctx.send(
                f"Произошла ошибка: {str(error)}")


        @commands.command()
        async def delete_invite(self, ctx, code:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if code is None:
               return await ctx.send(
               "Укажите код приглашения для удаления")
            try:
                invite=await ctx.guild.fetch_invite(code)
                if invite.guild.id == ctx.guild.id:
                    await invite.delete()
                    await ctx.send(
                    f"Приглашение {code} было удалено")
                else:
                    await ctx.send(
                    "Приглашение не найдено или не принадлежит этому серверу")
            except disnake.NotFound:
                await ctx.send(
                "Приглашение не найдено")
            except Exception as error:
                await ctx.send(
                f"Произошла ошибка: {str(error)}")


        @commands.command()
        async def backup(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            guild_data={
            "guild name": ctx.guild.name,
            "channels": [],
            "roles": [],
            "emojis": []}
            for channel in ctx.guild.channels:
                channel_info={
                "name channel": channel.name,
                "type": str(channel.type)}
                guild_data["channels"].append(channel_info)
            for role in ctx.guild.roles:
                role_info={
                "name": role.name,
                "color": role.color.to_rgb(),
                "permissions": role.permissions.value,
                "position": role.position}
                guild_data["roles"].append(role_info)
            for category in ctx.guild.categories:
                category_info={
                "category name": category.name,
                "channels": []}
                for channel in category.channels:
                    channel_info={
                    "name channel": channel.name,
                    "type": str(channel.type)}
                    guild_data["channels"].append(channel_info)
                    guild_data["categories"].append(category_info)
            for emoji in ctx.guild.emojis:
                emoji_info={
                "name emoji": emoji.name,
                "url": emoji.url,
                "animated": emoji.animated,
                "id emoji": emoji.id}
                guild_data["emojis"].append(emoji_info)
            backups[ctx.guild.id]=guild_data
            await ctx.send(
            f"Резервная копия сервера '{guild_data['guild name']}' сохранена")
            await ctx.send(file=disnake.File)


        @commands.command()
        async def backupinfo(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if ctx.guild.id in backups:
               guild_data=backups[ctx.guild.id]
               embed=disnake.Embed(
               title="Информация о резервной копии сервера",
               colour=000000
               )
               embed.add_field(
               name="Название сервера резервной копии",
               value=guild_data["guild name"],
               inline=True
               )
               embed.add_field(
               name="Количество каналов резервной копии",
               value=len(guild_data["channels"]),
               inline=True
               )
               embed.add_field(
               name="Количество ролей резервной копии:",
               value=len(guild_data["roles"]),
               inline=True
               )
               embed.add_field(
               name="Количество категорий резервной копии:",
               value=len(guild_data["categories"]),
               inline=True
               )
               embed.add_field(
               name="Количество эмодзи резервной копии:",
               value=len(guild_data["emojis"]),
               inline=True
               )
               embed.add_field(
               name="Количество стикеров резервной копии:",
               value=len(guild_data["stickers"]),
               inline=True
               )
               embed.set_footer(text="ForzaBot|Информация")
               await ctx.send(embed=embed)
            else:
                await ctx.send(
                "Резервная копия сервера не найдена")


        @commands.command()
        async def restore(self, ctx, backup_data:dict=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                 return
            if backup_data is None:
               return await ctx.send(
               "Укажите данные резервной копии сервера")
            if not backup_data:
                return await ctx.send(
                "Данные резервной копии сервера не найдены")
            for role in backup_data["roles"]:
                permissions=disnake.Permissions(role["permissions"])
                await ctx.guild.create_role(name=role["name"],
                color=disnake.Color(role["color"]), permissions=permissions)
            for category in backup_data["categories"]:
                new_category=await ctx.guild.create_category_channel(category
                                                             ["category name"])
                for channel in category["channels"]:
                    if channel["type"] == "text":
                       await ctx.guild.create_text_channel(channel["name channel"],
                                                           category=new_category)
                    elif channel["type"] == "voice":
                         await ctx.guild.create_voice_channel(channel["name channel"],
                         category=new_category)
            for channel in backup_data["channels"]:
                if channel["type"] == "text":
                   await ctx.guild.create_text_channel(channel["name channel"])
                elif channel["type"] == "voice":
                     await ctx.guild.create_voice_channel(channel["name channel"])
            await ctx.send(
            f"Сервер '{backup_data['guild name']}' был восстановлен из резервной копии")


        @commands.command()
        async def stats(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            embed=disnake.Embed(
            title=f"Статистика бота {self.bot.user.name}",
            colour=000000
            )
            embed.add_field(
            name="Серверов:",
            value=len(self.bot.guilds),
            inline=True
            )
            embed.add_field(
            name="Пользователей в сети:",
            value=len
        (list(filter(lambda m: m.status != disnake.Status.online, ctx.guild.members))),
            inline=True
            )
            embed.add_field(
            name="Каналов:",
            value=f"Текстовых: {len(ctx.guild.text_channels)}\n"
                  f"{len(ctx.guild.voice_channels)}",
            inline=True
            )
            embed.add_field(
            name="Количество сообщений:",
            value=len(ctx.guild.messages),
            inline=True
            )
            embed.add_field(
            name="Был запущен:",
            value=datetime.datetime.utcnow().strftime("%d.%m.%Y %H:%M:%S"),
            inline=True
            )
            embed.add_field(
            name="Пинг",
            value=f"{round(self.bot.latency * 1000)}мс",
            inline=True
            )
            embed.add_field(
            name="Операционная система:",
            value=system[str(platform.system())],
            inline=True
            )
            embed.add_field(
            name="Оперативная память:",
            value=naturalsize(psutil.Process(getpid()).memory_info().rss),
            inline=True
            )
            embed.add_field(
            name="Общий объем оперативной памяти:",
            value=naturalsize(psutil.virtual_memory().total),
            inline=True
            )
            embed.set_footer(text="ForzaBot|Информация")
            await ctx.send(embed=embed)


        @commands.command()
        async def quote(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return     
            try:
                response=requests.get("https://api.forismatic.com/api/1.0/?method=getQuote&format=json&lang=ru")
                data=json.loads(response.text)
                quote=data["quoteText"]
                author=data["quoteAuthor"]
                if not quote:
                    await ctx.send(
                    "Цитата не найдена")
                    return
                if not author:
                    await ctx.send(
                    "Автор цитаты не найден")
                    return
                embed=disnake.Embed(
                title="Цитата",
                colour=000000
                )
                embed.add_field(
                name="Автор:",
                value=author if author else "Неизвестный автор",
                inline=True
                )
                embed.add_field(
                name="Цитата:",
                value=quote,
                inline=True
                )
                await ctx.send(embed=embed)
            except Exception as error:
                await ctx.send(
                f"Произошла ошибка: {str(error)}")


        @commands.command()
        async def _8ball(self, ctx, *, question:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if question is None:
               return await ctx.send(
               "Пожалуйста, задайте ваш вопрос")
            responses=["Несомненно",
                       "Совершенно верно",
                       "Без сомнения",
                       "Определённо да:thumbsup:",
                       "Вы можете рассчитывать на это",
                       "Как я понимаю, да",
                       "Наверняка",
                       "Хорошие перспективы:ok_hand:",
                       "Да",
                       "Знаки указывают на то, что да",
                       "Ответ туманный, попробуйте ещё раз:eyes:",
                       "Спросите ещё раз позже:eyes:",
                       "Лучше не говорить тебе сейчас",
                       "Не могу сейчас предсказать",
                       "Сконцентрируйся и спроси ещё раз:eyes:",
                       "Не рассчитывай на это:x:",
                       "Мой ответ - нет:x:",
                       "Мои источники говорят, что нет",
                       "Прогноз не очень хороший",
                       "Весьма сомнительно",
                       "Предрешено",
                       "Пока не ясно, попробуй снова:eyes:",
                       "Лучше промолчу:eyes:",
                       "Бесспорно:thumbsup:",
                       "Можешь быть уверен в этом:thumbsup:",
                       "Мне кажется — да:ok_hand:",
                       "Даже не думай:x:",
                       "Перспективы не очень хорошие:x:",
                       "Сейчас не могу предсказать:eyes:",
                       "Знаки говорят — да",
                       "Скорее всего:ok_hand:",
                       "Вероятнее всего:ok_hand:",
                       "Абсолютно да",
                       "Абсолютно нет",
                       "На мой взгляд, да",
                       "В моих источниках говорят, что нет",
                       "Скорее да, чем нет"]
            await ctx.send(
            f"Вопрос: {question}\nОтвет: {random2.choice(responses)}")


        @commands.command()
        async def rps(self, ctx, user_choice:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            options=["Камень", "Ножницы", "Бумага"]
            if user_choice not in options:
                await ctx.send(
                "Выберите камень, ножницы, бумагу")
                return
            if user_choice is None:
               return await ctx.send(
               "Выберите вариант")
            bot_choice=random2.choice(options)
            if user_choice == bot_choice:
               await self.bot.send(f"Ничья! Мы оба выбрали {bot_choice}")
            elif user_choice == "Камень" and bot_choice == "Ножницы":
                 await self.bot.send(
                 f"Ты выбрал {user_choice} Я выбрал {bot_choice}\nТы победил")
            elif user_choice == "Ножницы" and bot_choice == "Бумага":
                 await self.bot.send(
                 f"Ты выбрал {user_choice} Я выбрал {bot_choice}\nОго! Ты победил")
            elif user_choice == "Бумага" and bot_choice == "Камень":
                 await self.bot.send(
            f"Ты выбрал {user_choice} Я выбрал {bot_choice}\nА ты неплох, победа за тобой")
            elif user_choice == "Камень" and bot_choice == "Бумага":
                 await self.bot.send(
                 f"Ты выбрал {user_choice} Я выбрал {bot_choice}\nМоя первая победа")
            elif user_choice == "Ножницы" and bot_choice == "Камень":
                 await self.bot.send(
                 f"Ты выбрал {user_choice} Я выбрал {bot_choice}\nХа! И я победил тебя")
            elif user_choice == "Бумага" and bot_choice == "Ножницы":
                 await self.bot.send(
                 f"Ты выбрал {user_choice} Я выбрал {bot_choice}\nХа-ха-ха! Я чемпион!")


        @commands.command()
        async def coinflip(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            coin=random2.choice(["Орёл", "Решка"])
            embed=disnake.Embed(
            title="Бросаем монетку...",
            colour=000000
            )
            embed.add_field(
            name="Вам выпадает:",
            value=coin,
            inline=True
            )
            await ctx.send(embed=embed)


        @commands.command()
        async def start_guess(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            games[ctx.channel.id]=random2.randint(1,100)
            await ctx.send(
            "Игра началась! Угадайте число от 1 до 100")


        @commands.command()
        async def guess(self, ctx, number:int=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if ctx.channel.id not in games:
               return await ctx.send(
               "Игра начилась! Угадайте число от 1 до 100")
            number=games[ctx.channel.id]
            if number is None:
               return await ctx.send(
               "Укажите число, которое хотите угадать")
            if number < 1 or number > 100:
               return await ctx.send(
               "Число должно быть в диапазоне от 1 до 100")
            if number > number:
               return await ctx.send(
               "Ваше число больше загаданного числа")
            elif number < number:
                 return await ctx.send(
                 "Ваше число меньше загаданного числа")
            elif number == number:
                 return await ctx.send(
                 "Вы угадали число")
            else:
                del games[ctx.channel.id]
                return await ctx.send(
                "Вы угадали число! Поздравляем")


        @commands.command()
        async def emojiinfo(self, ctx, emoji:disnake.Emoji=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if emoji is None:
               return await ctx.send(
               "Укажите эмодзи")
            if not emoji:
                return await ctx.send(
                "Эмодзи не найден")
            embed=disnake.Embed(
            title="Информация о эмодзи",
            colour=000000
            )
            embed.add_field(
            name="Название:",
            value=emoji.name,
            inline=True
            )
            embed.add_field(
            name="ID:",
            value=emoji.id,
            inline=True
            )
            embed.add_field(
            name="Дата добавления",
            value=emoji.created_at.strftime("%d.%m.%Y %H:%M:%S"),
            inline=True
            )
            if emoji.user:
               embed.add_field(
               name="Эмодзи добавлено кем?:",
               value=emoji.user.mention,
               inline=True
               )
            embed.add_field(
            name="Был добавлен на сервер:",
            value=emoji.guild.name,
            inline=True
            )
            embed.add_field(
            name="Ссылка на эмодзи:",
            value=emoji.url,
            inline=True
            )
            embed.add_field(
            name="Как формат у эмодзи?:",
            value=emoji.animated,
            inline=True
            )
            embed.add_field(
            name="Какой формат у эмодзи?:",
            value=emoji.is_usable(),
            inline=True
            )
            embed.add_field(
            name="Количество слотов на сервере:",
            value=emoji.guild.premium_subscription_count,
            inline=True
            )
            embed.add_field(
            name="Количество эмодзи на сервере:",
            value=len(emoji.guild.emojis),
            inline=True
            )
            embed.add_field(
            name="Есть ли эмодзи в стикерах?:",
            value=emoji.available,
            inline=True
            )
            embed.set_footer(text="ForzaBot|Информация")
            await ctx.send(embed=embed)

        
        @commands.command()
        async def channelinfo(self, ctx, channel:disnake.TextChannel=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if channel is None:
               return await ctx.send(
               "Укажите текстовый канал")
            if not channel:
                return await ctx.send(
                "Текстовый канал не найден")
            embed=disnake.Embed(
            title="Информация о текстовом канале",
            colour=000000
            )
            embed.add_field(
            name="Название:",
            value=channel.name,
            inline=True
            )
            embed.add_field(
            name="ID:",
            value=channel.id,
            inline=True
            )
            embed.add_field(
            name="Дата создания:",
            value=channel.created_at.strftime("%d.%m.%Y %H:%M:%S"),
            inline=True
            )
            embed.add_field(
            name="Категория:",
            value=channel.category,
            inline=True
            )
            embed.add_field(
            name="Тема:",
            value=channel.topic,
            inline=True
            )
            embed.add_field(
            name="На сервере:",
            value=channel.guild.name,
            inline=True
            )
            embed.add_field(
            name="Количество сообщений:",
            value=len(await channel.history().flatten()),
            inline=True
            )
            embed.set_footer(text="ForzaBot|Информация")
            await ctx.send(embed=embed)

        
        @commands.command()
        async def set_gender(self, ctx, gender:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if gender is None:
               return await ctx.send(
               "Укажите свой пол")
            if not gender:
               return await ctx.send(
               "Пол не найден")
            if gender.lower() not in ['Мужской', 'Женский']:
                await ctx.send(
                "Пожалуйста, укажите корректный пол: 'мужской' или 'женский'")
                return
            user_genders[ctx.author.id]=gender.lower()
            await ctx.send(
            f"Пол установлен: {gender.lower()}")


        @commands.command()
        async def suggest(self, ctx, *, suggestion:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            await ctx.channel.purge(limit=1)
            channel=disnake.utils.get(ctx.guild.text_channels, id='Здесь ID канала для предложений')
            if not channel:
                return await ctx.send(
                "Канал для предложений не найден")
            await ctx.channel.purge(limit=1)
            embed=disnake.Embed(
            title="Новое предложение",
            colour=000000
            )
            embed.add_field(
            name="Предложение:",
            value=suggestion,
            inline=True
            )
            embed.set_author(
            name=ctx.author.display_name,
                 icon_url=ctx.author.avatar.url)
            message=await channel.send(embed=embed)
            await channel.send(f"ID предложения: {message.id}")
            await message.add_reaction('✅')
            await message.add_reaction('❌')


        @commands.command()
        async def deny(self, ctx, id:int=None,*,reason:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                 return
            if id is None:
               return await ctx.send(
               "Укажите ID")
            channel=disnake.utils.get(ctx.guild.text_channels, id='Здесь ID канала для предложений')
            if reason is None:
               return await ctx.send(
               "Укажите причину")
            if channel is None:
               return await ctx.send(
               "Укажите канал")
            message=await channel.fetch_message(id)
            embed=disnake.Embed(
            title="Предложение отказано",
            description=f"Предложение с ID {message.id} было отказано {ctx.author.mention} | Причина: {reason}",
            colour=000000
            )
            await ctx.channel.send(embed=embed)


        @commands.command()
        async def approve(self, ctx, id:int=None,*,reason:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if id is None:
               return await ctx.send(
               "Укажите ID")
            channel=disnake.utils.get(ctx.guild.text_channels, id='Здесь ID канала для предложений')
            if reason is None:
               return await ctx.send(
               "Укажите причину")
            if channel is None:
               return await ctx.send(
               "Укажите канал")
            message=await channel.fetch_message(id)
            embed=disnake.Embed(
            title="Предложение одобрено",
            description=f"Предложение с ID {message.id} было одобрено {ctx.author.mention} | Причина: {reason}",
            colour=000000
            )
            await ctx.channel.send(embed=embed)


        @commands.command()
        async def avatar(self, ctx, *, member:disnake.Member=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            member=member if member else ctx.author
            member.avatar.url if member.avatar else member.default_avatar.url
            embed=disnake.Embed(
            title=member.name + "#" + member.display_name,
            colour=000000
            )
            if member.avatar:
               embed.set_image(url=member.avatar.url)
               embed.set_footer(text="ForzaBot|Утилиты")
               await ctx.send(embed=embed)


        @commands.command()
        async def servericon(self, ctx):
             if isinstance(ctx.channel, disnake.DMChannel):
                 return
             embed=disnake.Embed(
             title=ctx.guild.name + "Иконка сервера" + ctx.guild.icon.url,
             colour=000000
             )
             if ctx.guild.icon:
                embed.set_image(url=ctx.guild.icon.url)
                embed.set_footer(text="ForzaBot|Утилиты")
                await ctx.send(embed=embed)


        @commands.command()
        async def ownerinfo(self, ctx):
            if isinstance(ctx.channel, disnake.DMChannel):
                 return
            owner=await self.bot.application_info()
            embed=disnake.Embed(
            title="Информация о владельце:",
            colour=000000
            )
            embed.add_field(
            name="Имя владельца:",
            value=owner.owner.name,
            inline=True
            )
            embed.add_field(
            name="ID владельца:",
            value=owner.owner.id,
            inline=True
            )
            if owner.owner.created_at is not None:
               embed.add_field(
               name="Дата создания:",
               value=owner.owner.created_at.strftime("%d.%m.%Y %H:%M:%S"),
               inline=True
               )
            if owner.owner.joined_at is not None:
               embed.add_field(
               name="Дата присоединения:",
               value=owner.owner.joined_at.strftime("%d.%m.%Y %H:%M:%S"),
               inline=True
               )
            if owner.owner.avatar:
               embed.add_field(
               name="Ссылка на аватар:",
               value=owner.owner.avatar.url,
               inline=True
               )
               embed.add_field(
               name="Статус:",
               value=status_owner[str(owner.owner.status)],
               inline=True
               )
            if owner.owner.activity is not None:
               embed.add_field(
               name="Активность:",
               value=owner.owner.activity.name,
               inline=True
               )
               embed.add_field(
               name="Никнейм:",
               value=owner.owner.display_name,
               inline=True
               )
            if owner.owner.avatar is not None:
                  embed.add_field(
                  name="Ссылка на аватар:",
                  value=owner.owner.avatar.url,
                  inline=True
                  )
                  embed.add_field(
                  name="Упоминание:",
                  value=owner.owner.mention,
                  inline=True
                  )
                  embed.add_field(
                  name="Дискриминатор:",
                  value=owner.owner.discriminator,
                  inline=True
                  )
                  embed.add_field(
                  name="Бот?:",
                  value=owner_bot[str(owner.owner.bot)],
                  inline=True
                  )
                  embed.add_field(
                  name="Самая высокая роль:",
                  value=owner.owner.top_role.mention,
                  inline=True
                  )
                  if owner.owner.avatar:
                     embed.set_thumbnail(url=owner.owner.avatar.url)
                     embed.set_footer(text="ForzaBot|Информация")
                     await ctx.send(embed=embed)


        @commands.command()
        @commands.has_permissions(administrator=True)
        async def report(self, ctx, member:disnake.Member=None, *, reason:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                 return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if member is None:
               return await ctx.send(
               "Укажите пользователя")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            if reason is None:
               return await ctx.send(
               "Укажите причину")
            embed=disnake.Embed(
            title="Жалоба",
            colour=000000
            )
            embed.add_field(
            name="Нарушитель:",
            value=member.mention,
            inline=True
            )
            embed.add_field(
            name="Кто пожаловался?:",
            value=ctx.author.mention,
            inline=True
            )
            embed.add_field(
            name="Причина:",
            value=reason,
            inline=True
            )
            embed.set_footer(text="ForzaBot|Модерация")
            await ctx.send(embed=embed)


        @commands.command()
        async def feedback(self, ctx, *, feedback:str):
            if isinstance(ctx.channel, disnake.DMChannel):
                return   
            with open(
                "feedback/{}.feedback".format(str(ctx.message.id)),
                "w",
                encoding="utf-8",
            ) as f:
                f.write(ctx.stamp + "\n\n" + feedback)
            await ctx.send(
            "Отзыв отправлен")


        @commands.command()
        async def banner(self, ctx, member:disnake.Member=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            member=member or ctx.author
            member=await self.bot.fetch_user(member.id)
            if member.banner is None:
               return await ctx.send(
               "У этого пользователя не установлен баннер")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            embed=disnake.Embed(
            title=f"Баннер - {member.mention}",
            description=f"Ссылка на баннер - {member.banner}",
            colour=000000
            )
            embed.set_image(url=member.banner)
            embed.set_footer(text="ForzaBot|Утилиты")
            await ctx.send(embed=embed)


        @commands.command()
        async def change_nickname(self, ctx, member:disnake.Member=None, *, nick:str=None):
             if isinstance(ctx.channel, disnake.DMChannel):
                 return
             if member is None:
                member=ctx.author
             if nick is None:
                return await ctx.send(
                "Укажите новый никнейм")
             if not member:
                return await ctx.send(
                "Пользователь не найден")
             try:
                await member.edit(nick=nick)
                await ctx.send(
                f"Никнейм пользователя {member.mention} изменён на **{nick}**")
             except disnake.HTTPException as error:
                 await ctx.send(
                 f"Произошла ошибка при изменении никнейма: {error}")


        @commands.command()
        async def reset_nickname(ctx, member:disnake.Member=None):
             if isinstance(ctx.channel, disnake.DMChannel):
                 return 
             if member is None:
               member=ctx.author
             if not member:
                return await ctx.send(
                "Пользователь не найден")
             try:
                await member.edit(nick=None)
                await ctx.send(
                f"Никнейм пользователя {member.mention} сброшен")
             except disnake.HTTPException as error:
                 await ctx.send(
                f"Произошла ошибка при сбросе никнейма: {error}")
             except Exception as error:
                 await ctx.send(
                 f"Произошла непредвиденная ошибка: {error}")


        @commands.command()
        async def translit(self, ctx, *, text:str=None):
             if isinstance(ctx.channel, disnake.DMChannel):
                 return
             if text is None:
                return await ctx.send(
                "Укажите сообщение")
             try:
                result=transliterate.translit(text, reversed=True)
                await ctx.send(result)
             except Exception as error:
                await ctx.send(
                f"Произошла ошибка: {str(error)}")


        @commands.command()
        @commands.has_permissions(administrator=True)
        async def lockdown(self, ctx, channel:disnake.TextChannel=None):
             if isinstance(ctx.channel, disnake.DMChannel):
                 return
             if not ctx.author.guild_permissions.administrator:
                 return await ctx.send(
                 "У вас недостаточно прав чтобы использовать эту команду")
             await channel.set_permissions(ctx.guild.default_role,send_messages=False)
             await ctx.send(
             f"Канал {channel.mention} закрыт")


        @commands.command()
        @commands.has_permissions(administrator=True)
        async def unlockdown(self, ctx, channel:disnake.TextChannel=None):
             if isinstance(ctx.channel, disnake.DMChannel):
                 return
             await channel.set_permissions(ctx.guild.default_role, send_messages=True)
             await ctx.send(
             f"Канал {channel.mention} открыт")


        @commands.command()
        @commands.has_permissions(administrator=True)
        async def voicelockdown(self, ctx, voice:disnake.VoiceChannel=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            await voice.set_permissions(ctx.guild.default_role,connect=False)
            await ctx.send(
            f"Голосовой канал {voice.mention} закрыт")


        @commands.command()
        @commands.has_permissions(administrator=True)
        async def voiceunlockdown(self, ctx, voice:disnake.VoiceChannel=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                 return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            await voice.set_permissions(ctx.guild.default_role,connect=True)
            await ctx.send(
            f"Голосовой канал {voice.mention} открыт")

        
        @commands.command()
        @commands.is_owner()
        async def eval(self, ctx, *, expression:str=None):
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            try:
               embed=disnake.Embed(
               description=expression,
               colour=000000
               )
               embed.add_field(
               name="Результат:",
               value=disnake.utils.escape_markdown(expression),
               inline=True
               )
               embed.set_footer(text="ForzaBot|Утилиты")
               await ctx.send(embed=embed)
            except SyntaxError as error:
                await ctx.send(
                f"Произошла ошибка: {str(error)}")
            except Exception as error:
                await ctx.send(
                f"Произошла ошибка: {str(error)}")


        @commands.command()
        async def calculator(self, ctx, *, expression:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if expression is None:
               return await ctx.send(
               "Укажите математическое выражение")
            if not expression:
                return await ctx.send(
                "Математическое выражение не найдено")
            try:
               result=self.bot.eval(ctx, expression)
               await ctx.send(
               f"Результат: {result}")
            except Exception as error:
                await ctx.send(
                f"Произошла ошибка: {str(error)}")


        @commands.command()
        async def randomemoji(self, ctx):
             if isinstance(ctx.channel, disnake.DMChannel):
                 return
             emoji=random2.choice(self.bot.emojis)
             embed=disnake.Embed(
             description=f"[Скачать эмодзи]({emoji.url})",
             colour=000000
             )
             embed.set_author(
             name=f"Эмодзи с {emoji.guild.name}",
             icon_url=emoji.guild.icon.url if emoji.guild.icon else None
             )
             embed.add_field(
             name="ID:",
             value=emoji.id,
             inline=True
             )
             embed.set_image(url=emoji.url)
             embed.set_footer(text="ForzaBot|Информация")
             await ctx.send(embed=embed)

                
        @commands.command()
        async def marry(self, ctx, member:disnake.Member=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if member is None:
               return await ctx.send(
               "Укажите пользователя")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            embed=disnake.Embed(description=f"{ctx.author.mention} предложил {member.mention} пожениться",
            colour=000000
            )
            embed.set_footer(text="ForzaBot|Загс")
            await ctx.send(embed=embed)
            def check(m):
                return m.author == member and m.content.lower() in ['да', 'да!', 'согласен', 'согласна']
            try:
               payload=await self.bot.wait_for('message', check=check, timeout=60.0)
               if str(payload.message) == 'Да':
                   await ctx.send(
                   f"{ctx.author.mention} и {member.mention} поженились")
               elif str(payload.message) == 'Нет':
                   await ctx.send(
                   f"{member.mention} не соглашается пожениться")
            except asyncio.TimeoutError:
                await ctx.send(
                f"{ctx.author.mention} время вышло")


        @commands.command()
        async def annul(self, ctx, member:disnake.Member=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if member is None:
               return await ctx.send(
               "Укажите пользователя, брак с которым хотите аннулировать")
            if not member:
                return await ctx.send("Пользователь не найден")
            if member == ctx.author:
                return await ctx.send("Вы не можете аннулировать брак с самим собой")
            if member.bot:
                return await ctx.send("Вы не можете аннулировать брак с ботом")
            embed=disnake.Embed(description=f"{ctx.author.mention} хочет аннулировать брак с {member.mention}",
            colour=000000
            )
            await ctx.send(embed=embed)
            def check(m):
                return m.author == member and m.channel == ctx.channel and m.content.lower() in ['да', 'да!', 'согласен', 'согласна', 'нет', 'нет!', 'не согласен', 'не согласна']
            try:
                payload=await self.bot.wait_for('message', check=check, timeout=60.0)
                if payload.content.lower() in ['да', 'да!', 'согласен', 'согласна']:
                    await ctx.send(
                    f"Брак между {ctx.author.mention} и {member.mention} аннулирован")
                elif payload.content.lower() in ['нет', 'нет!', 'не согласен', 'не согласна']:
                    await ctx.send(f"{member.mention} не соглашается на аннулирование брака с {ctx.author.mention}"
                    )
                    embed.set_footer(text="ForzaBot|Загс")
                    await ctx.send(embed=embed)
            except asyncio.TimeoutError:
                await ctx.send(
                f"{ctx.author.mention} время вышло")


        @commands.command()
        async def propose(self, ctx, member:disnake.Member=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if member is None:
                return await ctx.send(
                "Укажите пользователя")
            if not member:
                return await ctx.send("Пользователь не найден")
            if member == ctx.author:
                return await ctx.send("Вы не можете сделать предложение самому себе")
            if member.bot:
                return await ctx.send("Вы не можете сделать предложение боту.")
            embed=disnake.f"{ctx.author.mention} делает предложение {member.mention}! Принимаете ли вы предложение?",
            colour=000000
            )
            embed.set_footer(text="ForzaBot|Загс")
            await ctx.send(embed=embed)
            def check(m):
                return m.author == member and m.channel == ctx.channel and m.content.lower() in ['да', 'да!', 'согласен', 'согласна', 'нет', 'нет!', 'не согласен', 'не согласна']
            try:
                payload=await self.bot.wait_for('message', check=check, timeout=60.0)
                if payload.content.lower() in ['да', 'да!', 'согласен', 'согласна']:
                  await ctx.send(embed=disnake.Embed(description=f"{member.mention} принимает предложение от {ctx.author.mention}",colour=000000))
                elif payload.content.lower() in ['нет', 'нет!', 'не согласен', 'не согласна']:
                    await ctx.send(embed=disnake.Embed(description=f"{member.mention} отклоняет предложение от {ctx.author.mention}",colour=000000))
            except asyncio.TimeoutError:
                await ctx.send(f"{ctx.author.mention} время вышло")

        
        @commands.command()
        async def translate(self, ctx, lang:str=None, *, text:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if lang is None:
               return await ctx.send(
               "Укажите язык")
            if text is None:
               return await ctx.send(
               "Укажите текст")
            translator=Translator()
            try:
               translation=await translator.translate(text, dest=lang)
               if translation is not None:
                    embed=disnake.Embed(
                    title="Перевод на различные языки",
                    colour=000000
                    )
                    embed.add_field(
                    name="Текст:",
                    value=text,
                    inline=True
                    )
                    embed.add_field(
                    name="Язык:",
                    value=lang,
                    inline=True
                    )
                    embed.add_field(
                    name="Перевод:",
                    value=translation.text,
                    inline=True
                    )
                    embed.set_footer(text="ForzaBot|Утилиты")
                    await ctx.send(embed=embed)
               else:
                   await ctx.send(
                   "Ошибка при переводе")
            except Exception as error:
                await ctx.send(
                f"Произошла ошибка: {str(error)}")

        
        @commands.command()
        @commands.has_permissions(administrator=True)
        async def autorole(self, ctx, role:disnake.Role=None):
             if isinstance(ctx.channel, disnake.DMChannel):
                 return    
             if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
             if role.position == 0:
                return await ctx.send(
                "Давай отложим `@everyone` для объявлений и общих уведомлений, а автороли сделаем более неповторимыми")
             if role.is_premium_subscriber():
                return await ctx.send(
                "Хм, роль бустера слишком `крутая` для авторолей, она настролько крутая, что я не могу её выдать автоматически")
             if role.is_integration():
                return await ctx.send(
                "Ого, роль интеграции в автороли? Ну, следующий шаг - автоматические сообщения от тостера! Лучше оставим интеграции на их месте и не путаем роли с коробкой печенек")
             if role.is_bot_managed():
                return await ctx.send(
                "Роль приложения? Ну, она такая необычная, что даже автороли не могут её понять")
             if not role:
                 return await ctx.send(
                 "Роль не найдена")
             embed=disnake.Embed(
             description=f"Когда кто-то присоединяется к серверу, роль {role.mention} будет автоматически выдана пользователю",
             colour=000000
             )
             embed.set_footer(text="ForzaBot|Модерация")
             await ctx.send(embed=embed)


        @commands.command()
        async def inviteinfo(self, ctx, url:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                 return    
            if url is None:
               return await ctx.send(
               "Укажите ссылку-приглашение")
            try:
               invite=await self.bot.fetch_invite(url)
               offline=invite.approximate_member_count - invite.approximate_presence_count
               if invite.inviter is not None:
                  inviter=f"Автор: {invite.inviter.name} | {invite.inviter.id} | {invite.inviter.display_name}"
            except Exception as error:
                 await ctx.send(
                 f"Произошла ошибка при создании приглашения: {error}")
            else:
                await ctx.send(
                "Автор неизвестен")
                embed=disnake.Embed(
                title="Информация о приглашении",
                description=(f"Код: {invite.code}\n"
                f"Сервер: {invite.guild.name if invite.guild else 'Персональная ссылка'}"
                f"ID сервера: {invite.guild.id if invite.guild else 'N/A'}\n"
                f"Канал: {invite.channel.name}\n"
                f"ID канала: {invite.channel.id}\n"
                f"{inviter}"),
                colour=0x2b2d31
                )
                embed.add_field(
                name="По статусам",
                value=f"Участников: {invite.approximate_member_count}\n"
                      f"Онлайн: {invite.approximate_presence_count}\n"
                      f"Не в сети: {offline}")
                embed.set_footer(text="ForzaBot|Информация")
                await ctx.send(embed=embed)


        @commands.command()
        @commands.is_owner()
        async def toggle(self, ctx, *, command:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                  "У вас недостаточно прав чтобы использовать эту команду")
            command=self.bot.get_command(command)
            if command is None:
                await ctx.send(
                "Укажите команду")
            elif ctx.command == command:
                await ctx.send(
                "Вы не можете отключить эту команду")
            else:
                command.enabled=not command.enabled
                ternary = "включено" if command.enabled else "выключено"
                await ctx.send(f"У меня {ternary} {command.qualified_name}")


        @commands.command()
        async def set_timer(self, ctx, timer:int=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if timer == 0:
               await ctx.send(
               "Невозможно поставить таймер меньше одной минуты")
            if timer is None:
               return await ctx.send(
               "Укажите время таймера")
            await ctx.send(
            "Таймер успешно поставлен")
            await asyncio.sleep(timer)
            await ctx.send(
            "Время вышло")


        @commands.command()
        async def wiki(self, ctx,*,message:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if message is None:
               return await ctx.send(
               "Укажите запрос в википедии")
            else:
                page=None
                try:
                    wikipedia.set_lang("ru")
                    page=wikipedia.page(str(message).replace(" ","_"))
                    summ=wikipedia.summary(message)
                    embed=disnake.Embed(title=page.title,description=summ,color=disnake.Colour.blue())
                except wikipedia.exceptions.DisambiguationError:
                    return await ctx.send(
                    "Не найдена страница по вашему запросу")
                except wikipedia.exceptions.PageError:
                    return await ctx.send(
                    "Не найдена страница по вашему запросу")
                try:
                  await ctx.send(embed=embed)
                except disnake.HTTPException:
                     await ctx.send(
                     "Извините, бот не может отобразить текст состоящий из 2000 и более символов")
                if 'page' in locals() and page is not None:
                  embed.add_field(name="Ссылка:",
                                  value=page.url)
                  embed.add_field(name="Страница была создана:",
                                  value=page.pageid)
                  embed.add_field(name="Автор:",
                                  value=page.original_title)
                  embed.set_footer(text="ForzaBot|Информация")
                  await ctx.send(embed=embed)


        @commands.command()
        async def slowmode(self, ctx, time:int=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                 return
            if not ctx.author.guild_permissions.administrator:
                return await ctx.send(
                "У вас недостаточно прав чтобы использовать эту команду")
            if time is None:
               return await ctx.send(
               "Укажите время медленного режимя")
            if not time:
                return await ctx.send(
                "Время медленного режима не найдено")
            try:
                if time == 0:
                   return await ctx.send(
                   "Медленный режим выключен")
                elif time > 21600:
                    return await ctx.send(
                    "Вы не можете установить медленный режим более чем на 6 часов")
                await ctx.channel.edit(slowmode_delay=0)
                await ctx.send(
                "Медленный режим выключен")
            except Exception as error:
                await ctx.send(
                f"Произошла ошибка: {str(error)}")


        @commands.command()
        async def dice(self, ctx):
            dice=random2.randint(1,6)
            embed=disnake.Embed(
            title="Бросаем кубик...",
            description=f"На кубике выпала цифра: {dice}",
            colour=000000
            )
            embed.set_footer(text="ForzaBot|Игры")
            await ctx.send(embed=embed)


        @commands.command()
        async def covid(self, ctx, *, country:int=None):
            try:
               if country is None:
                  return await ctx.send(
                  "Укажите страну")
               else:
                   url=f"https://coronavirus-19-api.herokuapp.com/countries/{country}"
                   stats=requests.get(url)
                   json_stats=stats.json()
                   country=json_stats["country"]
                   totalCases=json_stats["cases"]
                   todayCases=json_stats["todayCases"]
                   totalDeaths=json_stats["deaths"]
                   todayDeaths=json_stats["todayDeaths"]
                   recovered=json_stats["recovered"]
                   active=json_stats["active"]
                   critical=json_stats["critical"]
                   casesPerOneMillion=json_stats["casesPerOneMillion"]
                   deathsPerOneMillion=json_stats["deathsPerOneMillion"]
                   totalTests=json_stats["totalTests"]
                   testsPerOneMillion=json_stats["testsPerOneMillion"]
                   hospitalized=json_stats["hospitalized"]
                   embed=disnake.Embed(
                   title=f"Статистика коронавируса в {country}",
                   description="Эта информация может отличаться от других источников",
                   colour=000000
                   )
                   embed.add_field(
                   name="Общее количество случаев:",
                   value=totalCases,
                   inline=True
                   )
                   embed.add_field(
                   name="Сегодняшние случаи:",
                   value=todayCases,
                   inline=True
                   )
                   embed.add_field(
                   name="Общее количество смертей:",
                   value=totalDeaths,
                   inline=True
                   )
                   embed.add_field(
                   name="Сегодняшние смерти:",
                   value=todayDeaths,
                   inline=True
                   )
                   embed.add_field(
                   name="Общее количество вылеченных:",
                   value=recovered,
                   inline=True
                   )
                   embed.add_field(
                   name="Общее количество активных случаев:",
                   value=active,
                   inline=True
                   )
                   embed.add_field(
                   name="Общее количество критических случаев:",
                   value=critical,
                   inline=True
                   )
                   embed.add_field(
                   name="Случаев на один миллион:",
                   value=casesPerOneMillion,
                   inline=True
                   )
                   embed.add_field(
                   name="Смертей на один миллион:",
                   value=deathsPerOneMillion,
                   inline=True
                   )
                   embed.add_field(
                   name="Общее количество тестов:",
                   value=totalTests,
                   inline=True
                   )
                   embed.add_field(
                   name="Тестов на один миллион:",
                   value=testsPerOneMillion,
                   inline=True
                   )
                   embed.add_field(
                   name="Госпитализировано:",
                   value=hospitalized,
                   inline=True
                   )
            except Exception as error:
                embed=disnake.Embed(
                title="Ошибка",
                description=f"Произошла ошибка: {str(error)}",
                colour=0xff0000
                )
                embed.set_footer(text="ForzaBot|Информация")
                await ctx.send(embed=embed)


        @commands.command()
        async def divorce(self, ctx, member:disnake.Member=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return    
            if member is None:
               return await ctx.send(
               "Укажите пользователя")
            if not member:
                return await ctx.send(
                "Пользователь не найден")
            embed=disnake.Embed(
            title="Развод",
            description=f"{ctx.author.mention} решил с {member.mention} развестись",
            colour=000000
            )
            await ctx.send(embed=embed)
            def check(m):
                return m.author == member and m.content.lower() in ['да', 'да!', 'согласен', 'согласна']
            try:
               payload=await self.bot.wait_for('message', check=check, timeout=60.0)
               if str(payload.message) == 'Да':
                   await ctx.send(
                   f"{ctx.author.mention} и {member.mention} развелись")
               elif str(payload.message) == 'Нет':
                   await ctx.send(
                   f"{member.mention} не соглашается разводиться")
            except asyncio.TimeoutError:
                await ctx.send(
                f"{ctx.author.mention} время вышло")
            except Exception as error:
                embed=disnake.Embed(
                title="Ошибка",
                description=f"Произошла ошибка: {str(error)}",
                colour=0xff0000
                )
                embed.set_footer(text="ForzaBot|Загс")
                await ctx.send(embed=embed)

        
        @commands.command()
        async def weather(self, ctx, *, city:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return    
            if city is None:
               return await ctx.send(
               "Укажите город")
            else:
                try:
                     url=f"https://weather.ls.hereapi.com/weather/1.0/report.json?product=forecast_hourly&name={city}&apiKey=zgzVmU4HPct2yx7wVYa-XEKGRw6pyiRHmFuT1jbgpZk"
                     info=requests.get(url)
                     json_info=info.json()
                     city=json_info["city"]
                     sky_desc=json_info['hourlyForecasts']['forecastLocation']['forecast'][0]['description']
                     temp=json_info['hourlyForecasts']['forecastLocation']['forecast'][0]['temperature']
                     humidity=json_info['hourlyForecasts']['forecastLocation']['forecast'][0]['humidity']
                     windspeed=json_info['hourlyForecasts']['forecastLocation']['forecast'][0]['windSpeed']
                     winddirec=json_info['hourlyForecasts']['forecastLocation']['forecast'][0]['windDesc']
                     visibility=json_info['hourlyForecasts']['forecastLocation']['forecast'][0]['visibility']
                     embed=disnake.Embed(
                     title=f"Погода в {city}",
                     description="Эта информация может отличаться от других источников",
                     colour=000000
                     )
                     embed.add_field(
                     name="Описание погоды:",
                     value=sky_desc,
                     inline=True
                     )
                     embed.add_field(
                     name="Температура:",
                     value=temp,
                     inline=True
                     )
                     embed.add_field(
                     name="Влажность:",
                     value=humidity,
                     inline=True
                     )
                     embed.add_field(
                     name="Скорость ветра:",
                     value=windspeed,
                     inline=True
                     )
                     embed.add_field(
                     name="Направление ветра:",
                     value=winddirec,
                     inline=True
                     )
                     embed.add_field(
                     name="Видимость:",
                     value=visibility,
                     inline=True
                     )
                     await ctx.send(embed=embed)
                except Exception as error:
                    embed=disnake.Embed(
                    title="Ошибка",
                    description=f"Произошла ошибка: {error}",
                    colour=0xff0000
                    )
                    embed.set_footer(text="ForzaBot|Информация")
                    await ctx.send(embed=embed)


        @commands.command()
        async def gstart(self, ctx, mins:int=None, *, prize:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if mins is None:
                return await ctx.send(
                "Укажите время")
            if prize is None:
                return await ctx.send("Укажите приз")
            embed=disnake.Embed(
            title="Розыгрыш",
            description=f"{prize}",
            colour=000000
            )
            end=datetime.datetime.now(datetime.UTC) + datetime.timedelta(minutes=mins)
            embed.add_field(
            name="Заканчивается через:",
            value=f"{end} UTC"
            )
            embed.set_footer(text="ForzaBot|Развлечение")
            message=await ctx.send(embed=embed)
            await message.add_reaction("🎉")
            await asyncio.sleep(mins * 60)
            message=await ctx.channel.fetch_message(message.id)
            users=[]
            for reaction in message.reactions:
                if str(reaction.emoji) == "🎉":
                    async for user in reaction.users():
                        if user != self.bot.user:
                            users.append(user)
            if not users:
                return await ctx.send(
                "Никто не участвовал в розыгрыше")
            winner=random2.choice(users)
            await ctx.send(
            f"Поздравляем! {winner.mention} выиграл {prize}!")


        @commands.command()
        async def giveaway(self, ctx):
            await ctx.send(
            "Давайте начнем с розыгрыша призов! Ответьте на эти вопросы в течение 15 секунд!")
            questions=[
                      "На каком канале это должно быть размещено?",
                      "Какой должна быть продолжительность розыгрыша призов? (с | м | ч | д)",
                      "Каков приз розыгрыша призов?"]
            answers=[]
            def check(m):
                return m.author == ctx.author and m.channel == ctx.channel
            for i in questions:
             await ctx.send(
             i)
             try:
                 message=await self.bot.wait_for('messsage', timeout=15.0, check=check)
             except asyncio.TimeoutError:
                 await ctx.send(
                 "Вы не ответили вовремя, пожалуйста, в следующий раз будьте быстрее!")
                 return
             else:
                 answers.append(message.content)
            try:
                c_id=int(answers[0][2:-1])
            except Exception as error:
                  await ctx.send(
                  f"Ошибка: {error}")
                  return
            channel=self.bot.get_channel(c_id)
            time=convert(answers[1])
            if time == -1:
               await ctx.send(
               "Вы ответили неправильной единицей измерения. Используйте (с | м | ч | д) в следующий раз!")
               return
            elif time == -2:
                 await ctx.send(
                 "Время должно быть просто целым числом. Пожалуйста, в следующий раз введите целое число")
                 return
            prize=answers[2]
            await ctx.send(
            f"Розыгрыш состоится в {channel.mention} и будет длиться {answers[1]} секунды!")
            embed=disnake.Embed(
            title="Розыгрыш",
            description=f"{prize}",
            colour=000000
            )
            embed.add_field(
            name="Автор розыгрыша:",
            value=ctx.author.mention
            )
            embed.set_footer(text="ForzaBot|Развлечение")
            message=await channel.send(embed=embed)
            await message.add_reaction("🎉")
            await asyncio.sleep(time)
            message=await channel.fetch_message(message.id)
            users=await message.reactions[0].users().flatten()
            users.pop(users.index(self.bot.user))
            winner=random2.choice(users)
            await channel.send(
            f"Поздравляем! {winner.mention} выиграл приз: {prize}")

        
        @commands.command()
        async def reroll(self, ctx, channel:disnake.TextChannel=None, id:int=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            try:
                message=await channel.fetch_message(id)
            except Exception as error:
                await ctx.send(
                f"Произошла ошибка: {str(error)}")
                return
            users=await message.reactions[0].users().flatten()
            users.pop(users.index(self.bot.user))
            winner=random2.choice(users)
            await channel.send(
            embed=disnake.Embed(title="Повторный розыгрыш",f"Поздравляем, новым победителем стал: {winner.mention} для повторного розыгрыша призов!",colour=000000))
            embed.set_footer(text="ForzaBot|Развлечение")
            await ctx.send(embed=embed)

                
        @commands.command()
        async def qrcodecreator(ctx, link:str=None):
            if isinstance(ctx.channel, disnake.DMChannel):
                return
            if link is None:
               return await ctx.send(
               "Укажите ссылку")
            else:
                embed=disnake.Embed(
                title="QR код",
                description="Это сгенерированный qr-код",
                colour=000000
                )
                embed.set_image(f"https://api.qrserver.com/v1/create-qr-code/?size=450x450&data={link}")
                embed.set_footer(text="ForzaBot|Утилиты")
                await ctx.send(embed=embed)

def setup(bot):
    bot.add_cog(Commands(bot))
