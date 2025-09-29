from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal
class Settings(BaseSettings):
    app_name: str = "Home Inventory API"
    debug: bool = True
        # add this line so APP_ENV from .env is accepted
    app_env: Literal["local", "dev", "test", "prod"] = "local"
    # Tells Pydantic to read from .env if present
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8", 
        extra="ignore") # <- prevents crashes on unrelated keys

# Instantiate settings once, so the rest of the app can import
settings = Settings()