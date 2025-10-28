import os
import asyncio
import logging
from typing import Optional, Dict
import yt_dlp

from config import DOWNLOAD_DIR, VIDEO_QUALITIES

logger = logging.getLogger(__name__)


async def get_video_info(url: str) -> Optional[Dict]:
    """Get video information from YouTube URL"""
    try:
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': False,
        }
        
        loop = asyncio.get_event_loop()
        
        def fetch_info():
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                return ydl.extract_info(url, download=False)
        
        info = await loop.run_in_executor(None, fetch_info)
        
        if not info:
            return None
        
        # Format duration
        duration = info.get('duration', 0)
        hours = duration // 3600
        minutes = (duration % 3600) // 60
        seconds = duration % 60
        
        if hours > 0:
            duration_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        else:
            duration_str = f"{minutes:02d}:{seconds:02d}"
        
        return {
            'title': info.get('title', 'Unknown'),
            'uploader': info.get('uploader', 'Unknown'),
            'duration': duration_str,
            'views': info.get('view_count', 0),
            'thumbnail': info.get('thumbnail', ''),
        }
        
    except Exception as e:
        logger.error(f"Error getting video info: {e}")
        return None


async def download_video(url: str, quality: str, format_ext: str, message) -> Optional[str]:
    """Download video from YouTube"""
    try:
        # Generate unique filename
        import time
        timestamp = int(time.time())
        output_file = os.path.join(DOWNLOAD_DIR, f"video_{timestamp}.{format_ext}")
        
        # Map quality to format code
        quality_code = VIDEO_QUALITIES.get(quality, 'best')
        
        # Configure yt-dlp options
        ydl_opts = {
            'format': f'bestvideo[height<={quality_code.replace("p", "")}]+bestaudio/best' if quality_code not in ['worst', 'best'] else quality_code,
            'outtmpl': output_file,
            'merge_output_format': format_ext,
            'quiet': False,
            'no_warnings': False,
            'postprocessors': [{
                'key': 'FFmpegVideoConvertor',
                'preferedformat': format_ext,
            }],
        }
        
        # Update progress message
        await message.edit_text(
            f"⏳ <b>Downloading...</b>\n\n"
            f"This may take a few minutes depending on file size."
        )
        
        loop = asyncio.get_event_loop()
        
        def download():
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
        
        await loop.run_in_executor(None, download)
        
        # yt-dlp might change the extension after conversion
        # Check for the file with original extension first
        if os.path.exists(output_file):
            return output_file
        
        # Check for common output files
        base_name = output_file.rsplit('.', 1)[0]
        for ext in [format_ext, 'mp4', 'mkv', 'webm']:
            possible_file = f"{base_name}.{ext}"
            if os.path.exists(possible_file):
                return possible_file
        
        logger.error(f"Downloaded file not found: {output_file}")
        return None
        
    except Exception as e:
        logger.error(f"Error downloading video: {e}")
        return None


async def download_audio(url: str, format_ext: str, message) -> Optional[str]:
    """Download audio from YouTube"""
    try:
        # Generate unique filename
        import time
        timestamp = int(time.time())
        output_file = os.path.join(DOWNLOAD_DIR, f"audio_{timestamp}.{format_ext}")
        
        # Configure yt-dlp options for audio
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': output_file,
            'quiet': False,
            'no_warnings': False,
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': format_ext,
                'preferredquality': '320',
            }],
        }
        
        # Update progress message
        await message.edit_text(
            f"⏳ <b>Downloading audio...</b>\n\n"
            f"🔄 Converting to {format_ext.upper()}..."
        )
        
        loop = asyncio.get_event_loop()
        
        def download():
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
        
        await loop.run_in_executor(None, download)
        
        # yt-dlp changes extension after audio extraction
        base_name = output_file.rsplit('.', 1)[0]
        audio_file = f"{base_name}.{format_ext}"
        
        if os.path.exists(audio_file):
            return audio_file
        
        # Check if original file exists (without conversion)
        if os.path.exists(output_file):
            return output_file
        
        logger.error(f"Downloaded audio file not found: {audio_file}")
        return None
        
    except Exception as e:
        logger.error(f"Error downloading audio: {e}")
        return None