import os
import re
import logging
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from utils.youtube import get_video_info, download_video, download_audio
from utils.stats import increment_stats
from config import VIDEO_QUALITIES, VIDEO_FORMATS, AUDIO_FORMATS, MAX_FILE_SIZE_MB

router = Router()
logger = logging.getLogger(__name__)


class DownloadStates(StatesGroup):
    """States for download process"""
    waiting_for_format = State()
    downloading = State()


def is_youtube_url(url: str) -> bool:
    """Check if URL is a valid YouTube link"""
    youtube_regex = r'(https?://)?(www\.)?(youtube\.com/watch\?v=|youtu\.be/)[\w-]+'
    return bool(re.match(youtube_regex, url))


def create_type_keyboard() -> InlineKeyboardMarkup:
    """Create keyboard for video/audio selection"""
    keyboard = [
        [
            InlineKeyboardButton(text="🎥 Video", callback_data="type_video"),
            InlineKeyboardButton(text="🎧 Audio", callback_data="type_audio")
        ]
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def create_video_quality_keyboard() -> InlineKeyboardMarkup:
    """Create keyboard for video quality selection"""
    keyboard = []
    row = []
    
    for i, quality in enumerate(VIDEO_QUALITIES.keys()):
        row.append(InlineKeyboardButton(text=quality, callback_data=f"vq_{quality}"))
        if (i + 1) % 3 == 0:
            keyboard.append(row)
            row = []
    
    if row:
        keyboard.append(row)
    
    keyboard.append([InlineKeyboardButton(text="🔙 Back", callback_data="back_to_type")])
    
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def create_video_format_keyboard(quality: str) -> InlineKeyboardMarkup:
    """Create keyboard for video format selection"""
    keyboard = []
    row = []
    
    for i, fmt in enumerate(VIDEO_FORMATS):
        row.append(InlineKeyboardButton(
            text=fmt.upper(), 
            callback_data=f"vf_{quality}_{fmt}"
        ))
        if (i + 1) % 3 == 0:
            keyboard.append(row)
            row = []
    
    if row:
        keyboard.append(row)
    
    keyboard.append([InlineKeyboardButton(text="🔙 Back", callback_data="back_to_quality")])
    
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def create_audio_format_keyboard() -> InlineKeyboardMarkup:
    """Create keyboard for audio format selection"""
    keyboard = []
    row = []
    
    for i, fmt in enumerate(AUDIO_FORMATS):
        row.append(InlineKeyboardButton(
            text=fmt.upper(), 
            callback_data=f"af_{fmt}"
        ))
        if (i + 1) % 3 == 0:
            keyboard.append(row)
            row = []
    
    if row:
        keyboard.append(row)
    
    keyboard.append([InlineKeyboardButton(text="🔙 Back", callback_data="back_to_type")])
    
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


@router.message(F.text.regexp(r'(https?://)?(www\.)?(youtube\.com/watch\?v=|youtu\.be/)[\w-]+'))
async def handle_youtube_link(message: Message, state: FSMContext):
    """Handle YouTube link messages"""
    url = message.text.strip()
    
    if not is_youtube_url(url):
        await message.answer("❌ Invalid YouTube link. Please send a valid YouTube URL.")
        return
    
    # Store URL in state
    await state.update_data(url=url)
    
    # Get video info
    info_msg = await message.answer("🔍 Fetching video information...")
    
    try:
        video_info = await get_video_info(url)
        
        if not video_info:
            await info_msg.edit_text("❌ Could not fetch video information. Please check the link and try again.")
            return
        
        # Store video info
        await state.update_data(video_info=video_info)
        
        # Show video info and options
        info_text = f"""📹 <b>{video_info['title']}</b>

👤 <b>Channel:</b> {video_info['uploader']}
⏱️ <b>Duration:</b> {video_info['duration']}
👁️ <b>Views:</b> {video_info['views']:,}

🎥 What would you like to download?"""
        
        await info_msg.edit_text(
            info_text,
            reply_markup=create_type_keyboard()
        )
        
    except Exception as e:
        logger.error(f"Error fetching video info: {e}")
        await info_msg.edit_text("❌ An error occurred while fetching video information. Please try again later.")


@router.callback_query(F.data == "type_video")
async def select_video_type(callback: CallbackQuery, state: FSMContext):
    """Handle video type selection"""
    await callback.message.edit_text(
        "💾 <b>Choose video quality:</b>",
        reply_markup=create_video_quality_keyboard()
    )
    await callback.answer()


@router.callback_query(F.data == "type_audio")
async def select_audio_type(callback: CallbackQuery, state: FSMContext):
    """Handle audio type selection"""
    await callback.message.edit_text(
        "🎧 <b>Choose audio format:</b>",
        reply_markup=create_audio_format_keyboard()
    )
    await callback.answer()


@router.callback_query(F.data.startswith("vq_"))
async def select_video_quality(callback: CallbackQuery, state: FSMContext):
    """Handle video quality selection"""
    quality = callback.data.split("_")[1]
    await state.update_data(quality=quality)
    
    await callback.message.edit_text(
        f"📦 <b>Quality: {quality}</b>\n\nChoose video format:",
        reply_markup=create_video_format_keyboard(quality)
    )
    await callback.answer()


@router.callback_query(F.data.startswith("vf_"))
async def download_video_file(callback: CallbackQuery, state: FSMContext):
    """Handle video download"""
    parts = callback.data.split("_")
    quality = parts[1]
    format_ext = parts[2]
    
    data = await state.get_data()
    url = data.get('url')
    video_info = data.get('video_info')
    
    if not url or not video_info:
        await callback.answer("❌ Session expired. Please send the link again.", show_alert=True)
        return
    
    # Update message
    await callback.message.edit_text(
        f"⏳ <b>Downloading video...</b>\n\n"
        f"📹 {video_info['title']}\n"
        f"📊 Quality: {quality}\n"
        f"📦 Format: {format_ext.upper()}\n\n"
        f"Please wait..."
    )
    
    try:
        # Download video
        file_path = await download_video(url, quality, format_ext, callback.message)
        
        if not file_path or not os.path.exists(file_path):
            await callback.message.edit_text("❌ Download failed. Please try again.")
            await callback.answer()
            return
        
        # Check file size
        file_size = os.path.getsize(file_path)
        file_size_mb = file_size / (1024 * 1024)
        
        if file_size_mb > MAX_FILE_SIZE_MB:
            os.remove(file_path)
            await callback.message.edit_text(
                f"❌ <b>File too large!</b>\n\n"
                f"File size: {file_size_mb:.2f} MB\n"
                f"Telegram limit: {MAX_FILE_SIZE_MB} MB (2GB)\n\n"
                f"Please try a lower quality."
            )
            await callback.answer()
            return
        
        # Upload to Telegram
        await callback.message.edit_text(
            f"📤 <b>Uploading to Telegram...</b>\n\n"
            f"Size: {file_size_mb:.2f} MB"
        )
        
        with open(file_path, 'rb') as video_file:
            await callback.message.answer_video(
                video=video_file,
                caption=f"✅ <b>{video_info['title']}</b>\n\n"
                        f"📊 Quality: {quality}\n"
                        f"📦 Format: {format_ext.upper()}\n"
                        f"💾 Size: {file_size_mb:.2f} MB"
            )
        
        await callback.message.edit_text("✅ <b>Done! Enjoy your video 🎁</b>")
        
        # Clean up
        os.remove(file_path)
        
        # Update stats
        await increment_stats('video')
        
    except Exception as e:
        logger.error(f"Error downloading video: {e}")
        await callback.message.edit_text(
            "❌ An error occurred during download. Please try again later."
        )
    
    await callback.answer()


@router.callback_query(F.data.startswith("af_"))
async def download_audio_file(callback: CallbackQuery, state: FSMContext):
    """Handle audio download"""
    format_ext = callback.data.split("_")[1]
    
    data = await state.get_data()
    url = data.get('url')
    video_info = data.get('video_info')
    
    if not url or not video_info:
        await callback.answer("❌ Session expired. Please send the link again.", show_alert=True)
        return
    
    # Update message
    await callback.message.edit_text(
        f"⏳ <b>Downloading audio...</b>\n\n"
        f"🎵 {video_info['title']}\n"
        f"🎧 Format: {format_ext.upper()}\n\n"
        f"Please wait..."
    )
    
    try:
        # Download audio
        file_path = await download_audio(url, format_ext, callback.message)
        
        if not file_path or not os.path.exists(file_path):
            await callback.message.edit_text("❌ Download failed. Please try again.")
            await callback.answer()
            return
        
        # Check file size
        file_size = os.path.getsize(file_path)
        file_size_mb = file_size / (1024 * 1024)
        
        if file_size_mb > MAX_FILE_SIZE_MB:
            os.remove(file_path)
            await callback.message.edit_text(
                f"❌ <b>File too large!</b>\n\n"
                f"File size: {file_size_mb:.2f} MB\n"
                f"Telegram limit: {MAX_FILE_SIZE_MB} MB (2GB)"
            )
            await callback.answer()
            return
        
        # Upload to Telegram
        await callback.message.edit_text(
            f"📤 <b>Uploading to Telegram...</b>\n\n"
            f"Size: {file_size_mb:.2f} MB"
        )
        
        with open(file_path, 'rb') as audio_file:
            await callback.message.answer_audio(
                audio=audio_file,
                caption=f"✅ <b>{video_info['title']}</b>\n\n"
                        f"🎧 Format: {format_ext.upper()}\n"
                        f"💾 Size: {file_size_mb:.2f} MB"
            )
        
        await callback.message.edit_text("✅ <b>Done! Enjoy your audio 🎁</b>")
        
        # Clean up
        os.remove(file_path)
        
        # Update stats
        await increment_stats('audio')
        
    except Exception as e:
        logger.error(f"Error downloading audio: {e}")
        await callback.message.edit_text(
            "❌ An error occurred during download. Please try again later."
        )
    
    await callback.answer()


@router.callback_query(F.data == "back_to_type")
async def back_to_type(callback: CallbackQuery, state: FSMContext):
    """Go back to type selection"""
    data = await state.get_data()
    video_info = data.get('video_info')
    
    info_text = f"""📹 <b>{video_info['title']}</b>

👤 <b>Channel:</b> {video_info['uploader']}
⏱️ <b>Duration:</b> {video_info['duration']}
👁️ <b>Views:</b> {video_info['views']:,}

🎥 What would you like to download?"""
    
    await callback.message.edit_text(
        info_text,
        reply_markup=create_type_keyboard()
    )
    await callback.answer()


@router.callback_query(F.data == "back_to_quality")
async def back_to_quality(callback: CallbackQuery, state: FSMContext):
    """Go back to quality selection"""
    await callback.message.edit_text(
        "💾 <b>Choose video quality:</b>",
        reply_markup=create_video_quality_keyboard()
    )
    await callback.answer()