# Doctor Connect

A web application for managing doctor appointments and patient records.

## Features
- User Authentication (Login/Signup)
- Appointment Management
- Doctor Profiles
- Patient Records

## Setup Instructions

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up MongoDB:
- Install MongoDB on your system
- Create a database named 'doctor_connect'

4. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

5. Create a superuser:
```bash
python manage.py createsuperuser
```

6. Run the development server:
```bash
python manage.py runserver
```

The application will be available at http://localhost:8000 