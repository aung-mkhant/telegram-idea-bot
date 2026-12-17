from telegram import Update
from telegram.ext import Application, CommandHandler,MessageHandler, filters
from .commands import start, help_command, echo, idea, ideas
from .utils import TOKEN
from .db import pg_connect


def main() -> None:
    application = Application.builder().token(TOKEN).build()
    pg_connect()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("idea", idea))
    application.add_handler(CommandHandler("ideas", ideas))
    # on non command i.e message - echo the message on Telegram
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    application.run_polling(allowed_updates=Update.ALL_TYPES)