from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str
    REDIS_URL: str

    APP_NAME: str = "URL Shortener"
    VERSION: str = "1.0.0"

    class Config:
        env_file = ".env"


settings = Settings()