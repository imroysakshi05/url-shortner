from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware


from fastapi import FastAPI, Depends
from sqlalchemy import text

from app.db.session import engine

from app.routers.url import router as url_router
from app.routers.admin import router as admin_router

from app.core.dependencies import (
    get_current_user, get_app_info
)
from app.core.middleware import log_request_time
from app.routers.auth import router as auth_router





app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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

@app.get("/me")
def me(
    current_user = Depends(
        get_current_user
    )
):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "role": current_user.role,
    }

app.include_router(url_router)
app.include_router(auth_router)
app.include_router(admin_router)