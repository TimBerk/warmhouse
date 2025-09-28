from src.enums import DeviceTypeEnum
from src.schemas import DeviceTypeSchema, DeviceSchema


MOCK_HOUSE_ID = 'f45e49a2-8c52-4d99-8840-f38758609090'
MOCK_DEVICE_TYPES = [
    DeviceTypeSchema(
        id='4c043ebb-2908-4931-aa6a-741278ce104d',
        name='Temperature Sensor',
        type=DeviceTypeEnum.temperature,
        is_active=True,
    ),
    DeviceTypeSchema(
        id='3306a455-488a-4e00-9d22-b83ea3837534', name='Motion Detector', type=DeviceTypeEnum.motion, is_active=True
    ),
    DeviceTypeSchema(
        id='49ea3de0-0f4c-408f-b8f3-7decba8c132c', name='Smart Light Bulb', type=DeviceTypeEnum.light, is_active=True
    ),
]
MOCK_DEVICE_TYPE_DICT = {dt.id: dt for dt in MOCK_DEVICE_TYPES}

MOCK_DEVICES = [
    DeviceSchema(
        id='1b9d070a-39bb-4070-975f-ef3be38bb8b1',
        type_id=MOCK_DEVICE_TYPES[0].id,
        house_id=MOCK_HOUSE_ID,
        serial_number='TS-001-2024-001',
        name='Гостиная - Датчик температуры',
        is_active=True,
    ),
    DeviceSchema(
        id='fb55b30e-6f06-4443-aad5-222236491661',
        type_id=MOCK_DEVICE_TYPES[1].id,
        house_id=MOCK_HOUSE_ID,
        serial_number='MD-001-2024-001',
        name='Прихожая - Датчик движения',
        is_active=True,
    ),
    DeviceSchema(
        id='1d957071-9e0d-4e4d-9f10-777785d087c6',
        type_id=MOCK_DEVICE_TYPES[2].id,
        house_id=MOCK_HOUSE_ID,
        serial_number='HS-001-2024-001',
        name='Ванная - Датчик влажности',
        is_active=True,
    ),
]
MOCK_DEVICES_DICT = {dt.id: dt for dt in MOCK_DEVICES}
