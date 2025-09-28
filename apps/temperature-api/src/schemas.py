from pydantic import BaseModel, Field
from datetime import datetime, timezone

from src.enums import LocationEnum, StatusEnum


class TemperatureResponse(BaseModel):
    value: float = Field(..., description='Температурное значение')
    unit: str = Field(..., description='Единица измерения температуры')
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        description='Временная метка измерения в UTC',
    )
    location: LocationEnum = Field(..., description='Местоположение датчика')
    status: StatusEnum = Field(..., description='Статус датчика')
    sensor_id: str = Field(..., description='Идентификатор датчика')
    sensor_type: str = Field(..., description='Тип датчика')
    description: str | None = Field(None, description='Описание датчика')
