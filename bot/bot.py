from bot.client import create_bot
from core.home import register_home
from config import settings
from colorama import Fore, Style
import logging

logging.basicConfig(
    filename=settings.LOG,
    level=logging.INFO,
    format='[%(levelname)s] %(asctime)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def get_bot():
    try:
        if not settings.TELEGRAM_KEY:
            raise RuntimeError("TELEGRAM_KEY is not configured")
        if not settings.KEY:
            raise RuntimeError("GROQ_API_KEY is not configured")
        print(Fore.GREEN + "[INFO] Démarrage de l'application..." + Style.RESET_ALL)
        logging.info("Démarrage de l'application.")
        bot = create_bot()
        register_home(bot)
        print(Fore.GREEN + "[INFO] Application démarrée avec succès." + Style.RESET_ALL)
        logging.info("Application démarrée avec succès.")
        return bot
    except Exception as a:
        print(Fore.RED + f"[ERROR] Une erreur s'est produite lors de la mise en place de l'application: {a}" + Style.RESET_ALL)
        logging.error(f"Une erreur s'est produite lors de la mise en place de l'application: {a}")
        return None