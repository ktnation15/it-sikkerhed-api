import json
import os
from typing import List, Dict, Optional
from datetime import datetime

ITEMS_FILE = "data/it_sikkerhed.json"
USERS_FILE = "data/users.json"

# Items Database
def load_data() -> List[Dict]:
    if not os.path.exists(ITEMS_FILE):
        os.makedirs(os.path.dirname(ITEMS_FILE), exist_ok=True)
        with open(ITEMS_FILE, "w") as f:
            json.dump([], f)
        return []
    try:
        with open(ITEMS_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []
#    Gemmer en liste af items til JSON-filen.
def save_data(data: List[Dict]):
    with open(ITEMS_FILE, "w") as f:
        json.dump(data, f, indent=4)

def get_next_id(data: List[Dict]) -> int:
    if not data:
        return 1
    return max(item["id"] for item in data) + 1

# Users Database
def load_users() -> List[Dict]:
    if not os.path.exists(USERS_FILE):
        os.makedirs(os.path.dirname(USERS_FILE), exist_ok=True)
        # Don't create admin user here to avoid circular import
        with open(USERS_FILE, "w") as f:
            json.dump([], f)
        return []
    try:
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []
#    Gemmer en liste af brugere til JSON-filen.
def save_users(users: List[Dict]):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)
#    Henter en bruger baseret på username fra "database".
def get_user_by_username(username: str) -> Optional[Dict]:
    users = load_users()
    for user in users:
        if user["username"] == username:
            return user
    return None
#    Henter en bruger baseret på ID fra "database".
def get_next_user_id(users: List[Dict]) -> int:
    if not users:
        return 1
    return max(user["id"] for user in users) + 1
