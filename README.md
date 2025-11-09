# SmartFarmingAI

A comprehensive smart agriculture system integrating IoT sensors, AI-powered plant monitoring, automated irrigation, and solar power management.

## Project Structure

```
SmartFarmingAI/
├── backend/          # Django project
├── ai_model/         # AI training notebook & model files
├── esp32_code/       # IoT code for sensors & LED
└── frontend/         # (optional) dashboard using HTML/React
```

## Features

### 🌱 Smart Agriculture System
- **Automated Irrigation**: Soil moisture-based irrigation control
- **Plant Monitoring**: AI-powered disease and pest detection
- **Solar Power Management**: Distributed solar power generation tracking
- **Real-time Dashboard**: Web-based control and monitoring interface

### 🔧 Components

1. **Backend (Django)**
   - RESTful API for IoT communication
   - Database management
   - Admin panel
   - Real-time dashboard

2. **AI Model**
   - Plant disease detection
   - Pest identification
   - Nutrient deficiency analysis
   - Image processing from CCTV cameras

3. **ESP32 IoT Code**
   - Sensor data collection
   - Actuator control (valves, motors)
   - WiFi/MQTT communication
   - LED status indicators

4. **Frontend (Optional)**
   - Modern React-based dashboard
   - Real-time data visualization
   - Mobile-responsive design

## Quick Start

### Backend Setup
```bash
cd backend/SmartFarm
source venv/Scripts/activate  # Windows
# or
source venv/bin/activate      # Linux/Mac
pip install django
python manage.py migrate
python manage.py runserver
```

### Access the Dashboard
- Open `http://127.0.0.1:8000/` in your browser
- Admin panel: `http://127.0.0.1:8000/admin/`

## System Architecture

1. **Solar Power System**: Distributed PV panels generating electricity
2. **Irrigation System**: Automated and manual irrigation control
3. **Sensor Network**: Soil moisture, water level, and environmental sensors
4. **AI Monitoring**: CCTV-based plant health monitoring
5. **Control System**: Centralized IoT-based control architecture

## Documentation

- [Backend Documentation](backend/README.md)
- [AI Model Documentation](ai_model/README.md)
- [ESP32 Code Documentation](esp32_code/README.md)
- [Frontend Documentation](frontend/README.md)

## License

This project is part of a smart agriculture research and development initiative.

