from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_HOST: str = 'localhost'
    APP_PORT: int = 8081

    low_temperature: float = -20
    high_temperature: float = 45

    class Config:
        env_file = '.env'


settings = Settings()
