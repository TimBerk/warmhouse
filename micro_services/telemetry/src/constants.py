from datetime import datetime

from src.enums import DeviceTypeEnum
from src.schemas import TelemetryDataSchema


MOCK_TELEMETRY_DATA = [
    TelemetryDataSchema(
        id='88957f17-b8c1-4a1b-8970-40939edc7699',
        device_id='1b9d070a-39bb-4070-975f-ef3be38bb8b1',
        value=21.0,
        type=DeviceTypeEnum.temperature,
        is_active=True,
        created_at=datetime(2024, 1, 15, 8, 30, 0),
    ),
    TelemetryDataSchema(
        id='c0e18800-ced3-4695-8e6a-fc499ed962e7',
        device_id='fb55b30e-6f06-4443-aad5-222236491661',
        value=0.0,
        type=DeviceTypeEnum.motion,
        is_active=True,
        created_at=datetime(2024, 1, 15, 8, 35, 0),
    ),
    TelemetryDataSchema(
        id='a1282187-feb5-41a2-9056-8224a61e3fb4',
        device_id='1d957071-9e0d-4e4d-9f10-777785d087c6',
        value=1.0,
        type=DeviceTypeEnum.humidity,
        is_active=True,
        created_at=datetime(2024, 1, 15, 18, 20, 0),
    ),
]

MOCK_TELEMETRY_DICT = {td.id: td for td in MOCK_TELEMETRY_DATA}
MOCK_DEVICES_DICT = {td.id: td for td in MOCK_TELEMETRY_DATA}
