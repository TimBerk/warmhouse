from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_HOST: str = 'localhost'
    APP_PORT: int = 8082

    class Config:
        env_file = '.env'


settings = Settings()
