from datetime import datetime
from config import settings
from colorama import Fore, Style
import logging
import json
import os


logging.basicConfig(
    filename=settings.LOG,
    level=logging.INFO,
    format='[%(levelname)s] %(asctime)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

"""
Module de gestion des fichiers d'historique et d'utilisateurs
"""
HISTORY_FILE = settings.CLUSTER_HISTORY
USERS_FILE = settings.CLUSTER_DATA


def load_histories():
    if os.path.exists(HISTORY_FILE):
        try:
            print(Fore.YELLOW + "[INFO] Chargement de l'historique..." + Style.RESET_ALL)
            logging.info("[INFO] Chargement de l'historique...")
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                content = f.read().strip()
                if not content:
                    return {}
                return json.loads(content)
            print(Fore.GREEN + "[INFO] Historique chargé avec succès." + Style.RESET_ALL)
            logging.info("[INFO] Historique chargé avec succès.")
        except Exception as e:
            print(Fore.RED + f"[ERROR] Erreur lors du chargement de l'historique : {e}" + Style.RESET_ALL)
            logging.error(f"Erreur lors du chargement de l'historique : {e}")
            return {}
    return {}


def save_histories(histories):
    try:
        print(Fore.YELLOW + "[INFO] Sauvegarde de l'historique..." + Style.RESET_ALL)
        logging.info("[INFO] Sauvegarde de l'historique...")
        if not os.path.exists(os.path.dirname(HISTORY_FILE)):
            try:
                print(Fore.YELLOW + "[INFO] Création du répertoire pour l'historique..." + Style.RESET_ALL)
                logging.info("[INFO] Création du répertoire pour l'historique...")
                os.makedirs(os.path.dirname(HISTORY_FILE))
                print(Fore.GREEN + "[INFO] Répertoire créé avec succès." + Style.RESET_ALL)
                logging.info("[INFO] Répertoire créé avec succès.")
            except Exception as e:
                print(Fore.RED + f"[ERROR] Erreur lors de la création du répertoire : {e}" + Style.RESET_ALL)
                logging.error(f"Erreur lors de la création du répertoire : {e}")
                return
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(histories, f, ensure_ascii=False, indent=2)
        print(Fore.GREEN + "[INFO] Historique sauvegardé avec succès." + Style.RESET_ALL)
        logging.info("[INFO] Historique sauvegardé avec succès.")
    except Exception as e:
        logging.error(f"Erreur lors de la sauvegarde de l'historique : {e}")


def load_users():
    if os.path.exists(USERS_FILE):
        try:
            print(Fore.YELLOW + "[INFO] Chargement des utilisateurs..." + Style.RESET_ALL)
            logging.info("[INFO] Chargement des utilisateurs...")
            with open(USERS_FILE, "r", encoding="utf-8") as f:
                content = f.read().strip()
                if not content:
                    return {}
                return json.loads(content)
            print(Fore.GREEN + "[INFO] Utilisateurs chargés avec succès." + Style.RESET_ALL)
            logging.info("[INFO] Utilisateurs chargés avec succès.")
        except Exception as e:
            print(Fore.RED + f"[ERROR] Erreur lors du chargement des utilisateurs : {e}" + Style.RESET_ALL)
            logging.error(f"Erreur lors du chargement des utilisateurs : {e}")
            return {}
    return {}


def save_users(users):
    assert len(users) == len(set(users.keys())), "Doublon d'ID détecté dans users !"
    try:
        print(Fore.YELLOW + "[INFO] Sauvegarde des utilisateurs..." + Style.RESET_ALL)
        logging.info("[INFO] Sauvegarde des utilisateurs...")
        if not os.path.exists(os.path.dirname(USERS_FILE)):
            try:
                print(Fore.YELLOW + "[INFO] Création du répertoire pour les utilisateurs..." + Style.RESET_ALL)
                logging.info("[INFO] Création du répertoire pour les utilisateurs...")
                os.makedirs(os.path.dirname(USERS_FILE))
                print(Fore.GREEN + "[INFO] Répertoire créé avec succès." + Style.RESET_ALL)
                logging.info("[INFO] Répertoire créé avec succès.")
            except Exception as e:
                print(Fore.RED + f"[ERROR] Erreur lors de la création du répertoire : {e}" + Style.RESET_ALL)
                logging.error(f"Erreur lors de la création du répertoire : {e}")
                return
        with open(USERS_FILE, "w", encoding="utf-8") as f:
            json.dump(users, f, ensure_ascii=False, indent=2)
        print(Fore.GREEN + "[INFO] Utilisateurs sauvegardés avec succès." + Style.RESET_ALL)
        logging.info("[INFO] Utilisateurs sauvegardés avec succès.")
    except Exception as e:
        logging.error(f"Erreur lors de la sauvegarde des utilisateurs : {e}")


def increment_user_request(user_id):
    try:
        print(Fore.YELLOW + "[INFO] Incrémentation de la requête utilisateur..." + Style.RESET_ALL)
        logging.info("[INFO] Incrémentation de la requête utilisateur...")
        users = load_users()
        user_id = str(user_id)
        if user_id not in users:
            users[user_id] = {
                "type": "free",
                "requests": 0,
                "start_date": datetime.now().strftime("%Y-%m-%d")
            }
        users[user_id]["requests"] = users[user_id].get("requests", 0) + 1
        save_users(users)
        return users[user_id]
        print(Fore.GREEN + "[INFO] Requête utilisateur incrémentée avec succès." + Style.RESET_ALL)
        logging.info("[INFO] Requête utilisateur incrémentée avec succès.")
    except Exception as e:
        print(Fore.RED + f"[ERROR] Erreur lors de l'incrémentation de la requête utilisateur : {e}" + Style.RESET_ALL)
        logging.error(f"Erreur lors de l'incrémentation de la requête utilisateur : {e}")
        return None


def can_user_request(user_id):
    try:
        print(Fore.YELLOW + "[INFO] Vérification de la capacité de requête utilisateur..." + Style.RESET_ALL)
        logging.info("[INFO] Vérification de la capacité de requête utilisateur...")
        users = load_users()
        user_id = str(user_id)
        user = users.get(user_id, {"type": "free", "requests": 0})
        user_type = user.get("type", "free")
        max_requests = settings.SUBSCRIPTION[user_type]["max_interactions"]
        return user.get("requests", 0) < max_requests
    except Exception as e:
        print(Fore.RED + f"[ERROR] Erreur lors de la vérification de la capacité de requête utilisateur : {e}" + Style.RESET_ALL)
        logging.error(f"Erreur lors de la vérification de la capacité de requête utilisateur : {e}")
        return False


def get_user_type(user_id):
    try:
        print(Fore.YELLOW + "[INFO] Récupération du type utilisateur..." + Style.RESET_ALL)
        logging.info("[INFO] Récupération du type utilisateur...")
        if not os.path.exists(settings.CLUSTER_DATA):
            print(Fore.RED + "[ERROR] Le fichier des utilisateurs n'existe pas." + Style.RESET_ALL)
            logging.error("[ERROR] Le fichier des utilisateurs n'existe pas.")
            return "free"
        with open(settings.CLUSTER_DATA, "r", encoding="utf-8") as f:
            users = json.load(f) 
        print(Fore.GREEN + "[INFO] Type utilisateur récupéré avec succès." + Style.RESET_ALL)
        logging.info("[INFO] Type utilisateur récupéré avec succès.")
        return users.get(str(user_id), {}).get("type", "free")
    except Exception as e:
        print(Fore.RED + f"[ERROR] Erreur lors de la récupération du type utilisateur : {e}" + Style.RESET_ALL)
        logging.error(f"Erreur lors de la récupération du type utilisateur : {e}")
        return "free"

def get_user_features(user_type):
    try:
        print(Fore.YELLOW + "[INFO] Récupération des fonctionnalités utilisateur..." + Style.RESET_ALL)
        logging.info("[INFO] Récupération des fonctionnalités utilisateur...")
        return settings.SUBSCRIPTION.get(user_type, settings.SUBSCRIPTION["free"])["features"]
    except Exception as e:
        print(Fore.RED + f"[ERROR] Erreur lors de la récupération des fonctionnalités utilisateur : {e}" + Style.RESET_ALL)
        logging.error(f"Erreur lors de la récupération des fonctionnalités utilisateur : {e}")
        return settings.SUBSCRIPTION["free"]["features"]