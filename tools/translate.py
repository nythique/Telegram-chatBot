TRANSLATIONS = {
    "fr": {
        "welcome": "Bienvenue sur le bot WiseReply !",
        "choose_language": "Veuillez choisir votre langue / Please select your language :",
        "dashboard_title": "👤 Tableau de bord WiseReply",
        "subscription_type": "Type d'abonnement",
        "requests_used": "Requêtes utilisées",
        "start_date": "Date d'inscription",
        "thanks": "Merci d'utiliser WiseReply !",
        "premium_disabled": "🚫 L'option Premium est actuellement désactivée.\n<i>Reste à l'écoute pour les nouveautés !</i>",
        "close_dashboard": "Fermer le tableau",
        "see_infos": "Voir mes infos",
        "subscribe_premium": "Souscrire à Premium",
        "dashboard_closed": "✅ Tableau de bord fermé.",
        "lang_set": "Votre langue a été définie sur : {lang_label}.\nVous pouvez maintenant utiliser le bot.",
        "lang_unknown": "Langue non reconnue. Veuillez réessayer.",
        "broadcast_usage": "Utilisation : /broadcast <votre message>",
        "broadcast_sent": "✅ Annonce envoyée à {count} utilisateur(s).",
        "admin_only": "⛔️ Cette commande est réservée à l'administrateur.",
    },
    "en": {
        "welcome": "Welcome to the WiseReply bot!",
        "choose_language": "Please select your language / Veuillez choisir votre langue :",
        "dashboard_title": "👤 WiseReply Dashboard",
        "subscription_type": "Subscription type",
        "requests_used": "Requests used",
        "start_date": "Registration date",
        "thanks": "Thank you for using WiseReply!",
        "premium_disabled": "🚫 Premium option is currently disabled.\n<i>Stay tuned for updates!</i>",
        "close_dashboard": "Close dashboard",
        "see_infos": "See my info",
        "subscribe_premium": "Subscribe to Premium",
        "dashboard_closed": "✅ Dashboard closed.",
        "lang_set": "Your language has been set to: {lang_label}.\nYou can now use the bot.",
        "lang_unknown": "Unknown language. Please try again.",
        "broadcast_usage": "Usage: /broadcast <your message>",
        "broadcast_sent": "✅ Announcement sent to {count} user(s).",
        "admin_only": "⛔️ This command is reserved for the administrator.",
    }
}

def t(key, lang="fr", **kwargs):
    """Fonction utilitaire pour récupérer la traduction."""
    text = TRANSLATIONS.get(lang, TRANSLATIONS["fr"]).get(key, key)
    return text.format(**kwargs)