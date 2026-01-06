import os
import telebot
from telebot import types

# ------------------ SOZLAMALAR ------------------
BOT_TOKEN = os.getenv("BOT_TOKEN")  # TOKEN .env yoki platformadan olinadi
CHANNEL_USERNAME = "@garant_packages"  # @ bilan

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN topilmadi! Environment variable tekshiring.")

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")

# ------------------ /start ------------------
@bot.message_handler(commands=["start"])
def start(message):
    markup = types.InlineKeyboardMarkup()

    btn_channel = types.InlineKeyboardButton(
        "📢 Kanalga obuna bo‘lish",
        url=f"https://t.me/{CHANNEL_USERNAME[1:]}"
    )
    btn_check = types.InlineKeyboardButton(
        "✅ OBUNA BO‘LDIM",
        callback_data="check_sub"
    )

    markup.add(btn_channel)
    markup.add(btn_check)

    bot.send_message(
        message.chat.id,
        "👋 <b>Garant Packages</b> botiga xush kelibsiz!\n\n"
        "👉 Botdan foydalanish uchun kanalga obuna bo‘ling:",
        reply_markup=markup
    )

# ------------------ OBUNANI TEKSHIRISH ------------------
@bot.callback_query_handler(func=lambda call: call.data == "check_sub")
def check_subscription(call):
    try:
        member = bot.get_chat_member(CHANNEL_USERNAME, call.from_user.id)

        if member.status in ("member", "administrator", "creator"):
            show_main_menu(call.message)
            bot.answer_callback_query(call.id, "✅ Obuna tasdiqlandi!")
        else:
            bot.answer_callback_query(
                call.id,
                "🚫 Avval kanalga obuna bo‘ling!",
                show_alert=True
            )

    except Exception:
        bot.answer_callback_query(
            call.id,
            "❌ Xatolik! Kanal username yoki bot huquqlarini tekshiring.",
            show_alert=True
        )

# ------------------ ASOSIY MENYU ------------------
def show_main_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    markup.add(
        types.KeyboardButton("📦 Paket buyurtma berish"),
        types.KeyboardButton("📊 Buxgalteriya bilan bog‘lanish")
    )
    markup.add(
        types.KeyboardButton("🛠 Dasturlash tillarini o‘rganish")
    )

    bot.send_message(
        message.chat.id,
        "🎉 <b>Tabriklaymiz!</b>\nQuyidagilardan birini tanlang:",
        reply_markup=markup
    )

# ------------------ PAKET BUYURTMA ------------------
@bot.message_handler(func=lambda m: m.text == "📦 Paket buyurtma berish")
def paket_buyurtma(message):
    markup = types.InlineKeyboardMarkup()

    managers = [
        ("👨‍💼 Menedjer 1", "https://t.me/Khaitov"),
        ("😎 Menedjer 2", "https://t.me/khaitoff707"),
        ("🧑‍💼 Menedjer 3", "https://t.me/Originalzipp"),
        ("👨‍💼 Menedjer 4", "https://t.me/Packbox_garant"),
    ]

    for name, link in managers:
        markup.add(types.InlineKeyboardButton(name, url=link))

    bot.send_message(
        message.chat.id,
        "📞 Quyidagi menedjerlardan birini tanlang:",
        reply_markup=markup
    )

# ------------------ BUXGALTERIYA ------------------
@bot.message_handler(func=lambda m: m.text == "📊 Buxgalteriya bilan bog‘lanish")
def buxgalteriya(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton(
            "📞 Buxgalterga yozish",
            url="https://t.me/garant_package"
        )
    )

    bot.send_message(
        message.chat.id,
        "📊 Buxgalteriya bo‘limi:",
        reply_markup=markup
    )

# ------------------ DASTURLASH TILLARI ------------------
@bot.message_handler(func=lambda m: m.text == "🛠 Dasturlash tillarini o‘rganish")
def tillar(message):
    markup = types.InlineKeyboardMarkup()

    channels = [
        ("HTML", "https://t.me/powered_by_python/195"),
        ("CSS", "https://t.me/powered_by_python/226"),
        ("JavaScript", "https://t.me/powered_by_python/289"),
        ("Bootstrap", "https://t.me/powered_by_python/319"),
        ("React", "https://t.me/powered_by_python/378"),
        ("jQuery", "https://t.me/powered_by_python/438"),
        ("Angular", "https://t.me/powered_by_python/441"),
        ("Python", "https://t.me/powered_by_python/7"),
        ("PHP", "https://t.me/powered_by_python/32"),
        ("Java", "https://t.me/powered_by_python/94"),
        ("Django", "https://t.me/powered_by_python/127"),
        ("MySQL", "https://t.me/powered_by_python/187"),
    ]

    for name, link in channels:
        markup.add(types.InlineKeyboardButton(name, url=link))

    bot.send_message(
        message.chat.id,
        "📚 Quyidagi tillar bo‘yicha kanallar:",
        reply_markup=markup
    )

# ------------------ BOTNI ISHGA TUSHIRISH ------------------
print("Bot ishga tushdi...")
bot.infinity_polling(skip_pending=True)