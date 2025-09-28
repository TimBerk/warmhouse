from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_HOST: str = 'localhost'
    APP_PORT: int = 8083

    KAFKA_HOST: str = 'localhost'
    KAFKA_PORT: int = 9001

    class Config:
        env_file = '.env'


settings = Settings()
