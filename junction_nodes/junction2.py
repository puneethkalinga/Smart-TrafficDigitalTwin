import paho.mqtt.client as mqtt
import json
import time
import random

BROKER = "localhost"
PORT = 1883
TOPIC = "traffic/junction2"

client = mqtt.Client()
client.connect(BROKER, PORT, 60)

print("🚦 Junction 2 Started (QoS 1 Enabled)")

while True:
    vehicle_count = random.randint(0, 60)

    # Determine congestion
    if vehicle_count > 40:
        congestion = "HIGH"
    elif vehicle_count > 20:
        congestion = "MEDIUM"
    else:
        congestion = "LOW"

    data = {
        "junction_id": "junction2",
        "vehicle_count": vehicle_count,
        "congestion": congestion
    }

    #  Publish with QoS 1
    client.publish(TOPIC, json.dumps(data), qos=1)

    print(f" Sent (QoS1) | Vehicles: {vehicle_count} | {congestion}")

    time.sleep(5)