from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_env: str = 'development'
    app_host:str = '0.0.0.0'
    app_port:int = 8000
    base_url:str = 'http://localhost:8000'

    database_url:str

    redis_url: str = 'redis://localhost:6379/0'

    jwt_secret: str
    jwt_algorithm: str = 'HS256'
    access_token_expires_minutes: int = 15
    refresh_token_expires_days: int = 7

    celery_broker_url: str = 'redis://localhost:6379/1'
    celery_result_backend: str = 'redis://localhost:6379/1'

    model_config = SettingsConfigDict(
        env_file = '.env',
        env_file_encoding = 'utf-8',
        case_sensitive = False,
    )

settings = Settings()