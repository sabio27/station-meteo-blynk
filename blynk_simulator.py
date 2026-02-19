import requests
import random
import time
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

# Token Blynk depuis .env
BLYNK_AUTH_TOKEN = os.getenv("BLYNK_AUTH_TOKEN")

def send_to_blynk(pin, value):
    url = f"https://blynk.cloud/external/api/update?token={BLYNK_AUTH_TOKEN}&{pin}={value}"
    response = requests.get(url)
    if response.status_code == 200:
        print(f" {pin} = {value} envoyé avec succès")
    else:
        print(f" Erreur envoi {pin} : {response.status_code} - {response.text}")

print(" Simulation démarrée... (Ctrl+C pour arrêter)")

while True:
    temperature = round(random.uniform(18, 30), 2)
    humidite = round(random.uniform(30, 80), 2)

    print(f"\n  Température: {temperature}°C   Humidité: {humidite}%")
    
    send_to_blynk("v1", temperature)
    send_to_blynk("v2", humidite)

    time.sleep(2)