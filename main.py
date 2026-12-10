
import os
import requests
from flask import Flask, request

app = Flask(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN")
WEBHOOK_SECRET = os.environ.get("WEBHOOK_SECRET")

TELEGRAM_API = f"https://api.telegram.org/bot{BOT_TOKEN}"

def send_message(chat_id, text):
    if not BOT_TOKEN:
        return
    requests.post(
        f"{TELEGRAM_API}/sendMessage",
        json={"chat_id": chat_id, "text": text},
        timeout=15
    )

@app.route("/", methods=["GET"])
def home():
    return "GOLDEN HEARTS is running ❤️", 200

@app.route("/webhook", methods=["POST"])
def webhook():
    if request.headers.get("X-Telegram-Bot-Api-Secret-Token") != WEBHOOK_SECRET:
        return "Unauthorized", 403

    update = request.get_json(silent=True) or {}
    message = update.get("message", {})
    chat = message.get("chat", {})
    chat_id = chat.get("id")
    text = message.get("text", "")

    if not chat_id:
        return "OK", 200

    if text == "/start":
        send_message(
            chat_id,
            "❤️ Welcome to GOLDEN HEARTS!\n"
            "Find Friends. Share Love. Connect Hearts.\n\n"
            "Our friendship community is built on respect and safety.\n\n"
            "Use /help to see available commands."
        )
    elif text == "/help":
        send_message(
            chat_id,
            "❤️ GOLDEN HEARTS HELP\n\n"
            "/start - Start the bot\n"
            "/profile - Your profile\n"
            "/findfriend - Find a friend\n"
            "/next - Next friend\n"
            "/stop - Stop chatting\n"
            "/help - Help"
        )

    return "OK", 200
