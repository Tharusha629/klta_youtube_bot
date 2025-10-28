# 🎬 KLTA YouTube Downloader Pro

A powerful Telegram bot for downloading YouTube videos and audio in multiple formats and qualities.

## ✨ Features

### 🎥 Video Download
- **Qualities:** 144p, 240p, 360p, 480p, 720p (HD), 1080p (Full HD), 1440p (2K), 2160p (4K), 4320p (8K)
- **Formats:** MP4, MKV, WEBM, AVI, MOV, FLV, 3GP, M4V, MPG, WMV

### 🎧 Audio Download
- **Formats:** MP3, M4A, WAV, AAC, WMA, OGG, FLAC, ALAC, OPUS
- **Quality:** High-quality audio extraction (320kbps)

### 📊 Additional Features
- Progress tracking with emojis
- File size warnings (2GB Telegram limit)
- Download statistics
- Error handling
- Async operations for speed
- Clean, intuitive interface

## 🚀 Installation Guide

### Prerequisites
- Python 3.9 or higher
- FFmpeg installed on your system
- A Telegram Bot Token from BotFather

### Step 1: Clone or Download
```bash
# Create project directory
mkdir klta_youtube_bot
cd klta_youtube_bot
```

### Step 2: Install FFmpeg

**Windows:**
1. Download from [ffmpeg.org](https://ffmpeg.org/download.html)
2. Extract to `C:\ffmpeg`
3. Add `C:\ffmpeg\bin` to your System PATH

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install ffmpeg
```

Verify installation:
```bash
ffmpeg -version
```

### Step 3: Set Up Python Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Configure Bot Token

1. **Get your bot token:**
   - Open Telegram and search for `@BotFather`
   - Send `/newbot`
   - Follow instructions to create your bot
   - Copy the token (looks like: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

2. **Create `.env` file:**
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your token:
BOT_TOKEN=your_bot_token_here
ADMIN_ID=your_telegram_user_id
```

### Step 5: Project Structure
Ensure your project has this structure:
```
klta_youtube_bot/
├── main.py
├── config.py
├── .env
├── requirements.txt
├── README.md
├── handlers/
│   ├── __init__.py
│   ├── start.py
│   ├── download.py
│   └── settings.py
├── utils/
│   ├── __init__.py
│   ├── youtube.py
│   ├── stats.py
│   └── logger.py
└── data/
    ├── downloads/
    └── logs/
```

### Step 6: Run the Bot
```bash
# Make sure virtual environment is activated
python main.py
```

You should see:
```
🚀 KLTA YouTube Downloader Pro is running!
```

## 📱 Usage

### Commands
- `/start` - Start the bot
- `/help` - Show help message
- `/about` - About this bot
- `/stats` - View download statistics

### How to Download

1. **Send a YouTube link** to the bot
   - Example: `https://www.youtube.com/watch?v=dQw4w9WgXcQ`

2. **Choose download type:**
   - 🎥 Video
   - 🎧 Audio

3. **Select quality/format:**
   - For videos: Choose quality (144p - 8K) then format
   - For audio: Choose format directly

4. **Wait for download:**
   - Bot will show progress messages
   - File will be sent directly to you

## ⚙️ Configuration

### Modify Settings (config.py)
```python
# Change download directory
DOWNLOAD_DIR = 'path/to/downloads'

# Modify available qualities
VIDEO_QUALITIES = {
    '720p': '720',
    '1080p': '1080',
}

# Customize messages
WELCOME_MESSAGE = "Your custom welcome message"
```

## 🛠️ Troubleshooting

### Bot doesn't start
- Check if your `.env` file contains the correct bot token
- Verify Python version: `python --version` (should be 3.9+)
- Ensure all dependencies are installed: `pip install -r requirements.txt`

### FFmpeg errors
- Verify FFmpeg is installed: `ffmpeg -version`
- On Windows, check if FFmpeg is in your PATH
- Try reinstalling FFmpeg

### Download fails
- Check internet connection
- Verify YouTube link is valid and public
- Some videos may be restricted by region or age
- Check bot logs in `data/logs/` directory

### File too large error
- Try selecting a lower quality
- Telegram has a 2GB file size limit
- Consider using audio-only for large videos

### Permission errors
- Ensure bot has write permissions to `data/` directory
- On Linux/macOS: `chmod -R 755 data/`

## 📊 Features Breakdown

### Video Download Process
1. User sends YouTube link
2. Bot extracts video information
3. Shows available qualities and formats
4. Downloads video in selected quality
5. Converts to selected format (if needed)
6. Uploads to Telegram

### Audio Download Process
1. User sends YouTube link
2. Bot extracts audio stream
3. Converts to selected format
4. Uploads to Telegram

### Statistics Tracking
- Tracks daily downloads (video/audio)
- Resets automatically at midnight UTC
- Stored in `data/stats.json`

## 🔒 Security Notes

- Never share your `.env` file or bot token
- Add `.env` to `.gitignore` if using Git
- Keep `yt-dlp` updated for latest security patches
- Monitor bot logs for suspicious activity

## 📝 License

This project is for educational purposes. Respect YouTube's Terms of Service and copyright laws.

## 🤝 Contributing

Feel free to submit issues or pull requests for improvements!

## 📞 Support

For issues or questions:
- Check the troubleshooting section above
- Review bot logs in `data/logs/`
- Open an issue on GitHub (if applicable)

## 🎉 Enjoy!

Your YouTube Downloader Pro bot is ready to use! Share with friends and enjoy downloading content! 🚀

---

Made with ❤️ for video enthusiasts