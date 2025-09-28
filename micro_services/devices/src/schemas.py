import uuid

from pydantic import BaseModel, Field
from datetime import datetime, timezone

from src.enums import DeviceTypeEnum


class DeviceTypeSchema(BaseModel):
    id: uuid.UUID = Field(
        ...,
    )
    name: str = Field(
        ...,
    )
    type: DeviceTypeEnum = Field(
        ...,
    )
    is_active: bool = Field(
        ...,
    )


class DeviceSchema(BaseModel):
    id: uuid.UUID = Field(
        ...,
    )
    type_id: uuid.UUID = Field(
        ...,
    )
    house_id: uuid.UUID = Field(
        ...,
    )
    serial_number: str = Field(
        ...,
    )
    name: str = Field(
        ...,
    )
    is_active: bool = Field(
        ...,
    )
