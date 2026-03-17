import json
import os

CONFIG_FILE = "config.json"

DEFAULT_CONFIG = {
    "default_log_file": "log.txt"
}

def load_config():
    if not os.path.exists(CONFIG_FILE):
        return DEFAULT_CONFIG.copy()

    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        try:
            user_config = json.load(f)
        except json.JSONDecodeError:
            return DEFAULT_CONFIG.copy()

    config = DEFAULT_CONFIG.copy()
    config.update(user_config)
    return config

