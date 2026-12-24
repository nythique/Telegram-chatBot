from telegram.constants import ParseMode
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, InputFile, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import Application, CommandHandler, CallbackContext, CallbackQueryHandler
from telegram.constants import ChatMemberStatus
from config import settings
from colorama import Fore, Style
import logging

logging.basicConfig(
    filename=settings.LOG,
    level=logging.INFO,
    format='[%(levelname)s] %(asctime)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def create_bot():
    try:
        if not settings.TELEGRAM_KEY:
            raise RuntimeError("TELEGRAM_KEY is not configured")
        print(Fore.YELLOW + "[INFO] Création du bot Telegram..." + Style.RESET_ALL)
        logging.info("Création du bot Telegram...")
        application = Application.builder().token(settings.TELEGRAM_KEY).build()
        print(Fore.GREEN + "[INFO] Bot créé avec succès." + Style.RESET_ALL)
        logging.info("Bot créé avec succès.")
        return application
    except Exception as e:
        print(Fore.RED + f"[ERREUR] Erreur lors de la création du bot : {e}" + Style.RESET_ALL)
        logging.error(f"Erreur lors de la création du bot : {e}")
        return None