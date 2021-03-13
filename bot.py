import discord
from discord.ext import commands
import os
import json
import keep_alive

with open("setting.json", "r", encoding="utf8") as jfile:
    settings=json.load(jfile)

intents = discord.Intents.all()
bot=commands.Bot(command_prefix=settings["PREFIX"])
client = discord.Client(intents=intents)

@bot.event
async def on_ready():
    print(">>Bot is online <<")

@bot.command()
async def load(ctx, extension):
    bot.load_extension(f"cmds.{extension}")
    await ctx.send(f"Loaded {extension} done.")

@bot.command()
async def unload(ctx, extension):
    bot.unload_extension(f"cmds.{extension}")
    await ctx.send(f"Un - Loaded {extension} done.")

@bot.command()
async def reload(ctx, extension):
    bot.reload_extension(f"cmds.{extension}")
    await ctx.send(f"Re - Loaded {extension} done.")

for filename in os.listdir("./cmds"):
    if filename.endswith(".py"):
        bot.load_extension(f"cmds.{filename[:-3]}")

if __name__ == "__main__":
#    keep_alive.keep_alive()
    bot.run(settings["TOKEN"])
