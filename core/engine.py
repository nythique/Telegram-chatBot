from config import settings
from colorama import Fore, Style
from groq import Groq
from core.loader import load_histories, save_histories, get_user_type, get_user_features, can_user_request, increment_user_request
import logging, json

logging.basicConfig(
    filename=settings.LOG,
    level=logging.INFO,
    format='[%(levelname)s] %(asctime)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

class HybridNLPEngine:
    def __init__(self):
        try:
            print(Fore.YELLOW + "[INFO] Initialisation du moteur Groq..." + Style.RESET_ALL)
            logging.info("[INFO] Initialisation du moteur Groq...")
            self.groq_client = Groq(api_key=settings.KEY)
            self.histories = load_histories()  
            print(Fore.CYAN + "[INFO] Moteur Groq initialisé." + Style.RESET_ALL)
            logging.info("[INFO] Moteur Groq initialisé.")
        except Exception as e:
            print(Fore.RED + f"[ERROR] Erreur lors de l'initialisation du moteur Groq : {e}" + Style.RESET_ALL)
            logging.error(f"[ERROR] Erreur lors de l'initialisation du moteur Groq : {e}")
            raise

    def get_answer(self, question, user_id):
        try:
            if question in settings.IGNORED_TEXT:
                return
            print(Fore.YELLOW + "[INFO] Traitement de la question..." + Style.RESET_ALL)
            logging.info("[INFO] Traitement de la question...")
            user_type = get_user_type(user_id)
            features = get_user_features(user_type)

            if not can_user_request(user_id):
                 return "Vous avez atteint la limite de requêtes pour votre abonnement."
            increment_user_request(user_id)

            if user_id not in self.histories:
                self.histories[user_id] = []
            self.histories[user_id].append({"role": "user", "content": question})
            logging.info(f"[INFO] Question reçue de {user_id} : {question}")
            if not question.strip():
                logging.warning("[WARNING] Question vide reçue.")
                return "Je ne peux pas répondre à une question vide."

            print(Fore.MAGENTA + "[INFO] Géneration d'une réponse." + Style.RESET_ALL)
            logging.info("[INFO] Géneration d'une réponse.")
            api_response = self.ask_api(question, user_id, features)
            save_histories(self.histories)
            return api_response

        except Exception as e:
            logging.error(f"[ERROR] Erreur lors de la recherche de réponse : {e}")
            print(Fore.RED + f"[ERROR] Erreur lors de la recherche de réponse : {e}" + Style.RESET_ALL)
            return "Désolé, une erreur s'est produite lors de la recherche de la réponse. Veuillez réessayer plus tard."

    def ask_api(self, question, user_id, features):
        try:
            limit_memory = getattr(settings, "LIMIT_MEMORY", 5)
            history = self.histories[user_id][-limit_memory*2:]
            system_prompt = settings.PROMPT + " Réponds de façon brève et précise."
            messages = [{"role": "system", "content": system_prompt}]
            messages.extend(history)
            response = self.groq_client.chat.completions.create(
                model=features["model"],
                messages=messages,
                temperature=features["temperature"],
                max_tokens=features["max_tokens"],
                top_p=features["top_p"],
                frequency_penalty=features["frequency_penalty"],
                presence_penalty=features["presence_penalty"],
                stop=settings.STOP,
                user=str(user_id),
                stream=False,
            )
            reply = response.choices[0].message.content.strip()
            self.histories[user_id].append({"role": "assistant", "content": reply})
            save_histories(self.histories)
            return reply
        except Exception as e:
            logging.error(f"[ERROR] Erreur lors de l'appel à l'API Groq : {e}")
            print(Fore.RED + f"[ERROR] Erreur lors de l'appel à l'API Groq : {e}" + Style.RESET_ALL)
            return "Désolé, une erreur s'est produite lors de la recherche de la réponse. Veuillez réessayer plus tard."