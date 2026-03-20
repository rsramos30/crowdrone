# Backend

FastAPI API for the UAV-only bovine re-identification research app.

## Local setup

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -e .[dev]
uvicorn src.main:app --reload
```

## Tests

```bash
pytest
```

