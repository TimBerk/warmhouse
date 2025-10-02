import uuid

from fastapi import APIRouter, Query, HTTPException

from src.constants import MOCK_USER, MOCK_ADDRESSES, MOCK_HOUSES, MOCK_ADDRESS_DICT, MOCK_HOUSE_DICT
from src.schemas import AddressSchema, HouseSchema

addresses_router = APIRouter()
houses_router = APIRouter()


@addresses_router.get('/', response_model=list[AddressSchema])
async def get_all_addresses(
    country: str | None = Query(None, description='Фильтр по стране'),
    city: str | None = Query(None, description='Фильтр по городу'),
    timezone: str | None = Query(None, description='Фильтр по часовому поясу'),
    skip: int = Query(0, ge=0, description='Пагинация - пропустить записей'),
    limit: int = Query(100, ge=1, le=1000, description='Пагинация - лимит записей'),
):
    """
    Получить все адреса с фильтрацией
    """
    filtered_addresses = MOCK_ADDRESSES

    if country:
        filtered_addresses = [addr for addr in filtered_addresses if country.lower() in addr.country.lower()]

    if city:
        filtered_addresses = [addr for addr in filtered_addresses if city.lower() in addr.city.lower()]

    if timezone:
        filtered_addresses = [addr for addr in filtered_addresses if addr.timezone == timezone]

    return filtered_addresses[skip : skip + limit]


@addresses_router.get('/{address_id}', response_model=AddressSchema)
async def get_address_by_id(address_id: uuid.UUID):
    """
    Получить адрес по ID
    """
    address = MOCK_ADDRESS_DICT.get(address_id)
    if not address:
        raise HTTPException(status_code=404, detail='Address not found')
    return address


@houses_router.get('/', response_model=list[HouseSchema])
async def get_all_houses(
    owner_id: uuid.UUID | None = Query(None, description='Фильтр по владельцу'),
    address_id: uuid.UUID | None = Query(None, description='Фильтр по адресу'),
    skip: int = Query(0, ge=0, description='Пагинация - пропустить записей'),
    limit: int = Query(100, ge=1, le=1000, description='Пагинация - лимит записей'),
):
    """
    Получить все дома с фильтрацией
    """
    filtered_houses = MOCK_HOUSES

    if owner_id:
        filtered_houses = [house for house in filtered_houses if house.owner_id == owner_id]

    if address_id:
        filtered_houses = [house for house in filtered_houses if house.address_id == address_id]

    return filtered_houses[skip : skip + limit]


@houses_router.get('/{house_id}', response_model=HouseSchema)
async def get_house_by_id(house_id: uuid.UUID):
    """
    Получить дом по ID
    """
    house = MOCK_HOUSE_DICT.get(house_id)
    if not house:
        raise HTTPException(status_code=404, detail='House not found')
    return house
