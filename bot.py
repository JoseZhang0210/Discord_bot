import discord
import json
import keep_alive
from discord.ext import commands

intents = discord.Intents.all()
bot=commands.Bot(command_prefix=';')
client = discord.Client(intents=intents)

with open("piclink.json", "r", encoding="utf8") as jfile:
    piclink=json.load(jfile)

@bot.event
async def on_ready():
    print(">>Bot is online <<")

@bot.command()
async def ping(ctx):
    await ctx.send(f"海螺延遲{round(bot.latency*1000)}(ms)")

@bot.command()
async def pic(ctx, picname):
    await ctx.send(piclink[f"{picname}"])

@bot.command(aliases=["n"])
async def nhentai (ctx, numbers):
    await ctx.message.delete()
    await ctx.send(f"https://nhentai.net/g/{numbers}/")
    await ctx.send(f"post by {ctx.author}")

#keep_alive.keep_alive()
bot.run("NzY5ODMyNjkwNzczNjU1NTUy.X5UwkA.WkNIXvd3xRu2lY_eifojCKl3GPw")
