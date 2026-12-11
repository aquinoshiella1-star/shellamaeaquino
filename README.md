
cd "C:\Users\ARMAND\Downloads\SMA_Django_COMBINED_CRUD\SMA_Django"
git add .
git commit -m "add my name"
git push
python manage.py runserver
knkkn
# SMA_Django — Student and Teacher CRUD System

One Django project containing both Student and Teacher CRUD modules, using one database.

## Features
- Student records: create, list/search/filter, update, delete.
- Teacher records: create, list/search/filter, update, delete.
- Shared Django admin and PostgreSQL database.
- Bootstrap-based interface and pagination.

## Local setup (PowerShell)

```powershell
py -3.13 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py check
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/

By default, local development uses SQLite so the project can be tested immediately.
To use local PostgreSQL instead, edit `.env`, uncomment `DATABASE_URL`, and set your
PostgreSQL database name and password. Never commit `.env`.

## Run automated tests

```powershell
python manage.py test
```

## GitHub and Render
Upload the contents of this folder to a GitHub repository named `SMA_Django`.
Then create a Render Blueprint from that repository. `render.yaml` provisions a
PostgreSQL database and configures the web service. Do not commit `.env` or passwords.
