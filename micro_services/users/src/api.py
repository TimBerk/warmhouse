from fastapi import APIRouter, Query, HTTPException
from random import choice

from src.schemas import LoginSchema, TokenSchema, UserSchema
from src.constants import TOKENS, USERS

router = APIRouter()


@router.get('auth/')
async def auth_user(data: LoginSchema) -> TokenSchema:
    token = TOKENS.get(data.login)
    if not token:
        raise HTTPException(status_code=404, detail='User not found')
    return TokenSchema(access_token=token)


@router.get('profile/')
async def get_profile() -> UserSchema:
    user_data = USERS.get(choice([None, 'user@test.ru']))
    if not user_data:
        raise HTTPException(status_code=404, detail='Profile not found')
    return UserSchema.model_validate(user_data)
