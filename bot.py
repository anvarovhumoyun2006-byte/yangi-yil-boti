
import os
import logging

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")

SITE = "https://anvarovhumoyun2006-byte.github.io/yangi-yil-boti"

SONGS = [
    ("🎄 Yangi yil qo‘shig‘i 1", "song1.mp3"),
    ("🎅 Yangi yil qo‘shig‘i 2", "song2.mp3"),
    ("❄️ Yangi yil qo‘shig‘i 3", "song3.mp3"),
]

MOVIES = [
    ("🏠 Uyda yolg‘iz", "https://www.youtube.com/results?search_query=Home+Alone+official+trailer"),
    ("🎅 Klaus", "https://www.youtube.com/results?search_query=Klaus+official+trailer"),
    ("💚 Grinch", "https://www.youtube.com/results?search_query=The+Grinch+official+trailer"),
]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎵 Qo‘shiqlar", callback_data="songs")],
        [InlineKeyboardButton("🎬 Kinolar", callback_data="movies")],
        [InlineKeyboardButton("🌐 Yangi yil saytimiz", url=SITE)]
    ]

    await update.message.reply_text(
        "🎄 Assalomu alaykum!\n\n"
        "Yangi yil 2027 botiga xush kelibsiz!\n"
        "Kerakli bo‘limni tanlang:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "songs":
        keyboard = []

        for index, (name, filename) in enumerate(SONGS):
            keyboard.append([
                InlineKeyboardButton(
                    name,
                    callback_data=f"song_{index}"
                )
            ])

        keyboard.append([
            InlineKeyboardButton("⬅️ Orqaga", callback_data="home")
        ])

        await query.edit_message_text(
            "🎵 Yangi yil qo‘shiqlaridan birini tanlang:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif query.data == "movies":
        keyboard = []

        for name, link in MOVIES:
            keyboard.append([
                InlineKeyboardButton(name, url=link)
            ])

        keyboard.append([
            InlineKeyboardButton("⬅️ Orqaga", callback_data="home")
        ])

        await query.edit_message_text(
            "🎬 Kinoni tanlang. Treyler havolasi ochiladi:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif query.data.startswith("song_"):
        index = int(query.data.split("_")[1])

        if index < 0 or index >= len(SONGS):
            await query.message.reply_text("Qo‘shiq topilmadi.")
            return

        name, filename = SONGS[index]
        audio_url = f"{SITE}/music/{filename}"

        await query.message.reply_text(
            f"🎵 {name}\nQo‘shiq yuborilmoqda..."
        )

        try:
            await context.bot.send_audio(
                chat_id=query.message.chat_id,
                audio=audio_url,
                title=name,
                performer="Yangi yil 2027"
            )
        except Exception:
            await query.message.reply_text(
                "Qo‘shiq yuborilmadi. MP3 fayl GitHub'da borligini tekshiring."
            )

    elif query.data == "home":
        keyboard = [
            [InlineKeyboardButton("🎵 Qo‘shiqlar", callback_data="songs")],
            [InlineKeyboardButton("🎬 Kinolar", callback_data="movies")],
            [InlineKeyboardButton("🌐 Saytimiz", url=SITE)]
        ]

        await query.edit_message_text(
            "🎄 Bosh menyu. Bo‘limni tanlang:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎄 Yangi yil 2027 bot\n\n"
        "/start — Bosh menyu\n"
        "/help — Yordam"
    )


def main():
    if not TOKEN:
        raise RuntimeError(
            "BOT_TOKEN topilmadi. Hosting sozlamalariga BOT_TOKEN kiriting."
        )

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(buttons))

    print("Yangi yil boti ishga tushdi!")

    app.run_polling()


if __name__ == "__main__":
    main()
