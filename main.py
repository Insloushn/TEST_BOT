import os
import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Получение токена из переменных окружения Railway
BOT_TOKEN = os.environ.get('BOT_TOKEN')

if not BOT_TOKEN:
    raise ValueError("❌ Токен бота не найден! Добавь BOT_TOKEN в Variables Railway")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

def create_main_keyboard():
    keyboard = [
        [types.KeyboardButton(text="🎯 Кнопка 1"), types.KeyboardButton(text="📊 Кнопка 2")],
        [types.KeyboardButton(text="⚙️ Кнопка 3"), types.KeyboardButton(text="ℹ️ Кнопка 4")]
    ]
    return types.ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    keyboard = create_main_keyboard()
    await message.answer(
        f"👋 Привет, {message.from_user.first_name}!\n\n"
        "🚀 Бот работает на Railway!",
        reply_markup=keyboard
    )

@dp.message(lambda message: message.text == "📊 Кнопка 2")
async def button2_handler(message: types.Message):
    await message.answer("📊 Статистика:\n\n• Пользователей: 154\n• Сообщений: 1,234\n• Хостинг: Railway 🚀")

@dp.message()
async def other_buttons(message: types.Message):
    await message.answer(f"✅ Кнопка: {message.text}")

async def main():
    logger.info("🚀 Бот запущен на Railway!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
