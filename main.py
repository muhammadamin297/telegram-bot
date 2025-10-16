import requests
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
import asyncio
import os
from dotenv import load_dotenv

# 🔹 TOKEN yuklash
load_dotenv()
TOKEN = "8104033761:AAF1tzBkCjiR-uJd9zYRWfRmt37I5AgzD3o"
bot = Bot(token=TOKEN)
dp = Dispatcher()

# 🕌 Namoz vaqtlarini olish funksiyasi
def get_prayer_times(city):
    url = f"https://api.aladhan.com/v1/timingsByCity?city={city}&country=Uzbekistan&method=2"
    r = requests.get(url)
    data = r.json()
    if data["code"] != 200:
        return None
    timings = data["data"]["timings"]
    result = (
        f"🕌 *{city.title()}* uchun namoz vaqtlari:\n\n"
        f"🌅 Bomdod: {timings['Fajr']}\n"
        f"☀️ Quyosh: {timings['Sunrise']}\n"
        f"🏙 Peshin: {timings['Dhuhr']}\n"
        f"🌇 Asr: {timings['Asr']}\n"
        f"🌆 Shom: {timings['Maghrib']}\n"
        f"🌙 Xufton: {timings['Isha']}"
    )
    return result


# 🇺🇿 Viloyatlar va tumanlar ro‘yxati
TUMANLAR = {
    "Toshkent": [
        "Bektemir", "Chilonzor", "Mirzo Ulug‘bek", "Mirobod", "Olmazor",
        "Sergeli", "Shayxontohur", "Uchtepa", "Yakkasaroy", "Yashnobod", "Yunusobod", "Yangihayot"
    ],
    "Andijon": [
        "Andijon", "Asaka", "Baliqchi", "Bo‘z", "Buloqboshi", "Izboskan",
        "Jalaquduq", "Marhamat", "Oltinko‘l", "Paxtaobod", "Qo‘rg‘ontepa",
        "Shahrixon", "Ulug‘nor", "Xo‘jaobod"
    ],
    "Buxoro": [
        "Buxoro", "G‘ijduvon", "Jondor", "Kogon", "Olot", "Peshku",
        "Qorako‘l", "Qorovulbozor", "Romitan", "Shofirkon", "Vobkent"
    ],
    "Farg‘ona": [
        "Farg‘ona", "Beshariq", "Bog‘dod", "Buvayda", "Dang‘ara",
        "Furqat", "Oltiariq", "Qo‘qon", "Quva", "Rishton", "So‘x",
        "Toshloq", "Uchko‘prik", "Yozyovon"
    ],
    "Jizzax": [
        "Jizzax", "Arnasoy", "Baxmal", "Do‘stlik", "Forish", "G‘allaorol",
        "Mirzacho‘l", "Paxtakor", "Yangiobod", "Zomin", "Zafarobod", "Zarbdor"
    ],
    "Namangan": [
        "Namangan", "Chortoq", "Chust", "Kosonsoy", "Mingbuloq",
        "Norin", "Pop", "To‘raqo‘rg‘on", "Uchqo‘rg‘on", "Yangiqo‘rg‘on"
    ],
    "Navoiy": [
        "Navoiy", "Konimex", "Karmana", "Navbahor", "Nurota", "Qiziltepa",
        "Tomdi", "Uchquduq", "Xatirchi"
    ],
    "Qashqadaryo": [
        "Qarshi", "Chiroqchi", "Dehqonobod", "G‘uzor", "Kasbi",
        "Kitob", "Koson", "Mirishkor", "Muborak", "Nishon",
        "Shahrisabz", "Yakkabog‘"
    ],
    "Samarqand": [
        "Samarqand", "Bulung‘ur", "Ishtixon", "Jomboy", "Kattaqo‘rg‘on",
        "Narpay", "Nurobod", "Oqdaryo", "Paxtachi", "Payariq",
        "Pastdarg‘om", "Tayloq", "Urgut"
    ],
    "Sirdaryo": [
        "Guliston", "Baxt", "Boyovut", "Hovos", "Mirzaobod",
        "Sardoba", "Sayxunobod", "Sirdaryo", "Yangiyer"
    ],
    "Surxondaryo": [
        "Termiz", "Angor", "Bandixon", "Boysun", "Denov", "Jarqo‘rg‘on",
        "Qiziriq", "Qumqo‘rg‘on", "Muzrabot", "Oltinsoy", "Sariosiyo",
        "Sherobod", "Sho‘rchi"
    ],
    "Xorazm": [
        "Urganch", "Bog‘ot", "Gurlan", "Hazorasp", "Xiva", "Shovot",
        "Yangiariq", "Yangibozor", "Qo‘shko‘pir"
    ],
    "Toshkent viloyati": [
        "Bekobod", "Bo‘stonliq", "Bo‘ka", "Chinoz", "Ohangaron", "Oqqo‘rg‘on",
        "Parkent", "Piskent", "Quyichirchiq", "Yangiyo‘l", "Yuqorichirchiq", "Zangiota", "Toshkent tumani"
    ]
}

# 🎛 Tugmalar yasash
def viloyatlar_keyboard():
    buttons = [KeyboardButton(text=v) for v in TUMANLAR.keys()]
    keyboard = ReplyKeyboardMarkup(
        keyboard=[buttons[i:i+3] for i in range(0, len(buttons), 3)],
        resize_keyboard=True
    )
    return keyboard


def tumanlar_keyboard(viloyat):
    tumanlar = TUMANLAR.get(viloyat, [])
    buttons = [KeyboardButton(text=t) for t in tumanlar]
    keyboard = ReplyKeyboardMarkup(
        keyboard=[buttons[i:i+3] for i in range(0, len(buttons), 3)] + [[KeyboardButton(text="⬅️ Orqaga")]],
        resize_keyboard=True
    )
    return keyboard


# 🔹 /start komandasi
@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Assalomu alaykum! 🌙\n🇺🇿 Iltimos, viloyatingizni tanlang:",
        reply_markup=viloyatlar_keyboard()
    )


# 🔹 Asosiy handler
@dp.message()
async def handler(message: Message):
    text = message.text.strip()

    # 🔙 Orqaga bosilganda
    if text == "⬅️ Orqaga":
        await message.answer("Viloyatingizni tanlang:", reply_markup=viloyatlar_keyboard())
        return

    # Agar viloyat tanlansa
    if text in TUMANLAR:
        await message.answer(f"🗺 Endi *{text}* viloyatidagi tumanlardan birini tanlang:",
                             reply_markup=tumanlar_keyboard(text), parse_mode="Markdown")
        return

    # Agar tuman tanlansa
    for viloyat, tumanlar in TUMANLAR.items():
        if text in tumanlar:
            data = get_prayer_times(text)
            if data:
                await message.answer(data, parse_mode="Markdown")
            else:
                await message.answer("⚠️ Ma’lumot topilmadi.")
            return

    # Noto‘g‘ri yozilgan bo‘lsa
    await message.answer("❌ Iltimos, pastdagi tugmalardan foydalaning.")


# 🔹 Botni ishga tushirish
async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
