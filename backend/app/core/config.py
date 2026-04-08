from pydantic import BaseSettings

class Settings(BaseSettings):
    mongodb_url: str = "mongodb://localhost:27017"
    openai_api_key: str
    database_name: str = "adaptive_learning"
    # Add other configuration variables as needed

    class Config:
        env_file = ".env"

settings = Settings()