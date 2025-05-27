# 🤖✨ Telegram AI Bot

> **Bring advanced AI to everyone, for free, right inside Telegram!**

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)
![Groq API](https://img.shields.io/badge/Groq-LLM-orange)
![Telegram](https://img.shields.io/badge/Telegram-Bot-blue?logo=telegram)

</div>

---

A ready-to-use, open-source codebase for building a smart Telegram bot powered by the **Groq API**.  
Easy to install, simple to customize, and totally free to use.

---

## 🚀 Main Features

- ⚡ **Instant AI replies** via Groq LLM integration  
- 👥 **User management** (free/premium subscriptions, quotas, history)  
- 🌍 **Multilingual support** (English, French)  
- 📊 **Interactive user dashboard**  
- 🛡️ **Admin commands** (broadcast, account management)  
- 📝 **Detailed logs** for monitoring and debugging  
- 🧩 **Extensible** (easily add new features)  

---

## 📦 Project Structure

```
IA-TELEGRAM-BOT/
│
├── bot/
│   ├── bot.py           # Bot initialization and config
│   └── client.py        # Telegram app creation
│
├── config/
│   └── settings.py      # API keys and settings
│
├── core/
│   ├── engine.py        # Groq AI engine
│   ├── home.py          # Main commands & user interface
│   └── loader.py        # User/history file management
│
├── logs/
│   └── bot.log          # Log file
│
├── tools/
│   └── translate.py     # Built-in translation system
│
├── server/
│   └── cluster/
│       ├── users.json   # User data
│       └── history.json # Conversation history
│
├── main.py              # Bot entry point
└── requirements.txt     # Python dependencies
```

---

## ⚡ Quick Installation

1. **Clone the repository:**
   ```sh
   git clone https://github.com/your-username/ia-telegram-bot.git
   cd ia-telegram-bot
   ```

2. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```

3. **Configure API keys:**
   - Get a Telegram API key from [@BotFather](https://t.me/BotFather)
   - Create a free account on [Groq](https://groq.com/) and get your API key
   - Add your keys in `config/settings.py`

4. **Start the bot:**
   ```sh
   python main.py
   ```

---

## 🛠️ Customization

- 🎨 Edit translations in [`tools/translate.py`](tools/translate.py)
- ⚙️ Change AI settings, quotas, or models in [`config/settings.py`](config/settings.py)
- ➕ Add new commands in [`core/home.py`](core/home.py)

---

## 💡 Why Groq?

> **Groq offers a fast and free LLM API, perfect for personal or community bots.**  
> No credit card required, no hidden limits!

---

## 📄 License

This project is open-source under the **MIT License**.  
Commercial use and modifications are allowed.

---

## 🙏 Credits

Developed with ❤️ by the sole developer: [Nythique](https://github.com/nythique)

- [python-telegram-bot](https://python-telegram-bot.org/)
- [Groq API](https://groq.com/)
- [Colorama](https://pypi.org/project/colorama/)

---

<div align="center">

✨ **Telegram AI Bot** – Making AI accessible to everyone, on Telegram! 🚀

</div>