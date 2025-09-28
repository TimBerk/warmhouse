from fastapi import APIRouter, Query

from src.enums import LocationEnum
from src.use_cases import TemperatureUseCase
from src.schemas import TemperatureResponse

router = APIRouter()


@router.get('/temperature/{sensor_id}')
async def get_temperature(
    sensor_id: int,
    location: LocationEnum | None = Query(None, description='Location in the SmartHome'),
) -> TemperatureResponse:
    use_case = TemperatureUseCase(sensor_id, location)
    return use_case.execute()
