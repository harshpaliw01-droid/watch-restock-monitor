
import json
import os
import urllib.request
import urllib.parse
from pathlib import Path

WISHLIST_FILE = Path("wishlist.json")
STATE_FILE = Path("state.json")


def load_json(path):
    if not path.exists():
        raise FileNotFoundError(f"Missing file: {path}")

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def validate_wishlist(data):
    if not isinstance(data, dict):
        raise ValueError("Wishlist must be a JSON object.")

    watches = data.get("watches")

    if not isinstance(watches, list):
        raise ValueError("'watches' must be a list.")

    for watch in watches:
        if not isinstance(watch, dict):
            raise ValueError("Each watch must be an object.")

        if not watch.get("name"):
            raise ValueError("A watch is missing its name.")

        if not isinstance(watch.get("enabled"), bool):
            raise ValueError(
                f"Invalid enabled value for {watch['name']}"
            )

    return watches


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

    print("Telegram notification sent.")


def main():
    wishlist = load_json(WISHLIST_FILE)
    watches = validate_wishlist(wishlist)
    state = load_json(STATE_FILE)

    if not isinstance(state, dict):
        raise ValueError("State file must contain a JSON object.")

    enabled = [w for w in watches if w["enabled"]]
    paused = [w for w in watches if not w["enabled"]]

    lines = [
        "✅ Watch Restock Monitor",
        "",
        "Configuration check completed.",
        "",
        f"Total watches: {len(watches)}",
        f"Enabled watches: {len(enabled)}",
        f"Paused watches: {len(paused)}",
        ""
    ]

    for watch in enabled:
        retailers = watch.get("retailers", {})
        retailer_names = ", ".join(retailers.keys())

        lines.append(f"⌚ {watch['name']}")

        if retailer_names:
            lines.append(f"   Saved sources: {retailer_names}")
        else:
            lines.append("   No product links saved yet.")

    lines.extend([
        "",
        f"Saved state entries: {len(state.get('watches', {}))}",
        "",
        "⚠️ Stock checking is not active.",
        "This run validates your wishlist and configuration only."
    ])

    message = "\n".join(lines)
    print(message)
    send_telegram_message(message)


if __name__ == "__main__":
    main()
