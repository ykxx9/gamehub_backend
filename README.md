# GameHub Backend

REST API backend for the GameHub (Vyntrix) web development capstone project, built with Flask and SQLAlchemy.

## Features
- User registration and login with password hashing (`/register`, `/login`)
- Full CRUD for games (`/games`, `/games/<id>`)
- Game search (`/games/search`) and random game picker (`/games/random`)
- Likes (`/games/<id>/like`) and per-user saved collections (`/games/save`, `/games/saved/<username>`)
- Database seeding (`seed.py`)

## Tech Stack
- Python
- Flask
- Flask-SQLAlchemy (SQLite)
- Flask-CORS
- Gunicorn

## How to Run
```bash
pip install -r requirements.txt
python app.py
```

By default, the server runs locally on `http://127.0.0.1:5000`.
