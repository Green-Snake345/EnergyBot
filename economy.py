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
            try:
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
        cost BIGINT
    )""")
 
    for guild in client.guilds:
        for member  guild.members:
            if cursor.execute(f"SELECT id FROM users WHERE id = {member.id}").fetchone() is None:
                cursor.execute(f"INSERT INTO users VALUES ('{member}', {member.id}, 0, 0, 1, {guild.id})")
            else:
                pass
    connection.commit()
