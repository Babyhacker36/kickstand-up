# Kickstand Up

Find a last-minute motorcycle group ride, or post your own.

![Kickstand Up showing a ride with two riders](docs/screenshot.png)

| Layer | Tech | Status |
| --- | --- | --- |
| REST API | Python, FastAPI | working |
| Database | SQLite for local development, through SQLAlchemy | working |
| Tests | pytest | 7 passing |
| Frontend | Angular, TypeScript | working |

## Run the API

```bash
cd api
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```

Open http://localhost:8001/docs to try every endpoint in the browser.

## Run the frontend

Keep the API running, and use a second terminal:

```bash
cd frontend
npm install
npm start
```

Open http://localhost:4200.

## Run the tests

```bash
cd api
source .venv/bin/activate
python -m pytest
```

## Credits

Header photo: [Motorcycle Travel](https://stocksnap.io/photo/motorcycle-travel-S0JYPXGY70) by Benjamin Voros (CC0).
Tab icon: Material Design Icons (Apache 2.0).
