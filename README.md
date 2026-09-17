# Discord 機器人 (Discord Bot)

這是一個基於 `discord.py` 開發的 Discord 機器人，支援動態載入/卸載/重新載入 Cog 擴充模組、基本互動指令以及語音音樂播放功能。

---

## 目錄

- [功能特色](#功能特色)
- [指令說明](#指令說明)
  - [系統與 Cog 管理指令](#系統與-cog-管理指令)
  - [基礎指令 (BasicCog)](#基礎指令-basiccog)
  - [音樂指令 (MusicCog)](#音樂指令-musiccog)
- [環境需求與安裝](#環境需求與安裝)
- [專案設定](#專案設定)
- [執行方式](#執行方式)
- [單元測試](#單元測試)
- [參考資料](#參考資料)

---

## 功能特色

- **動態 Cog 模組管理**：可在不重啟 Bot 的情況下，動態載入 (`load`)、卸載 (`unload`) 與重新載入 (`reload`) `cogs/` 資料夾中的模組。
- **斜線指令 (Slash Commands)**：全面整合 Discord 的 App Commands / Slash Commands 功能。
- **音樂播放**：整合 `yt-dlp` 與 `FFmpeg`，支援播放 YouTube 等平台的音樂，並提供語音頻道加入、離開、暫停、恢復與停止等控制指令。

---

## 指令說明

### 系統與 Cog 管理指令

| 指令 | 描述 |
| --- | --- |
| `/load <extension>` | 載入指定的 Cog 檔案（例如 `basic` 或 `music`） |
| `/unload <extension>` | 卸載指定的 Cog 檔案 |
| `/reload <extension>` | 重新載入指定的 Cog 檔案 |

### 基礎指令 (BasicCog)

| 指令 | 描述 |
| --- | --- |
| `/ping` | 顯示機器人當前延遲 (ms) |
| `/nhentai <numbers>` | 輸出指定號碼之 nhentai 作品連結 |

### 音樂指令 (MusicCog)

| 指令 | 描述 |
| --- | --- |
| `/join` | 讓機器人加入您當前所在的語音頻道 |
| `/leave` | 讓機器人離開語音頻道 |
| `/play <url>` | 播放指定 URL 的音樂（支援 YouTube、Bilibili 等） |
| `/pause` | 暫停當前播放的音樂 |
| `/resume` | 恢復播放暫停的音樂 |
| `/stop` | 停止音樂播放 |

---

## 環境需求與安裝

### 1. 套件需求

專案需使用 Python 3.10+，主要依賴套件如下：
- `discord.py`
- `yt-dlp`
- `python-dotenv`

安裝步驟：
```bash
pip install discord.py yt-dlp python-dotenv
```

### 2. 系統工具

音樂播放功能需要系統安裝 **FFmpeg** 並將其加入系統環境變數中：
- Linux (Ubuntu/Debian): `sudo apt-get install ffmpeg`
- macOS: `brew install ffmpeg`
- Windows: 下載 FFmpeg 二進位檔並將其 `bin` 目錄加入 Path 環境變數

---

## 專案設定

在專案根目錄下建立 `.env` 檔案，並填入您的 Discord Bot Token：

```env
Token=YOUR_DISCORD_BOT_TOKEN_HERE
```

---

## 執行方式

於專案根目錄下執行以下指令啟動機器人：

```bash
python bot.py
```

---

## 單元測試

可以使用 Python 內建的 `unittest` 執行測試：

```bash
python3 -m unittest discover tests
```

---

## 參考資料

https://hackmd.io/@kangjw/Discordpy%E6%A9%9F%E5%99%A8%E4%BA%BA%E5%BE%9E0%E5%88%B01%E8%B6%85%E8%A9%B3%E7%B4%B0%E6%95%99%E5%AD%B8
https://hackmd.io/@smallshawn95
