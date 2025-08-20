from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandStart
from keyboards.inline.inlinemenu import inlinekeymenu
from aiogram.types import CallbackQuery
from aiogram.utils import executor

from loader import dp

Admins = [5388329503]


@dp.message_handler(CommandStart())
async def bot_start(message: types.Message):
    for a in Admins:
        full_name = message.from_user.full_name
        username = message.from_user.username  # @ bilan emas, faqat username

        if username:
            reply_text = f"{full_name} (@{username})"
        else:
            reply_text = f"{full_name} username yo'q"
        await dp.bot.send_message(a, f" Admin Foydalanuvchi {reply_text} start bosdi va botga qo'shildi")
    text = ("Assalomu alaykum botimizga Xush kelibsiz!!!\n"
            "Bizning xizmatlarimiz\n"
            "/valyuta - Valyuta kurslari\n"
            "/kalkulyator - Kalkulyatordan foydalanish\n"
            "/obhavo - Bugungi ob-havo ma'lumotlari\n"
            "/namozvaqti - Namoz vaqtlarini ko'rish")
    await message.answer(text)


@dp.message_handler(commands=["valyuta"])
async def cmd_valyuta(message: types.Message):
    text = "Marhamat Valyuta kurslari!!!"
    await message.answer(text, reply_markup=inlinekeymenu)
