from datetime import datetime
from config import settings
from colorama import Fore, Style
import logging
import json
import os
import threading
from pathlib import Path


logging.basicConfig(
    filename=settings.LOG,
    level=logging.INFO,
    format='[%(levelname)s] %(asctime)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

HISTORY_FILE = settings.CLUSTER_HISTORY
USERS_FILE = settings.CLUSTER_DATA
_users_lock = threading.RLock()
_histories_lock = threading.RLock()


def _empty_json_file(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump({}, f)


def _atomic_write_json(path, data):
    parent = os.path.dirname(path) or "."
    os.makedirs(parent, exist_ok=True)
    temp_path = Path(parent) / f".{Path(path).name}.{threading.get_ident()}.tmp"
    with open(temp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.flush()
        os.fsync(f.fileno())
    os.replace(temp_path, path)


def load_histories():
    with _histories_lock:
        _empty_json_file(HISTORY_FILE)
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                content = f.read().strip()
                return json.loads(content) if content else {}
        except Exception as e:
            logging.error(f"Erreur lors du chargement de l'historique : {e}")
            return {}


def save_histories(histories):
    with _histories_lock:
        try:
            _atomic_write_json(HISTORY_FILE, histories)
        except Exception as e:
            logging.error(f"Erreur lors de la sauvegarde de l'historique : {e}")
            raise


def load_users():
    with _users_lock:
        _empty_json_file(USERS_FILE)
        try:
            with open(USERS_FILE, "r", encoding="utf-8") as f:
                content = f.read().strip()
                return json.loads(content) if content else {}
        except Exception as e:
            logging.error(f"Erreur lors du chargement des utilisateurs : {e}")
            return {}


def save_users(users):
    with _users_lock:
        try:
            _atomic_write_json(USERS_FILE, users)
        except Exception as e:
            logging.error(f"Erreur lors de la sauvegarde des utilisateurs : {e}")
            raise


def increment_user_request(user_id):
    with _users_lock:
        users = load_users()
        key = str(user_id)
        if key not in users:
            users[key] = {
                "type": "free",
                "requests": 0,
                "start_date": datetime.now().strftime("%Y-%m-%d"),
            }
        users[key]["requests"] = users[key].get("requests", 0) + 1
        save_users(users)
        return users[key]


def refund_user_request(user_id):
    with _users_lock:
        users = load_users()
        key = str(user_id)
        if key in users:
            users[key]["requests"] = max(users[key].get("requests", 0) - 1, 0)
            save_users(users)


def reserve_user_request(user_id):
    with _users_lock:
        users = load_users()
        key = str(user_id)
        user = users.setdefault(key, {
            "type": "free",
            "requests": 0,
            "start_date": datetime.now().strftime("%Y-%m-%d"),
        })
        user_type = user.get("type", "free")
        subscription = settings.SUBSCRIPTION.get(user_type, settings.SUBSCRIPTION["free"])
        if user.get("requests", 0) >= subscription["max_interactions"]:
            return False
        user["requests"] = user.get("requests", 0) + 1
        save_users(users)
        return True


def can_user_request(user_id):
    with _users_lock:
        users = load_users()
        user = users.get(str(user_id), {"type": "free", "requests": 0})
        subscription = settings.SUBSCRIPTION.get(user.get("type", "free"), settings.SUBSCRIPTION["free"])
        return user.get("requests", 0) < subscription["max_interactions"]


def get_user_type(user_id):
    users = load_users()
    return users.get(str(user_id), {}).get("type", "free")


def get_user_features(user_type):
    return settings.SUBSCRIPTION.get(user_type, settings.SUBSCRIPTION["free"])["features"]
