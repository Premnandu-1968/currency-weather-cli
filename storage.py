import json
from datetime import datetime


def load_history():
    try:
        with open("history.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

from datetime import datetime


def save_entry(entry_type, text):
    history = load_history()
    entry = {
        "type": entry_type,
        "text": text,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    history.append(entry)
    with open("history.json", "w", encoding="utf-8") as f:
        json.dump(history, f, indent=4, ensure_ascii=False)


if __name__ == "__main__":
    print(load_history())