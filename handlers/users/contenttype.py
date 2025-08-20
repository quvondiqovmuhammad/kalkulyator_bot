from loader import dp
from aiogram import types



# Foydalanuvchi  rasm yuborganda chiquvchi handler
@dp.message_handler(content_types=types.ContentTypes.PHOTO)
async def select_photo(msg:types.Message):
    await msg.answer("Bu botga rasm yuborish taqiqlanadi ❗❗❗")

# Foydalanuvchi  video yuborganda chiquvchi handler
@dp .message_handler(content_types=types.ContentTypes.VIDEO)
async def select_video(msg:types.Message):
    await msg.answer("Bu botga video yuborish taqiqlanadi ❗❗❗")

# Foydalanuvchi  stiker yuborganda chiquvchi handler
@dp .message_handler(content_types=types.ContentTypes.STICKER)
async def select_stiker(msg:types.Message):
    await msg.answer("Bu botga stiker yuborish taqiqlanadi ❗❗❗")

# Foydalanuvchi  dokument yuborganda chiquvchi handler
@dp .message_handler(content_types=types.ContentTypes.DOCUMENT)
async def select_dokument(msg:types.Message):
    await msg.reply("Bu botga hujjat yuborish taqiqlanadi ❗❗❗")

# Foydalanuvchi  audio yuborganda chiquvchi handler
@dp .message_handler(content_types=types.ContentTypes.AUDIO)
async def select_audio(msg:types.Message):
    await msg.reply("Bu botga audio yuborish taqiqlanadi ❗❗❗")

# Foydalanuvchi  stiker yuborganda chiquvchi handler
@dp .message_handler(content_types=types.ContentTypes.VOICE)
async def select_voise(msg:types.Message):
    await msg.reply("Bu botga ovozli xabar yuborish taqiqlanadi ❗❗❗")