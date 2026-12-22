#include <WiFi.h>
#include <PubSubClient.h>

// Wi-Fi Configuration
const char* ssid = "rushiros_2.4G";
const char* password = "Jpa1077wtv5031";

// MQTT Broker (Ubuntu VM IP)
const char* mqtt_server = "192.168.100.113";

WiFiClient espClient;
PubSubClient client(espClient);

void setup_wifi() {
  Serial.print("Connecting to WiFi");

  WiFi.begin(ssid, password);

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println("\nWiFi connected!");

  Serial.print("ESP32 IP: ");
  Serial.println(WiFi.localIP());
}

void reconnect() {
  while (!client.connected()) {
    Serial.print("Connecting to MQTT...");

    if (client.connect("ESP32_AirQuality")) {
      Serial.println("connected!");
    } else {
      Serial.print("failed, state=");
      Serial.println(client.state());
      delay(3000);
    }
  }
}

void setup() {
  Serial.begin(115200);

  setup_wifi();

  client.setServer(mqtt_server, 1883);
}

void loop() {
  if (!client.connected()) {
    reconnect();
  }

  client.loop();

  static unsigned long lastMsg = 0;

  if (millis() - lastMsg > 5000) {
    lastMsg = millis();

    if (client.publish("iot/airquality", "Hello from ESP32!")) {
      Serial.println("MQTT message published successfully!");
    } else {
      Serial.println("MQTT publish failed!");
    }
  }
}
