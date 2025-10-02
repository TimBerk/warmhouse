from src.enums import UserStateEnum, UserRoleEnum


USERS = {
    'user@test.ru': {
        'id': '0fe1250f-6daf-45e5-9874-c696d14b9078',
        'email': 'user@test.ru',
        'first_name': 'Smith',
        'last_name': 'Doe',
        'phone': '+7-900-000-00-00',
        'state': UserStateEnum.active,
        'roles': [UserRoleEnum.client],
    }
}
TOKENS = {
    'user@test.ru': {
        'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.'
        'eyJleHAiOjE0ODUxNDA5ODQsImlhdCI6MTQ4NTEzNzM4NCwiaXNzIjoiYWNtZS5jb20iLCJzdWIiOiIy'
        'OWFjMGMxOC0wYjRhLTQyY2YtODJmYy0wM2Q1NzAzMThhMWQiLCJhcHBsaWNhdGlvbklkIjoiNzkxMDM3'
        'MzQtOTdhYi00ZDFhLWFmMzctZTAwNmQwNWQyOTUyIiwicm9sZXMiOltdfQ.'
        'Mp0Pcwsz5VECK11Kf2ZZNF_SMKu5CgBeLN9ZOP04kZo'
    }
}
