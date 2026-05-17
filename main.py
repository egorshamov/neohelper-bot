import os
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TELEGRAM_TOKEN = os.getenv("8536007807:AAFAH8nVGv2BJN2UBYVx-Zz1cbsc6vY6EnM")
GEMINI_API_KEY = os.getenv("AIzaSyBBLiVSK2rxdimCzcI4J--CWfddDH8yk4c")

# 🧠 функция AI
def ask_gemini(text):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"

    data = {
        "contents": [
            {
                "parts": [{"text": text}]
            }
        ]
    }

    response = requests.post(url, json=data)
    result = response.json()

    try:
        return result["candidates"][0]["content"]["parts"][0]["text"]
    except:
        return "⚠️ ошибка AI"

# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚡ NeoHelper AI\n\n"
        "Я умный помощник:\n"
        "• идеи 💡\n"
        "• учеба 📚\n"
        "• тексты ✍️\n"
        "• ответы 🤖\n\n"
        "просто напиши сообщение"
    )

# сообщения
async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    answer = ask_gemini(user_text)

    await update.message.reply_text(answer)


app = Application.builder().token(TELEGRAM_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))

app.run_polling()