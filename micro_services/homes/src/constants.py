from src.schemas import AddressSchema, HouseSchema

MOCK_USER = '0fe1250f-6daf-45e5-9874-c696d14b9078'
MOCK_ADDRESSES = [
    AddressSchema(
        id='9addbe52-d5a6-4654-8e7d-afd2503971e2',
        country='Россия',
        city='Москва',
        street='Тверская',
        number='10',
        timezone='Europe/Moscow',
        latitude='55.755826',
        longitude='37.617300',
    ),
    AddressSchema(
        id='89b03e5a-27cd-4748-b040-dbea79d593ef',
        country='Россия',
        city='Санкт-Петербург',
        street='Невский проспект',
        number='25',
        timezone='Europe/Moscow',
        latitude='59.934280',
        longitude='30.335098',
    ),
]
MOCK_HOUSES = [
    HouseSchema(
        id='f45e49a2-8c52-4d99-8840-f38758609090',
        owner_id=MOCK_USER,
        address_id=MOCK_ADDRESSES[0].id,
        name='Квартира на Тверской',
        description='Просторная 3-комнатная квартира в центре Москвы',
    ),
    HouseSchema(
        id='730a2b74-29f0-4070-8378-992d5a890021',
        owner_id=MOCK_USER,
        address_id=MOCK_ADDRESSES[1].id,
        name='Питерская квартира',
        description='Уютная квартира в историческом центре Санкт-Петербурга',
    ),
]

MOCK_ADDRESS_DICT = {addr.id: addr for addr in MOCK_ADDRESSES}
MOCK_HOUSE_DICT = {house.id: house for house in MOCK_HOUSES}
