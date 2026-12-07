# Smart Traffic Digital Twin

An MQTT-based smart traffic signal simulation that models three traffic junction nodes publishing real-time vehicle counts and congestion levels to a central adaptive traffic controller.

## Project Structure

```text
Smart TrafficDigitalTwin/
├── controller.py              # Central MQTT subscriber & adaptive signal timing controller
└── junction_nodes/
    ├── junction1.py           # Simulated sensor node for Junction 1
    ├── junction2.py           # Simulated sensor node for Junction 2
    └── junction3.py           # Simulated sensor node for Junction 3
```

## How It Works

1. **Junction Nodes (`junction_nodes/junction1.py`, `junction2.py`, `junction3.py`)**
   - Connect to an MQTT broker on `localhost:1883`.
   - Every 5 seconds, generate a simulated `vehicle_count` (`0–60`) and classify congestion:
     - `HIGH`: `vehicle_count > 40`
     - `MEDIUM`: `20 < vehicle_count <= 40`
     - `LOW`: `vehicle_count <= 20`
   - Publish a JSON payload (`junction_id`, `vehicle_count`, `congestion`) to `traffic/junction<N>` with **QoS 1**.

2. **Traffic Controller (`controller.py`)**
   - Subscribes to `traffic/#` with **QoS 1**.
   - Receives junction telemetry and calculates adaptive green signal duration:
     - `HIGH` → `60` seconds
     - `MEDIUM` → `40` seconds
     - `LOW` → `25` seconds

## Prerequisites

- Python 3.x
- An MQTT broker running locally on port `1883` (e.g., Eclipse Mosquitto)
- `paho-mqtt` Python package:

```bash
pip install paho-mqtt
```

## Running the Simulation

1. Start your local MQTT broker on `localhost:1883`.
2. Start the central traffic controller:

```bash
python controller.py
```

3. In separate terminals, start one or more junction nodes:

```bash
python junction_nodes/junction1.py
python junction_nodes/junction2.py
python junction_nodes/junction3.py
```
