import json
import os
from typing import List, Dict

DATA_FILE = "data/it_sikkerhed.json"

def load_data() -> List[Dict]:
    if not os.path.exists(DATA_FILE):
        os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
        with open(DATA_FILE, "w") as f:
            json.dump([], f)
        return []
    
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_data(data: List[Dict]):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def get_next_id(data: List[Dict]) -> int:
    if not data:
        return 1
    return max(item["id"] for item in data) + 1
