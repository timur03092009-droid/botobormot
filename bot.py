import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
BOT_TOKEN = "8897010267:AAHTZMa5ubNLetM3h0lQ_A-hxkgmh4VM6U8"
logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
@dp.message(Command("start"))
async def send_welcome(message: types.Message):
    # Эта функция отправит приветственное сообщение пользователю
    await message.answer("Привет! Я твой новый бот, созданный на aiogram!")
@dp.message()
async def echo(message: types.Message):
    # Этот бот просто повторяет все, что ему напишут
    await message.answer(message.text)
async def main():
    # Запускаем процесс поллинга (бот сам постоянно проверяет наличие новых сообщений)
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())
