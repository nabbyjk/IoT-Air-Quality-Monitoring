import json
import requests
import paho.mqtt.client as mqtt

# MQTT Configuration
MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_TOPIC = "iot/airquality"

# Mobius Configuration
MOBIUS_URL = "http://localhost:7579/Mobius/AirQualityApp/data"
MOBIUS_ORIGIN = "CAdmin"


def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to MQTT broker!")
        client.subscribe(MQTT_TOPIC)
        print(f"Subscribed to topic: {MQTT_TOPIC}")
    else:
        print(f"MQTT connection failed: {rc}")


def on_message(client, userdata, msg):
    payload = msg.payload.decode()
    print(f"MQTT received: {payload}")

    data = {
        "m2m:cin": {
            "con": payload
        }
    }

    headers = {
        "X-M2M-RI": "mqttbridge001",
        "X-M2M-Origin": MOBIUS_ORIGIN,
        "Content-Type": "application/json;ty=4",
        "Accept": "application/json"
    }

    try:
        response = requests.post(
            MOBIUS_URL,
            headers=headers,
            json=data,
            timeout=10
        )

        print("Mobius response:", response.status_code)
        print(response.text)

    except requests.RequestException as error:
        print("Mobius connection error:", error)


client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION1,
    client_id="MQTT_Mobius_Bridge"
)

client.on_connect = on_connect
client.on_message = on_message

print("Starting MQTT-to-Mobius Bridge...")

client.connect(MQTT_BROKER, MQTT_PORT, 60)
client.loop_forever()
