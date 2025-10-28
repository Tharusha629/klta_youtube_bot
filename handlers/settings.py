from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from utils.stats import get_stats

router = Router()


@router.message(Command("stats"))
async def cmd_stats(message: Message):
    """Handle /stats command"""
    stats = await get_stats()
    
    stats_text = f"""📊 <b>Download Statistics</b>

📹 <b>Total Videos:</b> {stats.get('video', 0):,}
🎧 <b>Total Audio:</b> {stats.get('audio', 0):,}
📥 <b>Total Downloads:</b> {stats.get('total', 0):,}

<i>Statistics reset daily at midnight UTC</i>"""
    
    await message.answer(stats_text)