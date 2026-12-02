"""
Configuration module for Jarvis assistant
"""
import os
import json
from pathlib import Path

# Paths
PROJECT_ROOT = Path(__file__).parent
CONFIG_DIR = PROJECT_ROOT / "config"
CONFIG_FILE = CONFIG_DIR / "applications.json"

# Load config
def load_config():
    with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

CONFIG = load_config()

# Settings
LANGUAGE = "ru-RU"
LISTEN_TIMEOUT = 5
AMBIENT_NOISE_DURATION = 0.5
DEBUG = True

def log(message: str):
    if DEBUG:
        print(f"[DEBUG] {message}")
