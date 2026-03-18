# Analog

Backend-first MVP scaffold for a trust-based anti-loneliness app.

## Stack
- FastAPI
- Pydantic
- Uvicorn

## Run locally
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Database
The backend is set up for SQLAlchemy and Alembic-backed PostgreSQL.

Set `DATABASE_URL` in `.env`, for example:

```env
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/analog
```

SQLite can also be used for local development:

```env
DATABASE_URL=sqlite:///./analog.db
```

## API docs
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Run tests
```bash
.venv314\Scripts\python.exe -m unittest discover -s tests -v
```
