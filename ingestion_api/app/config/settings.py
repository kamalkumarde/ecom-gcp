import os
from pydantic_settings import BaseSettings

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
ENV_PATH = os.path.join(BASE_DIR, ".env")

class Settings(BaseSettings):
    PROJECT_ID: str
    ORDERS_TOPIC: str
    EVENTS_TOPIC: str

    class Config:
        env_file = ENV_PATH
        extra = "allow"

settings = Settings()
