# Vyntrix (GameHub): Backend

**Live website:** https://ykxx9.github.io/gamehub_frontend/home.html  
**Live API:** https://gamehub-backend-h1mk.onrender.com

_Hosted on Render's free plan, so the first load can take about a minute._

REST API for Vyntrix, a game discovery site we built as a web development capstone. The website is in [gamehub_frontend](https://github.com/ykxx9/gamehub_frontend).

## Demo login

| Role | Email | Password |
|---|---|---|
| User | `demo@gamehub.local` | `demo123` |

## Features

- Register and login (hashed passwords, signed token)
- List, search and random game
- Add games, and edit or delete only your own
- Likes and saved collections
- Sample games and a demo account on first run

## Built with

Python, Flask, Flask-SQLAlchemy, SQLite, Flask-CORS

## Run locally

```bash
git clone https://github.com/ykxx9/gamehub_backend.git
cd gamehub_backend
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:6090

## API

| Method | Path | Login needed |
|---|---|---|
| POST | `/register`, `/login` | No |
| GET | `/games`, `/games/<id>`, `/games/search?q=`, `/games/random` | No |
| POST | `/games/<id>/like` | No |
| POST, PUT, DELETE | `/games`, `/games/<id>` | Yes (owner for PUT/DELETE) |
| POST, GET, DELETE | `/games/save`, `/games/saved/<user>`, `/games/save/<id>/<user>` | Yes |

Send `Authorization: Bearer <token>` using the token returned by `/login`.

## Good to know

- This is a demo. Data is stored in SQLite and resets when the app is redeployed.
