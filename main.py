import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties

from config import BOT_TOKEN
from handlers import start, download, settings
from utils.logger import setup_logger

# Setup logging
setup_logger()
logger = logging.getLogger(__name__)


async def main():
    """Main function to start the bot"""
    
    # Initialize bot and dispatcher
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    dp = Dispatcher()
    
    # Register routers
    dp.include_router(start.router)
    dp.include_router(download.router)
    dp.include_router(settings.router)
    
    # Start bot
    logger.info("🤖 Bot starting...")
    print("🚀 KLTA YouTube Downloader Pro is running!")
    
    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await bot.session.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("❌ Bot stopped by user")
        print("\n👋 Bot stopped!")