import paho.mqtt.client as mqtt
import time, random, json

broker = "localhost"
port = 1883
topic = "irrigation/sensor"

client = mqtt.Client(client_id="IoT_Simulator", callback_api_version=1)
client.connect(broker, port)

while True:
    data = {
        "humidity": round(random.uniform(20, 60), 1),
        "temperature": round(random.uniform(20, 35), 1),
        "timestamp": time.time()
    }
    payload = json.dumps(data)
    client.publish(topic, payload)
    print("IoT Publisher:", payload)
    time.sleep(2)
