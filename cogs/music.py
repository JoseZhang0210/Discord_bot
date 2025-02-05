import discord
from discord.ext import commands
import yt_dlp as youtube_dl

YDL_OPTIONS = {'format': 'bestaudio', 'noplaylist': 'True'}
FFMPEG_OPTIONS = {
    'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
    'options': '-vn'
}

class MusicCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        print("MusicCog is ready")

    @discord.app_commands.command(name="join", description="讓機器人加入語音頻道")
    async def join(self, interaction: discord.Interaction):
        if interaction.user.voice:
            channel = interaction.user.voice.channel
            await channel.connect()
            await interaction.response.send_message(f"加入語音頻道 {channel.name} 成功！")
        else:
            await interaction.response.send_message("您需要先加入一個語音頻道！")

    @discord.app_commands.command(name="leave", description="讓機器人離開語音頻道")
    async def leave(self, interaction: discord.Interaction):
        if interaction.guild.voice_client:
            await interaction.guild.voice_client.disconnect()
            await interaction.response.send_message("已離開語音頻道。")
        else:
            await interaction.response.send_message("機器人未加入任何語音頻道。")

    @discord.app_commands.command(name="play", description="播放指定的音樂 URL (支援 YouTube, Bilibili 等)")
    async def play(self, interaction: discord.Interaction, url: str):
        voice_client = interaction.guild.voice_client
        if not voice_client:
            await interaction.response.send_message("機器人未加入語音頻道，請使用 `/join` 指令讓機器人加入語音頻道。")
            return

        # 使用 yt-dlp 獲取音頻來源
        with youtube_dl.YoutubeDL(YDL_OPTIONS) as ydl:
            info = ydl.extract_info(url, download=False)
            url2 = info['formats'][0]['url']

        # 播放音樂
        voice_client.play(discord.FFmpegPCMAudio(url2, **FFMPEG_OPTIONS))
        await interaction.response.send_message(f"正在播放: {info['title']}")

    @discord.app_commands.command(name="pause", description="暫停播放")
    async def pause(self, interaction: discord.Interaction):
        voice_client = interaction.guild.voice_client
        if voice_client and voice_client.is_playing():
            voice_client.pause()
            await interaction.response.send_message("音樂已暫停。")
        else:
            await interaction.response.send_message("目前沒有播放中的音樂。")

    @discord.app_commands.command(name="resume", description="恢復播放")
    async def resume(self, interaction: discord.Interaction):
        voice_client = interaction.guild.voice_client
        if voice_client and voice_client.is_paused():
            voice_client.resume()
            await interaction.response.send_message("音樂已恢復播放。")
        else:
            await interaction.response.send_message("目前沒有暫停的音樂。")

    @discord.app_commands.command(name="stop", description="停止播放")
    async def stop(self, interaction: discord.Interaction):
        voice_client = interaction.guild.voice_client
        if voice_client and voice_client.is_playing():
            voice_client.stop()
            await interaction.response.send_message("音樂已停止。")
        else:
            await interaction.response.send_message("目前沒有播放中的音樂。")

async def setup(bot):
    await bot.add_cog(MusicCog(bot))
