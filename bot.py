import requests

TOKEN = "8623511679:AAEfa69gjotZ56re6t7CoSahoARboQEj0Ck"
CHAT_ID = "8699687976"

def send(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

send("🚀 Bot läuft über GitHub Codespaces!")
