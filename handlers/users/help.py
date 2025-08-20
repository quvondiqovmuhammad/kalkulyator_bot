from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandHelp

from loader import dp


@dp.message_handler(CommandHelp())
async def bot_help(message: types.Message):
    text = ("Buyruqlar: ",
            "/start - Botni ishga tushirish",
            "/valyuta - Valyuta kurslari",
            "/kalkulyator - Kalkulyatordan foydalanish",
            "/obhavo - Bugungi ob-havo ma'lumotlari",
            "/namozvaqti - Namoz vaqtlarini ko'rish"
            "/help - Yordam")

    await message.answer("\n".join(text))