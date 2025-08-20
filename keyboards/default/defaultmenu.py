from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

default_location=ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="📍 Lokatsiyani yuborish",request_location=True),
        ],
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)