
import os
from datetime import datetime, timezone, timedelta
from pathlib import Path

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")
UZB = timezone(timedelta(hours=5))

def main_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⏳ Yangi yil taymeri", callback_data="timer")],
        [InlineKeyboardButton("🎵 Musiqalar", callback_data="music")],
        [InlineKeyboardButton("🏠 Uyda yolg‘iz", callback_data="home")],
        [InlineKeyboardButton("🎅 Klaus", callback_data="klaus")],
        [InlineKeyboardButton("🚂 Shimoliy ekspress", callback_data="express")]
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎄✨ YANGI YIL OLAMIGA XUSH KELIBSIZ! ✨🎄\n\n"
        "❄️ Qorli tunlar, sehrli filmlar va yoqimli musiqalar!\n"
        "Quyidagi bo‘limlardan birini tanlang:",
        reply_markup=main_menu()
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "timer":
        now = datetime.now(UZB)
        target = datetime(2027, 1, 1, 0, 0, 0, tzinfo=UZB)
        left = target - now

        if left.total_seconds() <= 0:
            message = "🎉 YANGI YIL KELDI! 2027 MUBORAK!"
        else:
            days = left.days
            hours, remainder = divmod(left.seconds, 3600)
            minutes, seconds = divmod(remainder, 60)
            message = (
                "⏳ 2027-YILGACHA QOLGAN VAQT:\n\n"
                f"🎄 {days} kun\n"
                f"🕒 {hours} soat\n"
                f"⏰ {minutes} minut\n"
                f"⌛ {seconds} sekund"
            )

        await query.edit_message_text(
            message,
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔄 Yangilash", callback_data="timer")],
                [InlineKeyboardButton("🏠 Bosh menyu", callback_data="back")]
            ])
        )

    elif query.data == "music":
        await query.edit_message_text(
            "🎵 YANGI YIL MUSIQALARI\n\n"
            "Quyidagi musiqalardan birini tanlang:",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🏠 Uyda yolg‘iz musiqasi", callback_data="song_home")],
                [InlineKeyboardButton("🎅 Klaus musiqasi", callback_data="song_klaus")],
                [InlineKeyboardButton("🚂 Shimoliy ekspress musiqasi", callback_data="song_express")],
                [InlineKeyboardButton("⬅️ Orqaga", callback_data="back")]
            ])
        )

    elif query.data in ("home", "klaus", "express"):
        films = {
            "home": ("🏠 UYDA YOLG‘IZ", "Home Alone"),
            "klaus": ("🎅 KLAUS", "Klaus"),
            "express": ("🚂 SHIMOLIY EKSPRESS", "The Polar Express")
        }
        title, search = films[query.data]
        await query.edit_message_text(
            f"{title}\n\n🎬 Film treylerini ko‘rish uchun tugmani bosing.",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton(
                    "▶️ Treylerini ko‘rish",
                    url="https://www.youtube.com/results?search_query=" +
                        search.replace(" ", "+") + "+trailer"
                )],
                [InlineKeyboardButton("🎵 Musiqalar", callback_data="music")],
                [InlineKeyboardButton("⬅️ Bosh menyu", callback_data="back")]
            ])
        )

    elif query.data.startswith("song_"):
        songs = {
            "song_home": "uyda_yolgiz.mp3",
            "song_klaus": "klaus.mp3",
            "song_express": "shimoliy_ekspress.mp3"
        }
        filename = songs[query.data]
        path = Path("music") / filename

        if path.exists():
            await query.message.reply_audio(
                audio=str(path),
                caption="🎄 Yoqimli tinglash!"
            )
        else:
            await query.answer(
                f"{filename} fayli hali music papkasiga joylanmagan.",
                show_alert=True
            )

    elif query.data == "back":
        await query.edit_message_text(
            "🎄 Bosh menyu. Kerakli bo‘limni tanlang:",
            reply_markup=main_menu()
        )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN sozlanmagan!")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.run_polling()

if __name__ == "__main__":
    main()
