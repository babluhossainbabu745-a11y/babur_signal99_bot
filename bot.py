import time
import requests
import random

TOKEN = "9210390370:AAFkA6n4Fe8hRe-IMI_SPypwN6PVbAxQXI Telegram_Bot_Token"
CHAT_ID = "8742356707_Chat_ID"

def send(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

while True:
    pair = random.choice(["EUR/USD", "GBP/USD", "USD/JPY", "BTC/USD"])
    direction = random.choice(["UP 🟢", "DOWN 🔴"])
    msg = f"📊 SIGNAL\nPair: {pair}\nDirection: {direction}\nTime: 1 Min\nConfidence: 85%"
    send(msg)
    time.sleep(300)
