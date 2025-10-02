import uvicorn
from fastapi import FastAPI

from src.settings import settings
from src.api import router

app = FastAPI()
app.include_router(router, prefix='/api/v1', tags=['users'])


if __name__ == '__main__':
    uvicorn.run(app, host=settings.APP_HOST, port=settings.PORT)
