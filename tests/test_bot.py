import unittest
from unittest.mock import AsyncMock, MagicMock, patch
import bot
from cogs.basic import BasicCog
from cogs.music import MusicCog

class TestBotRefactoring(unittest.IsolatedAsyncioTestCase):

    async def test_manage_extension(self):
        interaction = AsyncMock()
        with patch.object(bot.bot, "load_extension", new_callable=AsyncMock) as mock_load:
            await bot._manage_extension(interaction, "basic", "load")
            mock_load.assert_called_once_with("cogs.basic")
            interaction.response.send_message.assert_called_once_with("Loaded basic done.")

        interaction.reset_mock()
        with patch.object(bot.bot, "unload_extension", new_callable=AsyncMock) as mock_unload:
            await bot._manage_extension(interaction, "basic", "unload")
            mock_unload.assert_called_once_with("cogs.basic")
            interaction.response.send_message.assert_called_once_with("UnLoaded basic done.")

        interaction.reset_mock()
        with patch.object(bot.bot, "reload_extension", new_callable=AsyncMock) as mock_reload:
            await bot._manage_extension(interaction, "basic", "reload")
            mock_reload.assert_called_once_with("cogs.basic")
            interaction.response.send_message.assert_called_once_with("ReLoaded basic done.")

    async def test_music_voice_actions(self):
        cog = MusicCog(bot=MagicMock())

        # Test pause success
        interaction = AsyncMock()
        voice_client = MagicMock()
        voice_client.is_playing.return_value = True
        interaction.guild.voice_client = voice_client

        await cog.pause.callback(cog, interaction)
        voice_client.pause.assert_called_once()
        interaction.response.send_message.assert_called_once_with("音樂已暫停。")

        # Test pause fail
        interaction.reset_mock()
        voice_client.reset_mock()
        voice_client.is_playing.return_value = False

        await cog.pause.callback(cog, interaction)
        voice_client.pause.assert_not_called()
        interaction.response.send_message.assert_called_once_with("目前沒有播放中的音樂。")

        # Test resume success
        interaction.reset_mock()
        voice_client.reset_mock()
        voice_client.is_paused.return_value = True

        await cog.resume.callback(cog, interaction)
        voice_client.resume.assert_called_once()
        interaction.response.send_message.assert_called_once_with("音樂已恢復播放。")

        # Test stop success
        interaction.reset_mock()
        voice_client.reset_mock()
        voice_client.is_playing.return_value = True

        await cog.stop.callback(cog, interaction)
        voice_client.stop.assert_called_once()
        interaction.response.send_message.assert_called_once_with("音樂已停止。")

if __name__ == "__main__":
    unittest.main()
