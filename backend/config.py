from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    GROQ_API_KEY: str
    QDRANT_URL: str
    QDRANT_API_KEY: str
    APP_SECRET_KEY: str
    PARTNER_API_KEYS: str = ""

    model_config = SettingsConfigDict(env_file=".env" , extra="ignore")

settings = Settings()