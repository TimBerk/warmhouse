import uuid

from pydantic import BaseModel, Field
from datetime import datetime, timezone

from src.enums import UserRoleEnum, UserStateEnum


class LoginSchema(BaseModel):
    login: str = Field(
        ...,
    )
    password: str = Field(
        ...,
    )


class TokenSchema(BaseModel):
    access_token: str = Field(
        ...,
    )


class UserSchema(BaseModel):
    id: uuid.UUID = Field(
        ...,
    )
    email: str = Field(
        ...,
    )
    first_name: str = Field(
        ...,
    )
    last_name: str = Field(
        ...,
    )
    phone: str | None = Field(
        ...,
    )
    state: UserStateEnum = Field(
        ...,
    )
    roles: list[UserRoleEnum] = Field(
        ...,
    )
