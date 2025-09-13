import hashlib
import logging
import time
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, CommandHandler, CallbackContext

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BOT_TOKEN = "8179443044:AAELv6wT7gvF4sD_7y4VElUMlLlQ0SonmMA"

message_store = {}
EXPIRATION_TIME = 24 * 60 * 60  # 24 hours in seconds

async def delete_duplicates(update: Update, context: CallbackContext) -> None:
    if not update.message or not update.message.text:
        return
    chat_id = update.message.chat.id
    message_text = update.message.text

    message_hash = hashlib.sha256(message_text.encode()).hexdigest()

    current_time = time.time()
    keys_to_remove = [key for key, timestamp in message_store.items() if current_time - timestamp > EXPIRATION_TIME]
    for key in keys_to_remove:
        del message_store[key]

    if message_hash in message_store:
        try:
            await update.message.delete()
            logger.info(f"Deleted duplicate message in chat {chat_id}")
        except Exception as e:
            logger.error(f"Failed to delete message: {e}")
    else:
        message_store[message_hash] = current_time

async def start(update: Update, context: CallbackContext) -> None:
    await update.message.reply_text("I'm ________Bot, and I maintain order.") # bot name and whatever text you want.

def main() -> None:
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, delete_duplicates))

    app.run_polling()

if __name__ == "__main__":
    main()
