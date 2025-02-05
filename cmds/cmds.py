import discord
from discord.ext import commands
from core.classes import Cog_Extension
import json

with open("piclink.json", "r", encoding="utf8") as jfile:
    piclink=json.load(jfile)

class Main(Cog_Extension):

    @commands.command()
    async def ping(self, ctx):
        await ctx.send(f"海螺延遲{round(self.bot.latency*1000)}(ms)")

    @commands.command(aliases = ["n"])
    async def nhentai (self, ctx, numbers):
        await ctx.message.delete()
        await ctx.send(f"https://nhentai.net/g/{numbers}/  post by {ctx.author}")
    
    @commands.command(aliases = ["圖"])
    async def pic(self, ctx, picname):
        await ctx.send(piclink[f"{picname}"])

def setup(bot):
    bot.add_cog(Main(bot))
