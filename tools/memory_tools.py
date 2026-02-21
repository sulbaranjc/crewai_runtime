import json
import os

MEMORY_FILE = os.path.join("workspace", "memoria.json")

def save_memory(data):
    memoria = load_memory()
    memoria.append(data)
    with open(MEMORY_FILE, "w") as f:
        json.dump(memoria, f, indent=2)

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return []
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)
