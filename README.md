# IoT-Based Indoor Air Quality Monitoring System

## 1. Project Overview

This project aims to develop an IoT-based Indoor Air Quality Monitoring System using ESP32 microcontrollers and environmental sensors.

The system will monitor indoor air quality by collecting temperature, humidity, and air quality data. The collected data will be transmitted through MQTT and stored in the Mobius oneM2M platform.

## 2. Objectives

- Monitor indoor temperature and humidity.
- Monitor indoor air quality using gas sensors.
- Transmit sensor data using MQTT communication.
- Store and manage collected data using Mobius.
- Develop an IoT monitoring system for indoor environments.

## 3. Hardware Requirements

| Component | Quantity |
|---|---:|
| ESP32 DevKit V1 | 2 |
| DHT22 Sensor | 2 |
| MQ-135 Sensor | 2 |
| Breadboard | 2 |
| Jumper Wires | As required |
| Resistors | As required |

## 4. Software and Technologies

- Arduino IDE
- Python
- MQTT (Mosquitto)
- Mobius oneM2M Platform
- MySQL
- Ubuntu Server
- VMware Workstation
- GitHub

## 5. System Architecture

ESP32 → Wi-Fi → MQTT Broker (Mosquitto) → Python MQTT-to-Mobius Bridge → Mobius CSE → MySQL Database

## 6. Project Progress

### Completed
- [x] ESP32 setup and configuration
- [x] ESP32 Wi-Fi connectivity test
- [x] MQTT broker installation and configuration
- [x] ESP32-to-MQTT communication test
- [x] Mobius CSE installation and configuration
- [x] Creation of Mobius Application Entity and Container
- [x] Python MQTT-to-Mobius bridge implementation
- [x] Successful MQTT message transmission to Mobius
- [x] GitHub repository setup

### Pending
- [ ] DHT22 sensor integration
- [ ] MQ-135 sensor integration
- [ ] Sensor data calibration and testing
- [ ] Real-time environmental data collection
- [ ] Integration of both ESP32 devices
- [ ] Data visualization and monitoring

## 7. Repository Structure

```text
IoT-Air-Quality-Monitoring/
├── Arduino/
│   └── ESP32_MQTT_Test/
│       └── ESP32_MQTT_Test.ino
├── Python/
│   └── mqtt_to_mobius.py
└── README.md
```

## 8. Notes

The current MQTT communication test uses sample messages from ESP32. Actual temperature, humidity, and air quality readings will be integrated after the sensors are available.

---

**Project:** IoT-Based Indoor Air Quality Monitoring System
