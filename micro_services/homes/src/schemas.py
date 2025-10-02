import uuid

from pydantic import BaseModel, Field
from datetime import datetime, timezone


class AddressSchema(BaseModel):
    id: uuid.UUID = Field(
        ...,
    )
    country: str = Field(
        ...,
    )
    city: str = Field(
        ...,
    )
    street: str = Field(
        ...,
    )
    number: str = Field(
        ...,
    )
    timezone: str = Field(
        ...,
    )
    latitude: str = Field(
        ...,
    )
    longitude: str = Field(
        ...,
    )


class HouseSchema(BaseModel):
    id: uuid.UUID = Field(
        ...,
    )
    owner_id: uuid.UUID = Field(
        ...,
    )
    address_id: uuid.UUID = Field(
        ...,
    )
    name: str = Field(
        ...,
    )
    description: str | None = Field(
        ...,
    )
