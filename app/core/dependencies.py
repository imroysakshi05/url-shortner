from app.core.config import settings


def get_app_info():
    return {
        "app_name": settings.APP_NAME,
        "version": settings.VERSION,
    }