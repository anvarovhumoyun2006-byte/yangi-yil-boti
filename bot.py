
import os
import json
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters
)

# BOT SOZLAMALARI
BOT_TOKEN = os.getenv("BOT_TOKEN", "")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

# QO'SHIQLAR SAQLANADIGAN FAYL
MUSIC_FILE = "music.json"


def load_music():
    if os.path.exists(MUSIC_FILE):
        try:
            with open(MUSIC_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


def save_music(music):
    with open(MUSIC_FILE, "w", encoding="utf-8") as file:
        json.dump(music, file, ensure_ascii=False, indent=4)


music_list = load_music()


def is_admin(user_id):
    return user_id == ADMIN_ID


# BOSH MENYU
def main_menu():
    keyboard = [
        [
            InlineKeyboardButton("🎵 Qo‘shiqlar", callback_data="music"),
            InlineKeyboardButton("🎬 Kinolar", callback_data="movies")
        ],
        [
            InlineKeyboardButton("🎄 Yangi yil tabrigi", callback_data="greeting")
        ]
    ]
    return InlineKeyboardMarkup(keyboard)


# /START
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎄 Assalomu alaykum!\n\n"
        "Yangi yil 2027 bayram botiga xush kelibsiz!\n\n"
        "Bu yerda yangi yil qo‘shiqlarini tinglashingiz "
        "va kinolar haqida ma’lumot olishingiz mumkin.",
        reply_markup=main_menu()
    )


# QO'SHIQLAR RO'YXATI
async def show_music(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if not music_list:
        await query.message.reply_text(
            "🎵 Hozircha qo‘shiqlar joylanmagan.\n"
            "Tez orada yangi qo‘shiqlar qo‘shiladi!"
        )
        return

    keyboard = []

    for index, song in enumerate(music_list):
        keyboard.append([
            InlineKeyboardButton(
                f"🎵 {song['title']}",
                callback_data=f"song_{index}"
            )
        ])

    await query.message.reply_text(
        "🎶 Yangi yil qo‘shiqlaridan birini tanlang:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# TANLANGAN QO'SHIQNI YUBORISH
async def send_song(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    index = int(query.data.replace("song_", ""))

    if index < 0 or index >= len(music_list):
        await query.message.reply_text("Bu qo‘shiq topilmadi.")
        return

    song = music_list[index]

    await context.bot.send_audio(
        chat_id=query.message.chat_id,
        audio=song["file_id"],
        title=song["title"],
        caption=f"🎄 {song['title']}\nYangi yil 2027"
    )


# FAQAT ADMIN QO'SHIQ JOYLASHI MUMKIN
async def receive_music(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if not is_admin(user_id):
        await update.message.reply_text(
            "⛔ Kechirasiz, botga faqat admin qo‘shiq joylay oladi."
        )
        return

    audio = update.message.audio

    if not audio:
        return

    title = audio.title or update.message.caption or audio.file_name or "Yangi yil qo‘shig‘i"

    music_list.append({
        "title": title,
        "file_id": audio.file_id
    })

    save_music(music_list)

    await update.message.reply_text(
        f"✅ Qo‘shiq muvaffaqiyatli joylandi!\n\n"
        f"🎵 Nomi: {title}\n"
        f"📚 Jami qo‘shiqlar: {len(music_list)}"
    )


# ADMIN UCHUN QO'SHIQLAR RO'YXATI
async def admin_songs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.effective_user.id):
        await update.message.reply_text("⛔ Bu buyruq faqat admin uchun.")
        return

    if not music_list:
        await update.message.reply_text("Hozircha qo‘shiqlar yo‘q.")
        return

    text = "🎵 Joylangan qo‘shiqlar:\n\n"

    for index, song in enumerate(music_list, start=1):
        text += f"{index}. {song['title']}\n"

    text += "\nO‘chirish: /delete raqam\nMasalan: /delete 1"

    await update.message.reply_text(text)


# ADMIN QO'SHIQNI O'CHIRADI
async def delete_song(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.effective_user.id):
        await update.message.reply_text("⛔ Bu buyruq faqat admin uchun.")
        return

    if not context.args:
        await update.message.reply_text("Masalan: /delete 1")
        return

    try:
        index = int(context.args[0]) - 1

        if index < 0 or index >= len(music_list):
            raise ValueError

        removed = music_list.pop(index)
        save_music(music_list)

        await update.message.reply_text(
            f"🗑 {removed['title']} o‘chirildi."
        )

    except ValueError:
        await update.message.reply_text("❗ Raqamni to‘g‘ri kiriting.")


# KINOLAR
async def show_movies(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    keyboard = [
        [
            InlineKeyboardButton(
                "🎬 Uyda yolg‘iz — o‘zbek tilida qidirish",
                url="https://www.youtube.com/results?search_query=Uyda+yolg%27iz+uzbek+tilida"
            )
        ],
        [
            InlineKeyboardButton(
                "🎄 Klaus — o‘zbek tilida qidirish",
                url="https://www.youtube.com/results?search_query=Klaus+uzbek+tilida"
            )
        ]
    ]

    await query.message.reply_text(
        "🎬 YANGI YIL KINOLARI\n\n"
        "1. 🏠 Uyda yolg‘iz\n"
        "Kevin ismli bolaning kulgili sarguzashtlari.\n\n"
        "2. 🎅 Klaus\n"
        "Qorbobo haqidagi sehrli multfilm.\n\n"
        "Quyidagi tugmalar orqali o‘zbek tilidagi "
        "tomosha qilish manbalarini qidiring:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# TABRIK
async def show_greeting(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    await query.message.reply_text(
        "🎄 Yangi yil muborak bo‘lsin!\n\n"
        "Yangi yil sizga sog‘lik, baxt, omad, "
        "oilaviy xotirjamlik va ko‘plab quvonchlar olib kelsin! 🎁"
    )


# TUGMALAR
async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query

    if query.data == "music":
        await show_music(update, context)
    elif query.data.startswith("song_"):
        await send_song(update, context)
    elif query.data == "movies":
        await show_movies(update, context)
    elif query.data == "greeting":
        await show_greeting(update, context)


# /MUSIC BUYRUG'I
async def music_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not music_list:
        await update.message.reply_text("🎵 Hozircha qo‘shiqlar yo‘q.")
        return

    keyboard = [
        [InlineKeyboardButton(
            f"🎵 {song['title']}",
            callback_data=f"song_{index}"
        )]
        for index, song in enumerate(music_list)
    ]

    await update.message.reply_text(
        "🎶 Tinglash uchun qo‘shiqni tanlang:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# /MOVIES BUYRUG'I
async def movies_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton(
            "🏠 Uyda yolg‘iz",
            url="https://www.youtube.com/results?search_query=Uyda+yolg%27iz+uzbek+tilida"
        )],
        [InlineKeyboardButton(
            "🎄 Klaus",
            url="https://www.youtube.com/results?search_query=Klaus+uzbek+tilida"
        )]
    ]

    await update.message.reply_text(
        "🎬 Kinoni tanlang:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# BOTNI ISHGA TUSHIRISH
def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN sozlanmagan!")

    if ADMIN_ID == 0:
        raise RuntimeError("ADMIN_ID sozlanmagan!")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("music", music_command))
    app.add_handler(CommandHandler("movies", movies_command))
    app.add_handler(CommandHandler("songs", admin_songs))
    app.add_handler(CommandHandler("delete", delete_song))

    app.add_handler(CallbackQueryHandler(buttons))

    app.add_handler(MessageHandler(filters.AUDIO, receive_music))

    print("Yangi yil boti ishga tushdi!")
    app.run_polling()


if __name__ == "__main__":
    main()
