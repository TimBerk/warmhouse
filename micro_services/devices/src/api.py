import uuid

from fastapi import APIRouter, Query, HTTPException

from src.enums import DeviceTypeEnum
from src.schemas import DeviceTypeSchema, DeviceSchema
from src.constants import MOCK_HOUSE_ID, MOCK_DEVICE_TYPES, MOCK_DEVICE_TYPE_DICT, MOCK_DEVICES, MOCK_DEVICES_DICT

device_types_router = APIRouter()
devices_router = APIRouter()


@device_types_router.get('/', response_model=list[DeviceTypeSchema])
async def get_all_device_types(
    is_active: bool | None = Query(None, description='Фильтр по активности'),
    type: DeviceTypeEnum | None = Query(None, description='Фильтр по типу'),
):
    """
    Получить все типы устройств с опциональной фильтрацией
    """
    filtered_types = MOCK_DEVICE_TYPES

    if is_active is not None:
        filtered_types = [dt for dt in filtered_types if dt.is_active == is_active]

    if type is not None:
        filtered_types = [dt for dt in filtered_types if dt.type == type]

    return filtered_types


@device_types_router.get('/{device_type_id}/', response_model=DeviceTypeSchema)
async def get_device_type_by_id(device_type_id: uuid.UUID):
    """
    Получить тип устройства по ID
    """
    device_type = MOCK_DEVICE_TYPES.get(device_type_id)
    if not device_type:
        raise HTTPException(status_code=404, detail='Device type not found')
    return device_type


@devices_router.get('/', response_model=list[DeviceSchema])
async def get_all_devices(
    house_id: uuid.UUID | None = Query(None, description='Фильтр по дому'),
    type_id: uuid.UUID | None = Query(None, description='Фильтр по типу устройства'),
    is_active: bool | None = Query(None, description='Фильтр по активности'),
    skip: int = Query(0, ge=0, description='Пагинация - пропустить записей'),
    limit: int = Query(100, ge=1, le=1000, description='Пагинация - лимит записей'),
):
    """
    Получить все устройства с фильтрацией и пагинацией
    """
    filtered_devices = MOCK_DEVICES

    if house_id is not None:
        filtered_devices = [d for d in filtered_devices if d.house_id == house_id]

    if type_id is not None:
        filtered_devices = [d for d in filtered_devices if d.type_id == type_id]

    if is_active is not None:
        filtered_devices = [d for d in filtered_devices if d.is_active == is_active]

    paginated_devices = filtered_devices[skip : skip + limit]

    return paginated_devices


@devices_router.get('/{device_id}', response_model=DeviceSchema)
async def get_device_by_id(device_id: uuid.UUID):
    """
    Получить устройство по ID
    """
    device = MOCK_DEVICES_DICT.get(device_id)
    if not device:
        raise HTTPException(status_code=404, detail='Device not found')
    return device


@devices_router.get('/serial/{serial_number}', response_model=DeviceSchema)
async def get_device_by_serial_number(serial_number: str):
    """
    Получить устройство по серийному номеру
    """
    for device in MOCK_DEVICES:
        if device.serial_number == serial_number:
            return device
    raise HTTPException(status_code=404, detail='Device not found')


@devices_router.get('/house/{house_id}/', response_model=list[DeviceSchema])
async def get_devices_by_house(
    house_id: uuid.UUID,
    is_active: bool | None = Query(None, description='Фильтр по активности'),
    device_type: DeviceTypeEnum | None = Query(None, description='Фильтр по категории типа'),
):
    """
    Получить все устройства в конкретном доме
    """
    house_devices = [d for d in MOCK_DEVICES if d.house_id == house_id]

    if is_active is not None:
        house_devices = [d for d in house_devices if d.is_active == is_active]

    if device_type is not None:
        house_devices = [
            d
            for d in house_devices
            if MOCK_DEVICES_DICT.get(d.type_id) and MOCK_DEVICES_DICT[d.type_id].type == device_type
        ]

    return house_devices
