# Expense Tracker

A web app to track personal expenses, with charts, a monthly budget and a REST API. Built with Django and PostgreSQL.

## Features
- Signup, login and logout (each user sees only their own data)
- Add, edit and delete expenses
- Filter by category, total spent
- Charts: spending by category and monthly spending (Chart.js)
- Monthly budget with progress bar and limit warning
- Export expenses to CSV
- REST API with JWT authentication (Django REST Framework)

## Tech Stack
- Python, Django, Django REST Framework, SimpleJWT
- PostgreSQL
- HTML, CSS, Bootstrap 5, JavaScript, Chart.js

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/token/ | Get access and refresh tokens |
| POST | /api/token/refresh/ | Get a new access token |
| GET | /api/expenses/ | List your expenses |
| POST | /api/expenses/ | Create an expense |
| GET, PUT, PATCH, DELETE | /api/expenses/id/ | Read, update or delete one expense |

Send the token in the header: `Authorization: Bearer <access_token>`

## Setup

1. Clone the repo
```
git clone https://github.com/Kulanthai27/expense-tracker-django.git
cd expense-tracker-django
```

2. Create and activate a virtual environment
```
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies
```
pip install -r requirements.txt
```

4. Create a PostgreSQL database named `expensetracker_db`

5. Copy `.env.example` to `.env` and fill in your values

6. Run migrations and start the server
```
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Live Demo


## Screenshots
