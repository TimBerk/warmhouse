from enum import StrEnum


class UserStateEnum(StrEnum):
    pending = 'pending'
    active = 'active'
    inactive = 'inactive'
    deleted = 'deleted'
    blocked = 'blocked'


class UserRoleEnum(StrEnum):
    client = 'client'
    manager = 'manager'
    service = 'service'
