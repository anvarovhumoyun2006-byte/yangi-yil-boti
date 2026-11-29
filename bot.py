
import os
import json
import logging
from pathlib import Path

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)

# FadeHost tokenni avtomatik beradi
TOKEN = os.getenv("BOT_TOKEN") or os.getenv("TELEGRAM_BOT_TOKEN")

# Sizning Telegram ID raqamingiz
ADMIN_ID = 9133437916

# Qo'shiqlar doimiy saqlanadigan joy
DATA_DIR = Path("/data")
DATA_DIR.mkdir(parents=True, exist_ok=True)
SONGS_FILE = DATA_DIR / "songs.json"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def load_songs():
    if SONGS_FILE.exists():
        try:
            return json.loads(SONGS_FILE.read_text(encoding="utf-8"))
        except Exception:
            logging.exception("Qo'shiqlar ro'yxatini o'qib bo'lmadi")
    return []

def save_songs(songs):
    SONGS_FILE.write_text(
        json.dumps(songs, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎵 Yangi yil musiqa botiga xush kelibsiz!\n\n"
        "🎧 Qo'shiqlarni tinglash: /songs\n"
        "ℹ️ Yordam: /help\n\n"
        "Yangi qo'shiqlar tez-tez qo'shib boriladi!"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎵 Bot buyruqlari:\n"
        "/start — botni boshlash\n"
        "/songs — qo'shiqlar ro'yxati\n"
        "/help — yordam\n\n"
        "Faqat administrator yangi qo'shiq yuklay oladi."
    )

async def upload_audio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if user_id != ADMIN_ID:
        await update.message.reply_text(
            "Kechirasiz, qo'shiqni faqat administrator yuklay oladi."
        )
        return

    audio = update.message.audio

    if not audio:
        return

    songs = load_songs()
    title = audio.title or audio.file_name or "Nomsiz qo'shiq"

    songs.append({
        "title": title,
        "file_id": audio.file_id
    })

    save_songs(songs)

    await update.message.reply_text(
        f"✅ «{title}» qo'shig'i saqlandi!\n"
        "Endi /songs orqali tinglash mumkin."
    )

async def songs_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    songs = load_songs()

    if not songs:
        await update.message.reply_text(
            "Hozircha qo'shiqlar yo'q. Tez orada qo'shiladi! 🎵"
        )
        return

    keyboard = []

    for index, song in enumerate(songs):
        keyboard.append([
            InlineKeyboardButton(
                f"🎵 {song['title']}",
                callback_data=f"play_{index}"
            )
        ])

    await update.message.reply_text(
        "🎧 Tinglash uchun qo'shiqni tanlang:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def play_song(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    try:
        index = int(query.data.split("_")[1])
        songs = load_songs()
        song = songs[index]

        await query.message.reply_audio(
            audio=song["file_id"],
            title=song["title"]
        )
    except (ValueError, IndexError, KeyError):
        await query.message.reply_text(
            "Bu qo'shiq topilmadi. /songs ni qayta bosing."
        )

async def error_handler(update, context):
    logging.exception("Bot xatoligi:", exc_info=context.error)

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN topilmadi. FadeHost sozlamalarini tekshiring.")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("songs", songs_command))
    app.add_handler(
        MessageHandler(filters.AUDIO, upload_audio)
    )
    app.add_handler(CallbackQueryHandler(play_song, pattern=r"^play_\d+$"))
    app.add_error_handler(error_handler)

    logging.info("Yangi yil musiqa boti ishga tushdi!")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()

