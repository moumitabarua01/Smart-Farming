# ESP32 Code Directory

This directory contains IoT code for sensors and LED control on ESP32 microcontrollers.

## Contents

- **Sensor Code**: Code for reading soil moisture sensors, water level sensors, etc.
- **Actuator Control**: Code for controlling solenoid valves, motors, and LEDs
- **Communication**: WiFi/MQTT code for IoT communication
- **Configuration**: Device configuration files

## Hardware Components

- **Soil Moisture Sensors**: Read moisture levels from crop plots
- **Water Level Sensor**: Monitor central pipeline water level
- **Solenoid Valves**: Control irrigation valves
- **Deep Well Motor**: Control water pump
- **LED Indicators**: Status indicators for system state

## Communication Protocol

- Uses MQTT or HTTP REST API to communicate with Django backend
- Real-time sensor data transmission
- Command reception for actuator control

## Setup

1. Install Arduino IDE or PlatformIO
2. Configure WiFi credentials
3. Set backend server URL
4. Upload code to ESP32 devices

