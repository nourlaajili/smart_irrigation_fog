import paho.mqtt.client as mqtt
import random
import time
import json
import csv
import os

# MQTT broker
broker = "localhost"
port = 1883
topic = "irrigation/sensor"

# Client MQTT avec ancienne API (paho-mqtt 2.x)
client = mqtt.Client(client_id="IoT_Simulator", callback_api_version=1)
client.connect(broker, port)

# Créer le dossier data si inexistant
if not os.path.exists("data"):
    os.makedirs("data")

# Créer le fichier raw_data.csv si inexistant
if not os.path.exists("data/raw_data.csv"):
    with open("data/raw_data.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "humidity", "temperature"])

while True:
    timestamp = time.time()
    humidity = round(random.uniform(20, 60), 2)       # humidité %
    temperature = round(random.uniform(18, 35), 2)    # température °C

    data = {
        "timestamp": timestamp,
        "humidity": humidity,
        "temperature": temperature
    }

    # Publier sur MQTT
    client.publish(topic, json.dumps(data))
    print(f"IoT Publisher: {data}")

    # Écrire dans raw_data.csv
    with open("data/raw_data.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, humidity, temperature])

    time.sleep(2)  # toutes les 2 secondes
