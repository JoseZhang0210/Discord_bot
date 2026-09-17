import discord
from discord.ext import commands
import os
import asyncio
from dotenv import load_dotenv

load_dotenv()
Token = os.getenv("Token")

# 設定 intents 並初始化 Bot
intents = discord.Intents.all()
bot = commands.Bot(command_prefix=';', intents=intents)

# 當機器人完成啟動時
@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"目前登入身份 --> {bot.user}")
    print(f"載入 {len(bot.tree.get_commands())} 個斜線指令")

async def _manage_extension(interaction: discord.Interaction, extension: str, action: str):
    method = getattr(bot, f"{action}_extension")
    await method(f"cogs.{extension}")
    labels = {
        "load": "Loaded",
        "unload": "UnLoaded",
        "reload": "ReLoaded"
    }
    await interaction.response.send_message(f"{labels[action]} {extension} done.")

# 載入指令程式檔案
@bot.tree.command(name="load", description="載入指令檔案")
async def load(interaction: discord.Interaction, extension: str):
    await _manage_extension(interaction, extension, "load")

# 卸載指令檔案
@bot.tree.command(name="unload", description="卸載指令檔案")
async def unload(interaction: discord.Interaction, extension: str):
    await _manage_extension(interaction, extension, "unload")

# 重新載入程式檔案
@bot.tree.command(name="reload", description="重新載入指令檔案")
async def reload(interaction: discord.Interaction, extension: str):
    await _manage_extension(interaction, extension, "reload")

# 一開始bot開機需載入全部程式檔案
async def load_extensions():
    for filename in os.listdir("./cogs"):
        if filename.endswith(".py"):
            await bot.load_extension(f"cogs.{filename[:-3]}")

async def main():
    async with bot:
        await load_extensions()
        await bot.start(Token)

# 確定執行此py檔才會執行
if __name__ == "__main__":
    asyncio.run(main())
