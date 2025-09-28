import uvicorn
from fastapi import FastAPI

from src.settings import settings
from src.api import addresses_router, houses_router

app = FastAPI()
app.include_router(addresses_router, prefix='/api/v1/addresses', tags=['addresses'])
app.include_router(houses_router, prefix='/api/v1/houses', tags=['houses'])


if __name__ == '__main__':
    uvicorn.run(app, host=settings.APP_HOST, port=settings.PORT)
