from telegram import Update 
from telegram.ext import ContextTypes
from .services import save_item, get_items, format_ideas

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Welcome to Brainstorming bot. Add your ideas using the command /idea")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Usage")

async def idea(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.effective_user:
        return
    chat_id = update.message.chat_id
    user_id = update.effective_user.id
    content = " ".join(context.args).strip() if context.args else ""
    if not content:
        await update.message.reply_text("Send an idea after the command: /idea <your idea>")
        return
    save_item(
            chat_id=chat_id,
            user_id=user_id,
            content=content,
        )
    await update.message.reply_text(f"Saved idea: {content}")
async def ideas(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.effective_user:
            return
    chat_id = update.message.chat_id
    user_id = update.effective_user.id
    rows = get_items(chat_id, user_id)
    text = format_ideas(rows)
    await update.message.reply_html(text)
    

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(update.message.text)