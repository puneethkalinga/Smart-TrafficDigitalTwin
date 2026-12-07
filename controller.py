import paho.mqtt.client as mqtt
import json

# MQTT Configuration
BROKER = "localhost"
PORT = 1883
TOPIC = "traffic/#"

# Callback when message is received
def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())

        print("\n Message Received")
        print(f"Topic        : {msg.topic}")
        print(f"QoS Level    : {msg.qos}")

        junction_id = data.get("junction_id")
        vehicle_count = data.get("vehicle_count")
        congestion = data.get("congestion")

        print(f"Junction ID  : {junction_id}")
        print(f"Vehicle Count: {vehicle_count}")
        print(f"Congestion   : {congestion}")

        # Adaptive Signal Timing Logic
        if congestion == "HIGH":
            green_time = 60
        elif congestion == "MEDIUM":
            green_time = 40
        else:
            green_time = 25

        print(f"🚦 Green Signal Time Set To: {green_time} seconds")

    except Exception as e:
        print(" Error processing message:", e)


# Create MQTT client
client = mqtt.Client()

# Attach callback
client.on_message = on_message

# Connect to broker
client.connect(BROKER, PORT, 60)

# Subscribe with QoS Level 1
client.subscribe(TOPIC, qos=1)

print("🚦 Traffic Controller Running (QoS Level 1 Enabled)")

# Keep listening
client.loop_forever()