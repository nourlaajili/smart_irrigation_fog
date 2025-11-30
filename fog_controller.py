import paho.mqtt.client as mqtt
import json
import csv
import os

# MQTT broker
broker = "localhost"
port = 1883
topic_sub = "irrigation/sensor"
topic_pub = "irrigation/cloud"

# Client MQTT avec ancienne API
client = mqtt.Client(client_id="Fog_Node", callback_api_version=1)
client.connect(broker, port)

# Créer le dossier data si inexistant
if not os.path.exists("data"):
    os.makedirs("data")

# Créer le fichier summary_data.csv si inexistant
if not os.path.exists("data/summary_data.csv"):
    with open("data/summary_data.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "humidity_avg", "pump_status"])

# Liste pour stocker humidité temporairement
humidity_list = []

def on_message(client, userdata, message):
    global humidity_list
    data = json.loads(message.payload.decode())
    humidity_list.append(data["humidity"])

    # Calcul de la moyenne et règle de la pompe
    if len(humidity_list) >= 5:  # par exemple moyenne sur 5 lectures
        humidity_avg = round(sum(humidity_list)/len(humidity_list), 2)
        pump_status = "ON" if humidity_avg < 30 else "OFF"

        summary = {
            "timestamp": data["timestamp"],
            "humidity_avg": humidity_avg,
            "pump_status": pump_status
        }

        # Publier sur le topic Cloud
        client.publish(topic_pub, json.dumps(summary))
        print(f"Fog Controller: {summary}")

        # Écrire dans summary_data.csv
        with open("data/summary_data.csv", "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([data["timestamp"], humidity_avg, pump_status])

        humidity_list = []  # réinitialiser la liste

client.subscribe(topic_sub)
client.on_message = on_message

client.loop_forever()
