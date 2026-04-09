# Smart Traffic Signal Monitoring System

## Overview
This project implements a distributed IoT-based traffic monitoring system using ESP32 microcontrollers and socket programming.

It demonstrates:
- Real-time traffic monitoring
- UDP-based communication
- Multi-node distributed architecture
- Performance evaluation under high data rates
- Secure communication using SSL/TLS

---

## Architecture

ESP32 Nodes → UDP → Python Server → Analysis  
                       ↓  
                TCP + SSL (Secure Channel)

---

## Components Used

- ESP32 Development Board
- IR Sensor (LM393)
- LED + 330Ω resistor
- 10kΩ resistor

---

## Hardware Connections

### IR Sensor:
- VCC → 3.3V  
- GND → GND  
- OUT → GPIO 34  

### Pull-up:
- GPIO 34 → 10kΩ → 3.3V  

### LED:
- GPIO 21 → 330Ω → LED (+)  
- LED (–) → GND  

---

## How to Run

### 1. Start UDP Server
```bash
python server/udp_server.py

2. Start fake node:
python server/node_2.py

3. Upload ESP32 code:
esp32/traffic_node.ino

4. Test:
Move hand in front of sensor

---

## Performance Test

python server/stress_test.py

---

## SSL Demo

Start server:
python server/secure_server.py

Run client:
python server/secure_client.py

---

## Features
- Real-time vehicle detection
- Multi-node system
- UDP communication
- Congestion alerts
- LED indicator
- High data rate testing
- SSL secure communication

---

## Concepts
- Client-server model
- UDP vs TCP
- JSON protocol
- Network performance
- SSL/TLS encryption

---