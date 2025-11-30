import paho.mqtt.client as mqtt
import json
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import csv
import os

# MQTT broker
broker = "localhost"
port = 1883
topic = "irrigation/cloud"

# Client MQTT avec ancienne API
client = mqtt.Client(client_id="Cloud", callback_api_version=1)
client.connect(broker, port)

# Créer le dossier data si inexistant
if not os.path.exists("data"):
    os.makedirs("data")

timestamps = []
humidity_avg_list = []
pump_status_list = []

def on_message(client, userdata, message):
    data = json.loads(message.payload.decode())
    timestamps.append(data["timestamp"])
    humidity_avg_list.append(data["humidity_avg"])
    pump_status_list.append(data["pump_status"])

    # Limiter la taille des listes pour le graphique
    if len(timestamps) > 50:
        timestamps.pop(0)
        humidity_avg_list.pop(0)
        pump_status_list.pop(0)

client.subscribe(topic)
client.on_message = on_message

# Lire les données existantes dans summary_data.csv au démarrage
csv_file = "data/summary_data.csv"
if os.path.exists(csv_file):
    with open(csv_file, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            timestamps.append(float(row["timestamp"]))
            humidity_avg_list.append(float(row["humidity_avg"]))
            pump_status_list.append(row["pump_status"])

# Fonction pour mettre à jour le graphique
def update(frame):
    plt.cla()
    plt.plot(humidity_avg_list, label="Humidité moyenne (%)", color="blue")
    
    # Afficher état de la pompe comme texte
    if pump_status_list:
        plt.title(f"Pompe: {pump_status_list[-1]}")
    plt.xlabel("Mesures")
    plt.ylabel("Humidité (%)")
    plt.ylim(0, 100)
    plt.legend()
    plt.tight_layout()

# Animation du graphique
ani = FuncAnimation(plt.gcf(), update, interval=2000)  # toutes les 2 secondes
plt.show()

# Démarrer la boucle MQTT
client.loop_forever()
