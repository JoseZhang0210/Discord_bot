import discord
from discord.ext import commands
#命令前綴設定
intents = discord.Intents.all()
bot=commands.Bot(command_prefix=';')
client = discord.Client(intents=intents)

@bot.event
async def on_ready():
    print(">>Bot is online <<")

@bot.command()
async def ping(ctx):
    await ctx.send(f"海螺延遲{round(bot.latency*1000)}(ms)")


bot.run("NzY5ODMyNjkwNzczNjU1NTUy.X5UwkA.a7WjEfPOvupzMeDvJJOLLwVCEMI")

import greetings
def setup(bot):
    bot.add_command(Greetings)