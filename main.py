from bot.bot import get_bot

if __name__ == "__main__":
    bot = get_bot()
    if bot is not None:
        bot.run_polling()