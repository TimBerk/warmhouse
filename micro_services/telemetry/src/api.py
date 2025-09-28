import uuid
from datetime import datetime
from fastapi import APIRouter, Query, HTTPException

from src.enums import DeviceTypeEnum
from src.schemas import TelemetryDataSchema
from src.constants import MOCK_TELEMETRY_DATA, MOCK_TELEMETRY_DICT, MOCK_DEVICES_DICT

router = APIRouter()


@router.get('/', response_model=list[TelemetryDataSchema])
async def get_all_telemetry(
    device_id: uuid.UUID | None = Query(None, description='Фильтр по устройству'),
    type: DeviceTypeEnum | None = Query(None, description='Фильтр по типу данных'),
    is_active: bool | None = Query(None, description='Фильтр по активности'),
    start_date: datetime | None = Query(None, description='Начальная дата'),
    end_date: datetime | None = Query(None, description='Конечная дата'),
    skip: int = Query(0, ge=0, description='Пагинация - пропустить записей'),
    limit: int = Query(100, ge=1, le=10000, description='Пагинация - лимит записей'),
):
    """
    Получить все телеметрические данные с фильтрацией
    """
    filtered_data = MOCK_TELEMETRY_DATA

    if device_id:
        filtered_data = [td for td in filtered_data if td.device_id == device_id]

    if type:
        filtered_data = [td for td in filtered_data if td.type == type]

    if is_active is not None:
        filtered_data = [td for td in filtered_data if td.is_active == is_active]

    if start_date:
        filtered_data = [td for td in filtered_data if td.created_at >= start_date]

    if end_date:
        filtered_data = [td for td in filtered_data if td.created_at <= end_date]

    # Сортируем по времени (новые сначала)
    filtered_data.sort(key=lambda x: x.created_at, reverse=True)

    return filtered_data[skip : skip + limit]


@router.get('/{telemetry_id}', response_model=TelemetryDataSchema)
async def get_telemetry_by_id(telemetry_id: uuid.UUID):
    """
    Получить телеметрические данные по ID
    """
    telemetry = MOCK_TELEMETRY_DICT.get(telemetry_id)
    if not telemetry:
        raise HTTPException(status_code=404, detail='Telemetry data not found')
    return TelemetryDataSchema.model_validate(telemetry)
