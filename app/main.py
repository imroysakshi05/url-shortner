from fastapi import FastAPI
from sqlalchemy import text

from app.db.session import engine

from app.routers.url import router as url_router

from fastapi import Depends
from app.core.dependencies import get_app_info
from app.core.middleware import log_request_time

app = FastAPI()

app.middleware("http")(
    log_request_time
)

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/db-check")
def db_check():
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))

    return {
        "database": "connected"
    }

@app.get("/info")
def info(
    app_info=Depends(get_app_info)
):
    return app_info

app.include_router(url_router)