import paho.mqtt.client as mqtt
import matplotlib.pyplot as plt
import json

timestamps = []
humidities = []
pump_statuses = []

broker = "localhost"
port = 1883
topic_cloud = "irrigation/cloud"

plt.ion()  # mode interactif

def on_message(client, userdata, message):
    summary = json.loads(message.payload.decode())
    timestamps.append(summary["timestamp"])
    humidities.append(summary["humidity_avg"])
    pump_statuses.append(1 if summary["pump_status"]=="ON" else 0)

    plt.clf()
    plt.plot(timestamps, humidities, label="Humidité moyenne")
    plt.plot(timestamps, pump_statuses, label="Pompe ON/OFF")
    plt.xlabel("Timestamp")
    plt.ylabel("Valeur")
    plt.legend()
    plt.pause(0.1)

client = mqtt.Client(client_id="Cloud", callback_api_version=1)
client.connect(broker, port)
client.subscribe(topic_cloud)
client.on_message = on_message
client.loop_forever()
