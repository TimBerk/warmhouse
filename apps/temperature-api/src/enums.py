from enum import StrEnum


class LocationEnum(StrEnum):
    livingRoom = 'Living Room'
    bedroom = 'Bedroom'
    kitchen = 'Kitchen'
    unknown = 'Unknown'


class StatusEnum(StrEnum):
    active = 'active'
    inactive = 'inactive'
