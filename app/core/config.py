from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str
    API_V1_STR: str
    GOOGLE_API_KEY: str
    class Config:
        env_file = ".env"
        extra = "ignore"
settings = Settings()