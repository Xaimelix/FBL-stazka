import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key")
    TITLE = os.environ.get("APP_TITLE", "Т2 | Новые герои")

