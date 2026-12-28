import json
import os
import urllib.request
import urllib.parse


def send_telegram_message(message):
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        raise RuntimeError("Telegram GitHub secrets are missing.")

    url = f"https://api.telegram.org/bot{token}/sendMessage"

    data = urllib.parse.urlencode({
        "chat_id": chat_id,
        "text": message
    }).encode("utf-8")

    request = urllib.request.Request(url, data=data)

    with urllib.request.urlopen(request, timeout=20) as response:
        result = json.loads(response.read().decode("utf-8"))

    if not result.get("ok"):
        raise RuntimeError("Telegram message could not be sent.")

    print("Telegram notification sent successfully.")


if __name__ == "__main__":
    send_telegram_message(
        "✅ Watch Restock Monitor connected!\n\n"
        "Your Telegram notification system is ready for testing.\n"
        "Stock monitoring has not been activated yet."
    )
