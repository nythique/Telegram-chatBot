# Telegram AI Bot

Un bot Telegram en Python utilisant l'API Groq. Il fournit une conversation IA,
un tableau de bord utilisateur, une limite de requêtes par abonnement et une
commande de diffusion réservée à l'administrateur.

## Installation

```bash
git clone https://github.com/nythique/Telegram-chatBot.git
cd Telegram-chatBot
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Renseignez ensuite les variables dans `.env` :

- `TELEGRAM_KEY` : token obtenu avec @BotFather.
- `GROQ_API_KEY` : clé API Groq.
- `BOT_OWNER_ID` : identifiant numérique Telegram autorisé à diffuser.
- `SUPPORT_CHANNEL` : canal sous forme `@nom_du_canal`, ou laissez vide pour
  désactiver la vérification d'abonnement.
- `BOT_NAME` : nom affiché par le bot.

Les variables d'environnement sont obligatoires. Elles ne doivent jamais être
ajoutées au dépôt ou dans `config/settings.py`.

## Lancement

```bash
set -a
. ./.env
set +a
python main.py
```

Sur Windows, configurez les variables avec l'interface de votre environnement
ou utilisez `python-dotenv` après l'ajouter aux dépendances.

## Commandes Telegram

- `/start` : choix de langue.
- `/account` : tableau de bord.
- `/broadcast <message>` : diffusion, réservée à `BOT_OWNER_ID`.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Stockage

Les utilisateurs et l'historique sont enregistrés dans
`server/cluster/users.json` et `server/cluster/history.json`. Ces fichiers sont
ignorés par Git. Pour une utilisation multi-instance ou en production, utilisez
une base de données avec verrouillage transactionnel.

## Licence

MIT. Voir [LICENSE](LICENSE).
