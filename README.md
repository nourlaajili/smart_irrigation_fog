# Smart Irrigation IoT avec Fog Computing

Projet EGRP - Simulation d’un système d’irrigation intelligent basé sur le Fog Computing et MQTT.

---

## 🎯 Objectif

Simuler un système IoT de gestion d’irrigation avec :  

- **IoT Simulator** : capteurs générant des données d’humidité et de température  
- **Fog Controller** : traitement local des données, décisions d’arrosage  
- **Cloud Dashboard** : visualisation des résumés et état des pompes  

Le projet illustre **l’intérêt du Fog Computing** : traitement local pour réduire le trafic vers le Cloud et prendre des décisions rapides.

---

## 🛠️ Prérequis

1. **Python 3.x** (testé avec 3.12)  
2. **Bibliothèques Python** :
```bash
pip install paho-mqtt pandas matplotlib
3. **Mosquitto MQTT Broker** (Windows) : https://mosquitto.org/download/

## ⚙️ Structure du projet

smart_irrigation_fog/
│
├─ iot_simulator.py       # Génération de données capteurs et publication MQTT
├─ fog_controller.py      # Traitement des données, décisions d’arrosage
├─ cloud_dashboard.py     # Visualisation graphique en temps réel
└─ README.md

##🚀 Instructions pour exécuter le projet

- Lancer Mosquitto Broker

Depuis le dossier d’installation de Mosquitto :

mosquitto.exe -v


- Ouvrir 3 terminaux VS Code (ou CMD) et lancer les scripts dans cet ordre :

Terminal 1 : IoT Simulator

python iot_simulator.py


Terminal 2 : Fog Controller

python fog_controller.py


Terminal 3 : Cloud Dashboard

python cloud_dashboard.py


Observer la communication MQTT :

IoT → Fog : publication des données brutes

Fog → Cloud : publication des résumés et décisions de la pompe

Cloud : graphique interactif affichant humidité moyenne et état de la pompe
