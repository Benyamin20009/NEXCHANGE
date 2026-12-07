import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    bot_token: str = ""
    admin_telegram_id: int = 0
    database_url: str = "sqlite:///./nexchange_demo.db"
    app_name: str = "NEXCHANGE Demo"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
