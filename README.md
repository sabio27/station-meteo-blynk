# 🌡️ Station Météo IoT - Blynk Cloud

Système de monitoring température/humidité en temps réel avec Blynk IoT.

##  Fonctionnalités

-  Collecte de données température/humidité
-  Envoi vers Blynk Cloud
-  Dashboard mobile/web Blynk avec jauges temps réel
-  Graphiques d'historique SuperChart
-  Simulateur Python (en attendant ESP32 physique)

##  Technologies utilisées

- **Cloud** : Blynk IoT
- **IoT** : ESP32 + DHT22 (ou simulateur Python)
- **Dashboard** : Application Blynk (iOS/Android/Web)

##  Installation

### 1. Prérequis

- Python 3.8+
- Compte Blynk (gratuit sur blynk.cloud)
- pip

### 2. Cloner le repository
```bash
git clone https://github.com/VOTRE_USERNAME/station-meteo-blynk.git
cd station-meteo-blynk
```

### 3. Installer les dépendances Python
```bash
pip install requests python-dotenv
```

### 4. Configuration Blynk

1. Créer un compte sur https://blynk.cloud
2. Créer un template "Station Météo"
3. Ajouter deux datastreams :
   - V1 : Température (Double, 0-50)
   - V2 : Humidité (Double, 0-100)
4. Créer un token API

Créer un fichier `.env` à la racine :
```
BLYNK_AUTH_TOKEN=votre_token_blynk
```

### 5. Lancer le simulateur
```bash
python blynk_simulator.py
```

### 6. Accéder au Dashboard

- **Web** : https://blynk.cloud
- **Mobile** : Application Blynk (iOS/Android)

##  Structure du projet
```
station_meteo_blynk/
├── blynk_simulator.py   # Simulateur ESP32
├── arduino/
│   └── esp32_blynk.ino  # Code Arduino ESP32
├── .env                 # Variables d'environnement (non versionné)
├── .gitignore
└── README.md
```

##  Configuration ESP32 (matériel physique)

### Câblage DHT22

| DHT22 | ESP32 |
|-------|-------|
| VCC   | 3.3V  |
| DATA  | GPIO4 |
| GND   | GND   |

### Bibliothèques Arduino requises

- Blynk (by Volodymyr Shymanskyy)
- DHT sensor library (Adafruit)

### Configuration

Dans `arduino/esp32_blynk.ino`, modifier :
- `BLYNK_AUTH_TOKEN`
- `ssid` (nom Wi-Fi)
- `pass` (mot de passe Wi-Fi)

##  Dashboard Blynk

Le dashboard inclut :
-  Jauge température (V1)
- Jauge humidité (V2)
- SuperChart historique 24h

##  Améliorations futures

- [ ] Alertes push si seuil dépassé
- [ ] Widget météo externe
- [ ] Mode économie d'énergie ESP32
- [ ] Multi-capteurs

##  Licence

MIT

