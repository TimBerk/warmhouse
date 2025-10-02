from random import uniform

from src.settings import settings
from src.enums import LocationEnum, StatusEnum
from src.schemas import TemperatureResponse


class TemperatureUseCase:
    def __init__(self, sensor_id: int, location: LocationEnum | None) -> None:
        self.sensor_id = sensor_id
        self.location = location

    def execute(self) -> float:
        if not self.sensor_id:
            self._fill_sensor_by_location()

        if not self.location:
            self._fill_location_by_sensor_id()

        temperature = round(uniform(settings.low_temperature, settings.high_temperature), 2)

        return TemperatureResponse(
            value=temperature,
            unit='celsius',
            location=self.location,
            status=StatusEnum.active,
            sensor_id=str(self.sensor_id),
            sensor_type=f'DS{self.sensor_id}',
        )

    def _fill_location_by_sensor_id(self) -> None:
        """Заполнение локации по значению SensorID"""

        match self.sensor_id:
            case 1:
                self.location = LocationEnum.livingRoom
            case 2:
                self.location = LocationEnum.bedroom
            case 3:
                self.location = LocationEnum.kitchen
            case _:
                self.location = LocationEnum.unknown

    def _fill_sensor_by_location(self) -> None:
        """Заполнение SensorID по значению локации"""

        match self.location:
            case LocationEnum.livingRoom:
                self.sensor_id = 1
            case LocationEnum.livingRoom:
                self.sensor_id = 2
            case LocationEnum.livingRoom:
                self.sensor_id = 3
            case _:
                self.sensor_id = 0
