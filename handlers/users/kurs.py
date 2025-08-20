from loader import dp
from aiogram.types import CallbackQuery
from datetime import datetime
import requests

API_URL = "https://v6.exchangerate-api.com/v6/8e57f71995e4daea0575e6dd/latest/"

#admin tugmasi uchun handler
@dp.callback_query_handler(text="admin")
async def select_admin(call:CallbackQuery):
    #Bu xabar yuboradi
    #await call.message.answer("Bot admini:👨‍💻@M700M007")
    #bu yonib o'chib qoladi
    await call.answer("Bot admini:👨‍💻@Mr_700M007")

# Helper function
async def send_exchange_rate(call: CallbackQuery, base: str, flag: str):
    try:
        url = f"{API_URL}{base}"
        r = requests.get(url)
        data = r.json()

        rate = data['conversion_rates']['UZS']
        date_str = data['time_last_update_utc']
        dt = datetime.strptime(date_str, '%a, %d %b %Y %H:%M:%S %z')
        formatted_date = dt.strftime('%d.%m.%Y')

        msg = f"🕔 Sana: {formatted_date}\n\n"
        msg += f"{flag} 🔁 🇺🇿 1{base} = {rate} so'm  "

        await call.message.answer(msg)
    except Exception as e:
        await call.message.answer("❌ Kurslarni olishda xatolik yuz berdi.")

# USD
@dp.callback_query_handler(text="usduzs")
async def usd_handler(call: CallbackQuery):
    await send_exchange_rate(call, base="USD", flag="🇺🇸")

# EUR
@dp.callback_query_handler(text="eurouzs")
async def eur_handler(call: CallbackQuery):
    await send_exchange_rate(call, base="EUR", flag="🇪🇺")

# RUB
@dp.callback_query_handler(text="rubuzs")
async def rub_handler(call: CallbackQuery):
    await send_exchange_rate(call, base="RUB", flag="🇷🇺")

# GBP
@dp.callback_query_handler(text="gbpuzs")
async def gbp_handler(call: CallbackQuery):
    await send_exchange_rate(call, base="GBP", flag="🇬🇧")

# CNY
@dp.callback_query_handler(text="cnyuzs")
async def cny_handler(call: CallbackQuery):
    await send_exchange_rate(call, base="CNY", flag="🇨🇳")

# AED
@dp.callback_query_handler(text="aeduzs")
async def aed_handler(call: CallbackQuery):
    await send_exchange_rate(call, base="AED", flag="🇦🇪")

# KZT
@dp.callback_query_handler(text="kztuzs")
async def kzt_handler(call: CallbackQuery):
    await send_exchange_rate(call, base="KZT", flag="🇰🇿")

# TRY
@dp.callback_query_handler(text="turuzs")
async def try_handler(call: CallbackQuery):
    await send_exchange_rate(call, base="TRY", flag="🇹🇷")

