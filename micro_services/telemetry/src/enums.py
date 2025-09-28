from enum import StrEnum


class DeviceTypeEnum(StrEnum):
    motion = 'motion'
    smoke = 'smoke'
    gas_leak = 'gas_leak'
    light = 'light'
    humidity = 'humidity'
    temperature = 'temperature'
    water_leak = 'water_leak'
    contract = 'contract'
    pressure = 'pressure'
    stream = 'stream'
