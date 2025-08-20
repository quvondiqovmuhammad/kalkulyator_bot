from aiogram import types
import requests

from keyboards.default.defaultmenu import default_location
from keyboards.inline.inlinemenu import inline_obhavo_menu, inline_shahar_menu
from loader import dp

from aiogram.dispatcher import FSMContext
import pytz
from datetime import datetime, timezone

@dp.message_handler(commands=["obhavo"])
async def cmd_valyuta(message:types.Message):
    text=f"Joylashuvingizni berish turini tanlang!!!"
    await message.answer(text,reply_markup=inline_obhavo_menu)


@dp.callback_query_handler(lambda c: c.data.startswith("shahar") or c.data == "lokatsiya")
async def universal_callback_handler(callback: types.CallbackQuery):
    data = callback.data

    if data == "shahar":
        await callback.message.edit_text(
            "Shaharni tanlang:",
            reply_markup=inline_shahar_menu
        )

    elif data == "lokatsiya":
        await callback.message.answer(
            "📍 Lokatsiyani yuboring", reply_markup=default_location
        )
    await callback.answer()



api_key1 = 'e2459e166cad489b80c183114250508'  # bu yerga sizning API kalitingiz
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
    'siraryo': 'Gulistan',  # Sirdaryo viloyatining markazi
    'surxondaryo': 'Termez',
    'toshkent': 'Tashkent'
}


moon_phases_uz = {
    "New Moon": "Yangi oy",
    "Waxing Crescent": "Oy o‘smoqda",
    "First Quarter": "Birinchi chorak",
    "Waxing Gibbous": "Yarim to‘lin oyga yaqin",
    "Full Moon": "To‘lin oy",
    "Waning Gibbous": "Yarim to‘lin oydan kamaymoqda",
    "Last Quarter": "So‘nggi chorak",
    "Waning Crescent": "Oy tugayotgan"
}

@dp.callback_query_handler(lambda c: c.data in shaharlar)
async def get_weather(callback: types.CallbackQuery):
    user_input = callback.data
    city = shaharlar[user_input]

    url = f"http://api.weatherapi.com/v1/forecast.json?key={api_key1}&q={city}&days=1&aqi=no&alerts=no"

    try:
        response = requests.get(url)
        data = response.json()

        if "error" in data:
            await callback.message.edit_text("❌ Ob-havo topilmadi.")
        else:
            current = data["current"]
            forecast = data["forecast"]["forecastday"][0]
            astro = forecast["astro"]
            day = forecast["day"]

            temp_now = current["temp_c"]
            feels_like = current["feelslike_c"]
            humidity = current["humidity"]
            wind_kph = current["wind_kph"]
            pressure = current["pressure_mb"]
            moon_phase_en = astro["moon_phase"]
            sunrise = astro["sunrise"]
            sunset = astro["sunset"]
            temp_min = round(day["mintemp_c"])
            temp_max = round(day["maxtemp_c"])

            # km/h -> m/s (1 m/s = 3.6 km/h)
            wind_m_s = round(wind_kph / 3.6, 1)

            # Oy fazasini o‘zbekchaga tarjima qilish
            moon_phase_uz = moon_phases_uz.get(moon_phase_en, moon_phase_en)

            # Sana: 07-August kabi
            today = datetime.now().strftime("%d-%B")

            # Matn
            text = (
                f"📆 Bugun, {today}\n"
                f"📍 <b>{city}</b> shahri ob-havosi:\n"
                f"🌤 +{temp_max}°...+{temp_min}°\n\n"
                f"🌡 Hozir: +{temp_now}°\n"
                f"🤔 Sezilishi: +{feels_like}°\n"
                f"💧 Namlik: {humidity}%\n"
                f"💨 Shamol: {wind_m_s} m/s\n"
                f"⚖️ Bosim: {pressure} mb\n\n"
                f"🌙 Oy: {moon_phase_uz}\n"
                f"🌇 Quyosh chiqishi: {sunrise.replace(' AM', '').replace(' PM', '')}\n"
                f"🌆 Quyosh botishi: {sunset.replace(' AM', '').replace(' PM', '')}"
            )

            await callback.message.edit_text(text, parse_mode="HTML")

    except Exception as e:
        await callback.message.edit_text("⚠️ Ma’lumot olishda xatolik.")

    await callback.answer()



API_KEY2 = "dPhZtvElYyDIAguXoY6AXmWtEmlgYnSC"  # <-- o'zingizning API kalitingizni yozing

@dp.message_handler(content_types=types.ContentType.LOCATION)
async def handle_location(message: types.Message, state: FSMContext):
    lat = message.location.latitude
    lon = message.location.longitude

    # Asosiy ob-havo (real-time)
    realtime_url = f"https://api.tomorrow.io/v4/weather/realtime?location={lat},{lon}&apikey={API_KEY2}"
    realtime_response = requests.get(realtime_url)

    if realtime_response.status_code != 200:
        await message.answer("❌ Real-time ma'lumotlarni olishda xatolik yuz berdi.")
        return

    weather = realtime_response.json()["data"]["values"]

    temp_now = round(weather.get("temperature", 0))
    feels_like = round(weather.get("temperatureApparent", temp_now))  # Seziladigan harorat
    humidity = round(weather.get("humidity", 0))
    wind_speed = round(weather.get("windSpeed", 0), 1)
    wind_dir_deg = weather.get("windDirection", 0)
    pressure = round(weather.get("pressureSeaLevel", 0))
    moon_phase_raw = weather.get("moonPhase", "new")

    moon_phases = {
        "new": "Yosh oy",
        "waxingCrescent": "O‘sayotgan yarim oy",
        "firstQuarter": "Birinchi chorak",
        "waxingGibbous": "O‘sayotgan to‘lin oy",
        "full": "To‘lin oy",
        "waningGibbous": "Kichrayayotgan to‘lin oy",
        "lastQuarter": "Oxirgi chorak",
        "waningCrescent": "Kichrayayotgan yarim oy"
    }
    moon_phase = moon_phases.get(moon_phase_raw, "Noma'lum")

    def get_wind_arrow(deg):
        dirs = ["⬆️", "↗️", "➡️", "↘️", "⬇️", "↙️", "⬅️", "↖️"]
        idx = int((deg + 22.5) / 45) % 8
        return dirs[idx]

    wind_dir = get_wind_arrow(wind_dir_deg)

    # Vaqt va sana
    timezone = pytz.timezone('Asia/Samarkand')
    now = datetime.now(timezone)
    oylar = {
        "January": "yanvar",
        "February": "fevral",
        "March": "mart",
        "April": "aprel",
        "May": "may",
        "June": "iyun",
        "July": "iyul",
        "August": "avgust",
        "September": "sentyabr",
        "October": "oktyabr",
        "November": "noyabr",
        "December": "dekabr",
    }
    sana = f"{now.day}-{oylar[now.strftime('%B')]}"

    # Forecast API orqali quyosh chiqishi/botishi
    forecast_url = (
        f"https://api.tomorrow.io/v4/weather/forecast?"
        f"location={lat},{lon}&timesteps=1d&fields=sunriseTime,sunsetTime,temperatureMin,temperatureMax&apikey={API_KEY2}"
    )
    forecast_response = requests.get(forecast_url)

    if forecast_response.status_code == 200:
        forecast_values = forecast_response.json()["timelines"]["daily"][0]["values"]

        sunrise_utc = datetime.strptime(forecast_values["sunriseTime"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=pytz.utc)
        sunset_utc = datetime.strptime(forecast_values["sunsetTime"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=pytz.utc)

        samarkand_tz = pytz.timezone("Asia/Samarkand")
        sunrise_local = sunrise_utc.astimezone(samarkand_tz).strftime("%H:%M")
        sunset_local = sunset_utc.astimezone(samarkand_tz).strftime("%H:%M")

        temp_min = round(forecast_values.get("temperatureMin", temp_now - 2))
        temp_max = round(forecast_values.get("temperatureMax", temp_now + 2))
    else:
        sunrise_local = "Noma'lum"
        sunset_local = "Noma'lum"
        temp_min = temp_now - 2
        temp_max = temp_now + 2

    # Yakuniy matn
    text = (
        f"📆 Bugun, {sana}\n"
        f"📍 Siz yuborgan joy ob-havosi:\n"
        f"🌤 +{temp_max}°...+{temp_min}°\n\n"
        f"🌡 Hozir: +{temp_now}°\n"
        f"🤔 Sezilishi: +{feels_like}°\n"
        f"💧 Namlik: {humidity}%\n"
        f"🧭 Shamol: {wind_dir} {wind_speed} m/s\n"
        f"⚖️ Bosim: {pressure} mm sim. ust.\n\n"
        f"🌙 Oy: {moon_phase}\n"
        f"🌇 Quyosh chiqishi: {sunrise_local}\n"
        f"🌆 Quyosh botishi: {sunset_local}"
    )

    await message.answer(text)



