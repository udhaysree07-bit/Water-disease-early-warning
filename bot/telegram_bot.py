import os
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

API_URL = "http://127.0.0.1:8000/predict"
FIELDS = ["temperature", "dissolved_oxygen", "ph", "conductivity"]
HELP = (
    "Send 4 readings in this order:\n"
    "temperature (°C), dissolved oxygen (mg/L), pH, conductivity (µmho/cm)\n\n"
    "Example:\n/check 26 5.6 7.5 789"
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hi! I estimate how likely a water body is to be classed Poor or Very Poor.\n\n" + HELP
    )


async def check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = " ".join(context.args).replace(",", " ")
    try:
        values = [float(v) for v in text.split()]
    except ValueError:
        await update.message.reply_text("Please send numbers only.\n\n" + HELP)
        return
    if len(values) != 4:
        await update.message.reply_text("I need exactly 4 values.\n\n" + HELP)
        return

    try:
        response = requests.post(API_URL, json=dict(zip(FIELDS, values)), timeout=10)
    except requests.RequestException:
        await update.message.reply_text("Sorry, I could not reach the model. Try again later.")
        return
    if response.status_code == 422:
        await update.message.reply_text("One of the values is not physically possible.\n\n" + HELP)
        return
    if not response.ok:
        await update.message.reply_text("The model returned an error. Try again later.")
        return

    result = response.json()
    message = (
        f"Risk level: {result['risk_level']}\n"
        f"Risk probability: {result['risk_probability']}\n"
    )
    if result["risk_level"] == "High":
                message = "WARNING: High risk level. Readings like these are often seen at stations classed Poor or Very Poor.\n\n" + message
    for warning in result["warnings"]:
        message += f"Note: {warning}\n"
    message += result["note"]
    await update.message.reply_text(message)


def main():
    token = os.environ["TELEGRAM_TOKEN"]
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("check", check))
    app.run_polling()


if __name__ == "__main__":
    main()