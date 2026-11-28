from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "Nayya AI"
    environment: str = "development"
    database_url: str = "postgresql+psycopg://nayya:nayya_dev_password@db:5432/nayya"
    upload_dir: str = "uploads"
    max_upload_mb: int = 20
    model_provider: str = "mock"
    model_api_key: str | None = None
    model_name: str = ""
    gnani_api_key: str | None = None
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
