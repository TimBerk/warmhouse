import uuid

from pydantic import BaseModel, Field
from datetime import datetime

from src.enums import DeviceTypeEnum


class TelemetryDataSchema(BaseModel):
    id: uuid.UUID = Field(...)
    device_id: uuid.UUID = Field(...)
    value: float = Field(...)
    type: DeviceTypeEnum = Field(...)
    is_active: bool = Field(...)
    created_at: datetime = Field(...)


class TelemetryDataKafkaSchema(BaseModel):
    id: uuid.UUID = Field(...)
    device_id: uuid.UUID = Field(...)
    value: float = Field(...)
    type: DeviceTypeEnum = Field(...)
    is_active: bool = Field(...)
    created_at: datetime = Field(...)
