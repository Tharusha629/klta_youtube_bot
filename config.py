import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Bot Configuration
BOT_TOKEN = os.getenv('BOT_TOKEN')
ADMIN_ID = os.getenv('ADMIN_ID', '')

# Telegram limits
MAX_FILE_SIZE = 2 * 1024 * 1024 * 1024  # 2GB in bytes
MAX_FILE_SIZE_MB = 2048  # 2GB in MB

# Directories
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOWNLOAD_DIR = os.path.join(BASE_DIR, 'data', 'downloads')
LOG_DIR = os.path.join(BASE_DIR, 'data', 'logs')
STATS_FILE = os.path.join(BASE_DIR, 'data', 'stats.json')

# Create directories if they don't exist
os.makedirs(DOWNLOAD_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(os.path.join(BASE_DIR, 'data'), exist_ok=True)

# Video qualities and formats
VIDEO_QUALITIES = {
    '144p': 'worst',
    '240p': '240',
    '360p': '360',
    '480p': '480',
    '720p': '720',
    '1080p': '1080',
    '1440p': '1440',
    '2160p': '2160',
    '4320p': '4320'
}

VIDEO_FORMATS = ['mp4', 'mkv', 'webm', 'avi', 'mov', 'flv', '3gp', 'm4v', 'mpg', 'wmv']

# Audio formats
AUDIO_FORMATS = ['mp3', 'm4a', 'wav', 'aac', 'wma', 'ogg', 'flac', 'alac', 'opus']

# Bot messages
WELCOME_MESSAGE = """👋 <b>Hello! I'm YouTube Downloader Pro</b> 🚀

🎬 Send me any YouTube link to begin downloading!
You can choose 🎥 <b>Video</b> or 🎧 <b>Audio</b> in multiple formats and qualities.

<b>Available Commands:</b>
/start - Start the bot
/help - Show help message
/about - About this bot
/stats - Download statistics

💡 <b>Tip:</b> Just paste a YouTube link to get started!"""

HELP_MESSAGE = """📖 <b>How to use this bot:</b>

1️⃣ Send me a YouTube video link
2️⃣ Choose between Video 🎥 or Audio 🎧
3️⃣ Select your preferred quality/format
4️⃣ Wait for the download to complete
5️⃣ Receive your file! 🎁

<b>Supported Video Qualities:</b>
144p, 240p, 360p, 480p, 720p (HD), 1080p (Full HD), 1440p (2K), 2160p (4K), 4320p (8K)

<b>Supported Video Formats:</b>
MP4, MKV, WEBM, AVI, MOV, FLV, 3GP, M4V, MPG, WMV

<b>Supported Audio Formats:</b>
MP3, M4A, WAV, AAC, WMA, OGG, FLAC, ALAC, OPUS

⚠️ <b>Note:</b> Files larger than 2GB cannot be sent via Telegram."""

ABOUT_MESSAGE = """ℹ️ <b>About KLTA YouTube Downloader Pro</b>

🤖 <b>Bot:</b> @klta_myyt_downloader_bot
🏗️ <b>Version:</b> 1.0.0
⚡ <b>Powered by:</b> yt-dlp & aiogram

<b>Features:</b>
✅ Download videos in any quality (144p to 8K)
✅ Download audio in multiple formats
✅ Fast async operations
✅ Support for all major formats
✅ Progress tracking
✅ File size warnings

📧 <b>Need help?</b> Use /help command

Made with ❤️ for video enthusiasts!