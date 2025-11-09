# Backend Directory

This directory contains the Django project for the Smart Farming system.

## Structure

```
backend/
├── SmartFarm/          # Django project root
│   ├── manage.py
│   ├── SmartFarm/      # Project settings
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── farm/           # Main Django app
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── templates/
│   ├── static/         # Static files
│   ├── db.sqlite3      # Database
│   └── venv/           # Virtual environment
└── README.md
```

## Features

- **Dashboard**: Main control panel for the smart farm
- **Irrigation Management**: Control irrigation valves and motors
- **Plant Observer**: AI-based plant monitoring and disease detection
- **REST API**: API endpoints for IoT devices and frontend
- **Admin Panel**: Django admin for data management

## Setup

1. Navigate to `backend/SmartFarm/`
2. Activate virtual environment: `source venv/Scripts/activate` (Windows) or `source venv/bin/activate` (Linux/Mac)
3. Install dependencies: `pip install django`
4. Run migrations: `python manage.py migrate`
5. Create superuser: `python manage.py createsuperuser`
6. Run server: `python manage.py runserver`

## API Endpoints

- `/` - Dashboard
- `/irrigation/` - Irrigation management
- `/observer/` - Plant observer
- `/admin/` - Admin panel
- `/api/` - REST API (to be implemented)

