from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandStart
from keyboards.inline.inlinemenu import inline_kalkulyator_menu
from aiogram.types import CallbackQuery
from loader import dp, bot
import html  # HTML belgilarni escapelash uchun

value = ""
old_value = ""


@dp.message_handler(commands=["kalkulyator"])
async def bot_start(message: types.Message):
    global value, old_value
    value = ""
    old_value = ""
    await message.answer("0", reply_markup=inline_kalkulyator_menu)


@dp.callback_query_handler()
async def callback_func(query: CallbackQuery):
    global value, old_value
    data = query.data

    if data == "no":
        await query.answer()
        return
    elif data == "C":
        value = ""
    elif data == "=":
        try:
            value = str(eval(value))
        except:
            value = "Xatolik"
    elif data == "<=":
        # Oxirgi belgini o‘chirish (backspace)
        value = value[:-1]
    else:
        value += data

    if value != old_value:
        # HTML belgilarni xavfsiz qilish
        safe_text = html.escape(value) if value else "0"

        try:
            await bot.edit_message_text(
                chat_id=query.message.chat.id,
                message_id=query.message.message_id,
                text=safe_text,
                reply_markup=inline_kalkulyator_menu,
                parse_mode=None
            )
        except Exception as e:
            print(f"[ERROR] {e}")

        old_value = value
    else:
        await query.answer()

