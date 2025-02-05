import discord
import json
from discord.ext import commands

class BasicCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        print("BasicCog is ready")

    @discord.app_commands.command(name="ping", description="顯示 bot 延遲")
    async def ping(self, interaction: discord.Interaction):
        latency = round(self.bot.latency * 1000)
        await interaction.response.send_message(f"目前延遲 {latency} ms")

    @discord.app_commands.command(name="nhentai", description="顯示 nhentai 網站的作品連結")
    async def nhentai(self, interaction: discord.Interaction, numbers: str):
        await interaction.response.send_message(f"https://nhentai.net/g/{numbers}/")

async def setup(bot):
    await bot.add_cog(BasicCog(bot))
