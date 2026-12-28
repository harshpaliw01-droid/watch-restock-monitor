
import json
import os
import urllib.request
import urllib.parse
from pathlib import Path

WISHLIST_FILE = Path("wishlist.json")
STATE_FILE = Path("state.json")


def load_json(path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_json(path, data):
    temporary = path.with_suffix(".tmp")

    with temporary.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)

    temporary.replace(path)


def send_telegram_message(message):
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        raise RuntimeError("Telegram secrets are missing.")

    url = f"https://api.telegram.org/bot{token}/sendMessage"

    data = urllib.parse.urlencode({
        "chat_id": chat_id,
        "text": message
    }).encode("utf-8")

    request = urllib.request.Request(url, data=data)

    with urllib.request.urlopen(request, timeout=20) as response:
        result = json.loads(response.read().decode("utf-8"))

    if not result.get("ok"):
        raise RuntimeError("Telegram notification failed.")


def main():
    wishlist = load_json(WISHLIST_FILE)
    state = load_json(STATE_FILE)

    watches = wishlist.get("watches", [])

    enabled = [
        watch for watch in watches
        if watch.get("enabled") is True
    ]

    print(f"Enabled watches: {len(enabled)}")
    print("Notification preference: back in stock only")
    print("Stock data source: not connected")
    print("No live stock checks performed.")

    # Preserve existing state without inventing availability.
    state.setdefault("watches", {})
    save_json(STATE_FILE, state)

    send_telegram_message("✅ Watch Restock Monitor: Telegram connection successful!")

if __name__ == "__main__":
    main()
