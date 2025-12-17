import requests
import time

TOKEN = ''

CHANNEL_IDS = [ '' ]

def send_message(channel_id, content):
    url = f"https://discord.com/api/v9/channels/{channel_id}/messages"
    headers = {"Authorization": TOKEN}
    data = {"content": content}
    response = requests.post(url, headers=headers, data=data)
    if response.status_code == 200:
        print(f"✅ Enviado a {channel_id}: {content}")
    else:
        print(f"❌ Error {response.status_code} en {channel_id}: {response.text}")

if __name__ == "__main__":
    with open("restore.txt", "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    for channel in CHANNEL_IDS:
        for line in lines:
            send_message(channel, f"$restoreuser {line} 1")
            time.sleep(1)
