import os
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

API_URL = "http://127.0.0.1:8000/predict"
FIELDS = [
    "ph", "Hardness", "Solids", "Chloramines", "Sulfate",
    "Conductivity", "Organic_carbon", "Trihalomethanes", "Turbidity",
]
HELP = (
    "Send 9 water values in this order:\n"
    "ph, Hardness, Solids, Chloramines, Sulfate, Conductivity, "
    "Organic_carbon, Trihalomethanes, Turbidity\n\n"
    "Example:\n/check 7.0 196 20000 7.1 333 420 14 66 4.0"
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hi! I give a water safety estimate.\n\n" + HELP)


async def check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = " ".join(context.args).replace(",", " ")
    try:
        values = [float(v) for v in text.split()]
    except ValueError:
        await update.message.reply_text("Please send numbers only.\n\n" + HELP)
        return
    if len(values) != 9:
        await update.message.reply_text("I need exactly 9 values.\n\n" + HELP)
        return

    payload = dict(zip(FIELDS, values))
    try:
        response = requests.post(API_URL, json=payload, timeout=10)
        response.raise_for_status()
        result = response.json()
    except Exception:
        await update.message.reply_text("Sorry, I could not reach the model. Try again later.")
        return

    await update.message.reply_text(
        f"Risk level: {result['risk_level']}\n"
        f"Risk probability: {result['risk_probability']}\n"
        f"{result['note']}"
    )

def main():
    token = os.environ["TELEGRAM_TOKEN"]
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("check", check))
    app.run_polling()


if __name__ == "__main__":
    main()
