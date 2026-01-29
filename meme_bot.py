import logging
import random
from telegram import Update, Bot, InputMediaPhoto
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Configure logging
logging.basicConfig(  
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# List of meme URLs
MEME_LIST = [
    "https://i.imgflip.com/1bij.jpg",  # Sample meme 1
    "https://i.imgflip.com/26am.jpg",  # Sample meme 2
    # Add more meme URLs here
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a welcome message and basic instructions."""
    await update.message.reply_text("""Hello! 👋 I'm your meme generator bot.

Send /meme to get a random meme, or /help to see more options.""")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Provides instructions for the bot."""
    await update.message.reply_text("Commands:\n/meme - Get a random meme\n/help - Show this help message")

async def send_meme(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Sends a random meme to the user."""
    meme_url = random.choice(MEME_LIST)
    await context.bot.send_photo(chat_id=update.effective_chat.id, photo=meme_url)

if __name__ == "__main__":
    # Replace with your Telegram bot token from BotFather
    TELEGRAM_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"

    app = Application.builder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("meme", send_meme))

    # Start the bot
    print("Bot is running...")
    app.run_polling()