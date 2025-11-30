import paho.mqtt.client as mqtt
import json, pandas as pd

broker = "localhost"
port = 1883
topic_sensor = "irrigation/sensor"
topic_cloud = "irrigation/cloud"

data_buffer = []

def on_message(client, userdata, message):
    global data_buffer
    data = json.loads(message.payload.decode())
    data_buffer.append(data)
    
    # Filtrage : moyenne sur 5 dernières valeurs
    df = pd.DataFrame(data_buffer[-5:])
    humidity_avg = df['humidity'].mean()
    
    # Décision arrosage
    pump_status = "ON" if humidity_avg < 30 else "OFF"
    
    summary = {
        "timestamp": data["timestamp"],
        "humidity_avg": round(humidity_avg, 1),
        "pump_status": pump_status
    }
    client.publish(topic_cloud, json.dumps(summary))
    print("Fog Controller:", summary)

client = mqtt.Client(client_id="Fog_Node", callback_api_version=1)
client.connect(broker, port)
client.subscribe(topic_sensor)
client.on_message = on_message
client.loop_forever()
