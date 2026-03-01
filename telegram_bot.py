# Telegram Interface Layer

from brain import brain
from telegram.ext import ApplicationBuilder, MessageHandler, filters

TOKEN = "8664349016:AAEvYhsV63poHD_u9WSLuiJgQfnBiU8xumo
"


async def handle_message(update, context):

    user_text = update.message.text

    result = brain.think(user_text)

    await update.message.reply_text(str(result))


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT, handle_message))

app.run_polling()
