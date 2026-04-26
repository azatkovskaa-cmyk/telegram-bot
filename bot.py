import asyncio
from aiogram import Bot, Dispatcher, types

TOKEN = "8717691190:AAGezcamkELre7pPLFjEKSKs3zaY-z6OpF8"

CHANNEL_LINK = "https://t.me/+U-t8I0HC7twzYTUy"

bot = Bot(token=TOKEN)
dp = Dispatcher()

keyboard = types.InlineKeyboardMarkup(inline_keyboard=[
    [types.InlineKeyboardButton(text="💎 Войти", url=CHANNEL_LINK)]
])

@dp.message()
async def start(message: types.Message):
    await message.answer(
        "💎 Добро пожаловать в GOOD GIRL Kyiv.\n"
        "Ты уже на пути к месту, где уверенность встречается с искренним притяжением 💋\n\n"
        "👇",
        reply_markup=keyboard
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())