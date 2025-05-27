# ========================== CONFIGURATION DU BOT TELEGRAM ==========================
TELEGRAM_KEY = "" # Your Telegram Bot API key, you can get it from @BotFather on Telegram.
NAME = ("Your Bot Name") # Your bot's name, it will be displayed in the bot's profile and in the bot's commands.
VERSION = "Installer 1.0.0"  # The version of your bot, it will be displayed in the bot's profile and in the bot's commands.

# ========================== CHEMINS DES FICHIERS ==========================
CLUSTER_DATA = "server/cluster/users.json" # Path to the cluster data file, where all user data will be stored.
CLUSTER_HISTORY = "server/cluster/history.json" # Path to the cluster history file, where all user interactions will be stored.
UPLOAD_DATA = "server/upload" # Path to the temp upload directory for files sent by users.
LOG = "logs/bot.log"  # Path to the log file for the bot, where all logs will be stored.

# ========================== IDENTIFIANTS ET NOMS ==========================
SUPPORT = "@YourSupportChannel"  # Your support channel on Telegram, you can create one and get the link from @BotFather.
ROOT = ("Your ID")  # Your Telegram ID to be registered as the bot owner. You can get it by sending a message to @userinfobot on Telegram.

# ========================== ABONNEMENTS =================================
# Subscription plans for the bot, you can customize them as needed.
# Each plan has a price, duration, maximum interactions, and features.
# The features include max tokens, model, temperature, top_p, frequency_penalty, and presence_penalty.
# You can add more plans or modify existing ones as needed.
SUBSCRIPTION = {
    "free": {
        "price": 0,
        "duration": 30,
        "max_interactions": 100,
        "features": {
            "max_tokens": 128,
            "model": "llama3-70b-8192",
            "temperature": 0.5,
            "top_p": 0.95,
            "frequency_penalty": 0,
            "presence_penalty": 0
        }
    },
    "premium": {
        "price": 9.99,
        "duration": 30,
        "max_interactions": 1000,
        "features": {
            "max_tokens": 512,
            "model": "llama3-70b-8192",
            "temperature": 0.7,
            "top_p": 0.95,
            "frequency_penalty": 0,
            "presence_penalty": 0
        }
    }
}

# ========================== PARAMÈTRES DE L'IA ==========================
KEY = "Your Groq API Key"  # Your Groq API key, you can get it from https://groq.com/ (It's free to create an account and get an API key).
STOP = ["\n", "User:", "BOT:", "Assistant:"]  
LIMIT_MEMORY = 10  # Limit the memory of the AI model, this is useful to avoid memory leaks and improve performance.
PROMPT = ("Vous êtes un assistant intelligent et utile. Répondez aux questions de l'utilisateur de manière concise et informative. Utilisez un langage clair et évitez les jargons techniques inutiles. Si vous ne savez pas la réponse, dites-le poliment et proposez de chercher plus d'informations. Soyez toujours respectueux et professionnel dans vos réponses."
) # Your prompt for the AI model, you can customize it as needed.

# ========================== AUTRES PARAMÈTRES ==========================
IGNORED_TEXT = ["Voir mes infos", "Souscrire à Premium", "Fermer le tableau"] 
# Texts that the bot will ignore in commands, this fonctionnality is not yet implemented.

# ========================== AUTRES DE LANGUE ==========================

