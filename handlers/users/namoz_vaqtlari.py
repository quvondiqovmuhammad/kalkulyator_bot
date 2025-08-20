from aiogram import types
import requests
from keyboards.default.defaultmenu import default_location
from keyboards.inline.inlinemenu import inline_namozvaqtlari_menu, inline_namoz_shahar_menu
from loader import dp

from aiogram.dispatcher import FSMContext
import pytz
from datetime import datetime, timezone

@dp.message_handler(commands=["namozvaqti"])
async def cmd_valyuta(message: types.Message):
    text = "Joylashuvingizni berish turini tanlang!!!"
    await message.answer(text, reply_markup=inline_namozvaqtlari_menu)


@dp.callback_query_handler(lambda c: c.data.startswith("namoz_shahar") or c.data == "namoz_lokatsiya")
async def universal_callback_handler(callback: types.CallbackQuery):
    data = callback.data

    if data == "namoz_shahar":
        await callback.message.edit_text(
            "Shaharni tanlang:",
            reply_markup=inline_namoz_shahar_menu
        )

    # elif data == "namoz_lokatsiya":
    #     await callback.message.answer(
    #         "📍 Lokatsiyani yuboring", reply_markup=default_location
    #     )
    await callback.answer()


shaharlar = {
    'andijon': 'Andijan',
    'buxoro': 'Bukhara',
    'fargona': 'Fergana',
    'jizzax': 'Jizzakh',
    'xorazm': 'Urgench',
    'namangan': 'Namangan',
    'navoiy': 'Navoi',
    'qashqadaryo': 'Karshi',
    'qoraqalpogiston': 'Nukus',
    'samarqand': 'Samarkand',
    'siraryo': 'Gulistan',
    'surxondaryo': 'Termez',
    'toshkent': 'Tashkent'
}

@dp.callback_query_handler(lambda c: c.data.startswith("namoz_city_"))
async def get_prayer_times(callback: types.CallbackQuery):
    user_input = callback.data.replace("namoz_city_", "")
    city = shaharlar[user_input]

    url = f"https://api.aladhan.com/v1/timingsByCity?city={city}&country=Uzbekistan&method=2"
    response = requests.get(url).json()

    timings = response["data"]["timings"]
    text = (
        f"📍 <b>{city}</b> namoz vaqtlari\n\n"
        f"🌅 Bomdod: {timings['Fajr']}\n"
        f"☀️ Quyosh: {timings['Sunrise']}\n"
        f"🕌 Peshin: {timings['Dhuhr']}\n"
        f"🌇 Asr: {timings['Asr']}\n"
        f"🌆 Shom: {timings['Maghrib']}\n"
        f"🌌 Xufton: {timings['Isha']}"
    )
    await callback.message.edit_text(text, parse_mode="HTML")

#
# @dp.message_handler(content_types=types.ContentType.LOCATION)
# async def get_prayer_times_by_location(message: types.Message):
#     lat = message.location.latitude
#     lon = message.location.longitude
#
#     url = f"https://api.aladhan.com/v1/timings?latitude={lat}&longitude={lon}&method=2"
#     response = requests.get(url)
#     data = response.json()
#
#     timings = data['data']['timings']
#     date = data['data']['date']['readable']
#
#     text = (
#         f"📅 Sana: {date}\n"
#         f"🌅 Bomdod: {timings['Fajr']}\n"
#         f"☀ Quyosh: {timings['Sunrise']}\n"
#         f"🕛 Peshin: {timings['Dhuhr']}\n"
#         f"🌇 Asr: {timings['Asr']}\n"
#         f"🌆 Shom: {timings['Maghrib']}\n"
#         f"🌙 Xufton: {timings['Isha']}"
#     )
#
#     await message.answer(text)
