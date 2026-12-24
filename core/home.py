from colorama import Fore, Style
from config import settings
from telegram.constants import ChatMemberStatus
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from telegram.ext import CommandHandler, ContextTypes, Application
from core.engine import HybridNLPEngine
from telegram.ext import MessageHandler, filters
from telegram.helpers import mention_html
from telegram.constants import ParseMode
from core.loader import load_users, save_users
from tools.translate import t, TRANSLATIONS
import logging, re
import asyncio

logging.basicConfig(
    filename=settings.LOG,
    level=logging.INFO,
    format='[%(levelname)s] %(asctime)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

engine = None
LANGUAGES = {
    "Français": "fr",
    "English": "en"
}


async def is_member(update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
    if not settings.SUPPORT:
        return True
    user_id = update.effective_user.id
    try:
        print(Fore.YELLOW + f"[INFO] Vérification de l'utilisateur {user_id} dans le canal {settings.SUPPORT}..." + Style.RESET_ALL)
        logging.info(f"Vérification de l'utilisateur {user_id} dans le canal {settings.SUPPORT}...")
        if update.effective_chat.type == "private":
            chat_member = await context.bot.get_chat_member(settings.SUPPORT, user_id)
            print(Fore.MAGENTA + f"[INFO] L'utilisateur {user_id} est membre du canal {settings.SUPPORT}." + Style.RESET_ALL)
            logging.info(f"L'utilisateur {user_id} est membre du canal {settings.SUPPORT}.")
            return chat_member.status in [
                ChatMemberStatus.MEMBER,
                ChatMemberStatus.ADMINISTRATOR,
                ChatMemberStatus.OWNER
            ]
        else:
            print(Fore.BLUE + f"[INFO] L'utilisateur {user_id} n'est pas dans le canal." + Style.RESET_ALL)
            logging.info(f"L'utilisateur {user_id} n'est pas dans le canal.")
            return False
    except Exception as e:
        print(Fore.RED + f"[ERREUR] La vérification de l'utilisateur a échoué: {str(e)}" + Style.RESET_ALL)
        logging.error(f"La vérification de l'utilisateur a échoué: {str(e)}")
        return False


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    users = load_users()
    user = users.get(user_id, {})
    lang = user.get("lang", "fr")
    if not user.get("lang"):
        keyboard = [[label] for label in LANGUAGES.keys()]
        reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=True)
        await update.message.reply_text(
            t("welcome", "fr") + "\n\n" + t("choose_language", "fr"),
            reply_markup=reply_markup
        )
        return
    await update.message.reply_text(t("welcome", lang))

async def language_choice_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    lang_label = update.message.text.strip()
    for label, code in LANGUAGES.items():
        if lang_label.lower() == label.lower():
            lang_code = code
            break
    else:
        await update.message.reply_text("Langue non reconnue. Veuillez réessayer.")
        return
    users = load_users()
    user = users.get(user_id, {})
    user["lang"] = lang_code
    users[user_id] = user
    save_users(users)
    await update.message.reply_text(
        t("lang_set", lang_code, lang_label=label),
        reply_markup=ReplyKeyboardRemove()
    )
    try:
        await update.message.delete()
    except Exception as e:
        pass
async def account(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    users = load_users()
    user = users.get(user_id, {})
    lang = user.get("lang", "fr")

    keyboard = [
        [KeyboardButton(t("see_infos", lang))],
        [KeyboardButton(t("close_dashboard", lang)), KeyboardButton(t("subscribe_premium", lang))]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=True)
    await update.message.reply_text(
        t("dashboard_title", lang),
        reply_markup=reply_markup
    )

async def account_keyboard_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    user = update.effective_user
    user_id = str(user.id)
    users = load_users()
    user_data = users.get(user_id, {"type": "free", "requests": 0, "start_date": "N/A"})
    user_type = user_data.get("type", "free")
    requests = user_data.get("requests", 0)
    start_date = user_data.get("start_date", "N/A")
    lang = user_data.get("lang", "fr")

    last_msg_id = context.user_data.get("last_dashboard_message_id")

    try:
        await update.message.delete()
    except Exception:
        pass

    if text == t("see_infos", lang):
        photos = await context.bot.get_user_profile_photos(user.id, limit=1)
        caption = (
            f"<b>{t('dashboard_title', lang)}</b>\n"
            f"<b>Utilisateur :</b> <a href='tg://user?id={user.id}'>{user.first_name}</a>\n"
            f"<b>{t('subscription_type', lang)} :</b> <code>{user_type.capitalize()}</code>\n"
            f"<b>{t('requests_used', lang)} :</b> <code>{requests}</code>\n"
            f"<b>{t('start_date', lang)} :</b> <code>{start_date}</code>\n\n"
            f"<i>{t('thanks', lang)}</i>"
        )
        keyboard = [
            [KeyboardButton(t("close_dashboard", lang)), KeyboardButton(t("subscribe_premium", lang))]
        ]
        reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=True)

        if last_msg_id:
            try:
                await context.bot.edit_message_text(
                    chat_id=update.effective_chat.id,
                    message_id=last_msg_id,
                    text=caption,
                    parse_mode="HTML",
                    reply_markup=reply_markup
                )
            except Exception:
                try:
                    await context.bot.edit_message_caption(
                        chat_id=update.effective_chat.id,
                        message_id=last_msg_id,
                        caption=caption,
                        parse_mode="HTML",
                        reply_markup=reply_markup
                    )
                except Exception as e:
                    logging.warning(f"Impossible d'éditer le message : {e}")
        else:
            sent = await update.message.reply_text(
                caption,
                parse_mode="HTML",
                reply_markup=reply_markup
            )
            context.user_data["last_dashboard_message_id"] = sent.message_id

    elif text == t("subscribe_premium", lang):
        keyboard = [
            [KeyboardButton(t("close_dashboard", lang)), KeyboardButton(t("see_infos", lang))]
        ]
        reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=True)
        if last_msg_id:
            await context.bot.edit_message_text(
                chat_id=update.effective_chat.id,
                message_id=last_msg_id,
                text=t("premium_disabled", lang),
                parse_mode="HTML",
                reply_markup=reply_markup
            )

    elif text == t("close_dashboard", lang):
        if last_msg_id:
            try:
                await context.bot.delete_message(chat_id=update.effective_chat.id, message_id=last_msg_id)
            except Exception as e:
                logging.warning(f"Impossible de supprimer le tableau de bord : {e}")
            context.user_data.pop("last_dashboard_message_id", None)
         # Ferme le clavier
        await update.message.reply_text(
            t("dashboard_closed", lang),
            reply_markup=ReplyKeyboardRemove()
        )

async def broadcast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id != settings.ROOT:
        await update.message.reply_text("⛔️ Cette commande est réservée à l'administrateur.")
        return

    if not context.args:
        await update.message.reply_text("Utilisation : /broadcast <votre message>")
        return
    message = " ".join(context.args)

    users = load_users()
    count = 0
    for uid in users.keys():
        try:
            await context.bot.send_message(
                chat_id=int(uid),
                text=f"📢 <b>Annonce WiseReply</b> :\n\n{message}",
                parse_mode=ParseMode.HTML
            )
            count += 1
        except Exception as e:
            logging.warning(f"Impossible d'envoyer le message à {uid} : {e}")
    await update.message.reply_text(f"✅ Annonce envoyée à {count} utilisateur(s).")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Gère les messages texte envoyés par l'utilisateur."""
    if update.message.text in settings.IGNORED_TEXT:
        return 
    if await is_member(update, context):
        user_id = update.effective_user.id
        user_firstname = update.effective_user.first_name
        user_message = update.message.text
        print(Fore.CYAN + f"[INFO] Message de {user_firstname} (id: {user_id}) : {user_message}" + Style.RESET_ALL)
        await update.message.chat.send_action("typing")
        logging.info(f"Message de {user_firstname} (id: {user_id}) : {user_message}")
        global engine
        if engine is None:
            engine = HybridNLPEngine()
        response = await asyncio.to_thread(engine.get_answer, user_message, user_id)
        await update.message.reply_text(response)
    else:
        await update.message.reply_text("Merci de rejoindre le canal de support avant d'utiliser le bot.")
#(((((((((((((((((((((((((((((((((((((((())))))))))))))))))))))))))))))))))))))))
button_texts = []
for lang in TRANSLATIONS:
    button_texts.extend([
        TRANSLATIONS[lang]["see_infos"],
        TRANSLATIONS[lang]["subscribe_premium"],
        TRANSLATIONS[lang]["close_dashboard"]
    ])

def register_home(app: Application):
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("account", account))
    app.add_handler(CommandHandler("broadcast", broadcast))

    lang_labels = [re.escape(label) for label in LANGUAGES.keys()]
    lang_regex = "^(" + "|".join(lang_labels) + ")$"
    app.add_handler(MessageHandler(
        filters.TEXT & filters.Regex(lang_regex),
        language_choice_handler
    ))

    regex_filter = filters.Regex("^(" + "|".join(map(re.escape, button_texts)) + ")$")
    app.add_handler(MessageHandler(filters.TEXT & regex_filter, account_keyboard_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))