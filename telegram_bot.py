# Telegram Interface Layer (Container Ready)

import os
from telegram.ext import ApplicationBuilder, MessageHandler, filters
from brain import swarm

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN environment variable not set.")

async def handle_message(update, context):
    user_text = update.message.text

    result = swarm.think(user_text)

    await update.message.reply_text(str(result))

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

app.run_polling()
