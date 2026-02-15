from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CallbackQueryHandler, CommandHandler, ContextTypes
import asyncio
import os

TOKEN = os.environ.get("BOT_TOKEN")  # Render передаст токен

PDF_PATH = "AI_Guide.pdf"  # PDF лежит в папке бота

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "get_guide":
        with open(PDF_PATH, "rb") as f:
            await query.message.reply_document(
                document=f, filename="AI_Guide.pdf",
                caption="📘 Вот твой гайд по 5 бесплатным нейросетям!"
            )
    elif query.data == "faq":
        await query.edit_message_text(
            "❓ FAQ:\n"
            "1. Как использовать AI?\nПросто открой гайд и пробуй одну нейросеть за раз.\n\n"
            "2. Бесплатные инструменты?\nВсе 5 нейросетей из гайда имеют бесплатные версии.\n\n"
            "3. Где брать шаблоны для соцсетей?\nTensor.art — фото, CapCut — видео, ChatGPT — текст."
        )
    elif query.data == "socials":
        await query.edit_message_text(
            "🌐 Мои соцсети:\n"
            "[Instagram](https://www.instagram.com/viktoria.ai.life?igsh=MTliOHJzaWxqOWNsOQ)\n"
            "[YouTube](https://www.youtube.com/@%D1%84%D1%80%D0%B8%D0%BB%D0%B0%D0%BD%D1%81-%D0%90%D0%98)\n"
            "[VK](https://vk.com/frilans0101)\n"
            "[Telegram канал](https://web.telegram.org/k/#@ai_freelance_startgo)"
        )
    elif query.data == "contacts":
        await query.edit_message_text(
            "📩 Контакты:\n"
            "Email: Sverdlova19901612@mail.ru\n"
            "Telegram: @ai_freelance_startgo\n"
            "Имя канала: Viktoria | изучаю AI | Фриланс с помощью AI"
        )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📘 Получить AI гайд", callback_data="get_guide")],
        [InlineKeyboardButton("❓ FAQ", callback_data="faq")],
        [InlineKeyboardButton("🌐 Соцсети", callback_data="socials")],
        [InlineKeyboardButton("📩 Контакты", callback_data="contacts")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Привет! Я Виктория 🤖\nНажми кнопку ниже, чтобы выбрать действие:",
        reply_markup=reply_markup
    )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CallbackQueryHandler(button_handler))
app.add_handler(CommandHandler("start", start))

if __name__ == "__main__":
    print("Бот ViktoriaSS_AI_bot запущен с кнопками, FAQ, соцсетями и прямым PDF...")
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(app.run_polling())
