# https://kombat-two.vercel.app/
# 8533566206:AAEqHN_WhhRzDwRW33an8tV1KaWEkhzO11Q

import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types import KeyboardButton, WebAppInfo

# 1. Bot sozlamalari
TOKEN = "8533566206:AAEqHN_WhhRzDwRW33an8tV1KaWEkhzO11Q"  # Tokenni xavfsiz saqlang!
bot = Bot(token=TOKEN)
dp = Dispatcher()

# 2. Tugmalar funksiyasi (Yaxshilangan variant)
def home_buttons():
    builder = ReplyKeyboardBuilder()
    
    # Asosiy tugma - Web App (Homster sayti)
    builder.add(KeyboardButton(
        text="🏠 Homster Saytiga o'tish", 
        web_app=WebAppInfo(url="https://kombat-two.vercel.app/") # Sayt manzilingizni tekshiring
    ))
    
    # Qo'shimcha tugmalar
    builder.add(KeyboardButton(text="📞 Biz bilan aloqa"))
    builder.add(KeyboardButton(text="ℹ️ Bot haqida"))
    
    # Tugmalarni tartiblash (1-qatorda Web App, keyingilar 2 tadan)
    builder.adjust(1, 2)
    return builder.as_markup(resize_keyboard=True)

# 3. /start buyrug'i uchun handler
@dp.message(CommandStart())
async def start_handler(message: types.Message):
    await message.answer(
        f"Salom, {message.from_user.full_name}!\n"
        "**Homster** botiga xush kelibsiz. Quyidagi tugma orqali saytimizdan foydalanishingiz mumkin:",
        reply_markup=home_buttons(),
        parse_mode="Markdown"
    )

# 4. Oddiy matnli xabarlar uchun (Masalan: Aloqa tugmasi)
@dp.message(F.text == "📞 Biz bilan aloqa")
async def contact_info(message: types.Message):
    await message.answer("Biz bilan bog'lanish uchun: @admin_username")

# 5. Botni ishga tushirish
async def main():
    logging.basicConfig(level=logging.INFO)
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot to'xtatildi")