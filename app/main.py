from fastapi import FastAPI
from sqlalchemy import text

from app.db.session import engine

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/db-check")
def db_check():
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))

    return {"database": "connected"}