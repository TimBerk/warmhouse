import uvicorn
from fastapi import FastAPI

from src.settings import settings
from src.api import devices_router, device_types_router

app = FastAPI()
app.include_router(device_types_router, prefix='/api/v1/device-types', tags=['device-types'])
app.include_router(devices_router, prefix='/api/v1/devices', tags=['devices'])


if __name__ == '__main__':
    uvicorn.run(app, host=settings.APP_HOST, port=settings.PORT)
