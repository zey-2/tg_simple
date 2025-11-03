# A Telegram bot integrated with Groq using the python-telegram-bot library.
# Make sure you have the required libraries installed:
# pip install python-telegram-bot groq python-dotenv

import os
import logging
from dotenv import load_dotenv
from groq import Groq
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Set up logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Load environment variables from .env file
load_dotenv("./.env")

# Get API keys from environment variables
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
print(f"GROQ_API_KEY: {GROQ_API_KEY}")

if not TELEGRAM_TOKEN or not GROQ_API_KEY:
    raise ValueError("Please set TELEGRAM_BOT_TOKEN and GROQ_API_KEY in your .env file")

# Initialize Groq client
groq_client = Groq(api_key=GROQ_API_KEY)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    await update.message.reply_text('Hi! I am a bot that uses Groq to answer your questions. Send me a message!')

async def send_long_message(update: Update, text: str, max_length: int = 4096) -> None:
    """Split and send long messages in chunks to avoid Telegram's message length limit."""
    for i in range(0, len(text), max_length):
        chunk = text[i:i + max_length]
        await update.message.reply_text(chunk, parse_mode='Markdown')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle incoming text messages and get a response from Groq."""
    user_message = update.message.text
    chat_id = update.message.chat_id
    logger.info(f"Received message from {chat_id}: {user_message}")

    try:
        # Send the user's message to Groq
        completion = groq_client.chat.completions.create(
            model="openai/gpt-oss-120b",  # You can change the model
            messages=[
                {
                    "role": "user",
                    "content": user_message,
                }
            ],
        )
        groq_response = completion.choices[0].message.content
        logger.info(f"Groq response: {groq_response}")
        
        # Send the response, splitting into chunks if necessary
        await send_long_message(update, groq_response)

    except Exception as e:
        logger.error(f"Error calling Groq API: {e}")
        await update.message.reply_text("Sorry, I encountered an error processing your request.")

def main() -> None:
    """Start the bot."""
    # Create the Application and pass it your bot's token.
    application = Application.builder().token(TELEGRAM_TOKEN).build()

    # on different commands - answer in Telegram
    application.add_handler(CommandHandler("start", start))

    # on non command i.e message - echo the message on Telegram
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Run the bot until the user presses Ctrl-C
    logger.info("Starting bot...")
    application.run_polling()

if __name__ == '__main__':
    main()
