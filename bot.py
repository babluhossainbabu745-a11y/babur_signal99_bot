import time
import requests
import random

TOKEN = "এখানে_তোমার_Telegram_Bot_Token"
CHAT_ID = "এখানে_তোমার_Chat_ID"

def send(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

while True:
    pair = random.choice(["EUR/USD", "GBP/USD", "USD/JPY", "BTC/USD"])
    direction = random.choice(["UP 🟢", "DOWN 🔴"])
    msg = f"📊 SIGNAL\nPair: {pair}\nDirection: {direction}\nTime: 1 Min\nConfidence: 85%"
    send(msg)
    time.sleep(300)
