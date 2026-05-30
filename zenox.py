from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import phonenumbers
from phonenumbers import carrier, geocoder

BOT_TOKEN = "8692712034:AAHKRLSvI9ztLBlFhk4ZTsIni0Gv1BrEXOA"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📱 Number bhejo with country code.\nExample: +919876543210"
    )

async def check_number(update: Update, context: ContextTypes.DEFAULT_TYPE):
    number = update.message.text

    try:
        parsed = phonenumbers.parse(number)

        valid = phonenumbers.is_valid_number(parsed)
        country = geocoder.description_for_number(parsed, "en")
        sim = carrier.name_for_number(parsed, "en")

        result = f"""
📞 Number: {number}
✅ Valid: {valid}
🌍 Country/Region: {country}
📡 Carrier: {sim}
"""

        await update.message.reply_text(result)

    except:
        await update.message.reply_text("❌ Invalid number format!")

app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_number))

app.run_polling()