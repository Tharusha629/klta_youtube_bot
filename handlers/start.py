from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message

from config import WELCOME_MESSAGE, HELP_MESSAGE, ABOUT_MESSAGE

router = Router()


@router.message(Command("start"))
async def cmd_start(message: Message):
    """Handle /start command"""
    await message.answer(WELCOME_MESSAGE)


@router.message(Command("help"))
async def cmd_help(message: Message):
    """Handle /help command"""
    await message.answer(HELP_MESSAGE)


@router.message(Command("about"))
async def cmd_about(message: Message):
    """Handle /about command"""
    await message.answer(ABOUT_MESSAGE)