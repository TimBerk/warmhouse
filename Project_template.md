# Задание 1. **Анализ и планирование**

### 1. Описание функциональности монолитного приложения

**Управление отоплением:**

- Пользователи могут устанавливать необходимое значение температуры у датчика
- Система поддерживает возможность добавления, редактирования и удаления датчика

**Мониторинг температуры:**

- Пользователи могут отслеживать список датчиков
- Система поддерживает поиск по локации и идентификатору сенсора

### 2. Анализ архитектуры монолитного приложения

**Язык программирования**: Go

**База данных**: PostgreSQL

**Архитектура**: Монолитная, все компоненты системы (обработка запросов, бизнес-логика, работа с данными) находятся в рамках одного приложения.

**Взаимодействие**: Синхронное, запросы обрабатываются последовательно.

**Масштабируемость**: Ограничена, так как монолит сложно масштабировать по частям.

**Развертывание**: Требует остановки всего приложения.

### 3. Определение доменов и границы контекстов

* домен «Управление Устройствами»
* домен «Управление Пользователями»
* домен «Управление Домами»
* домен «Управление Телеметрией

### 4. Проблемы монолитного решения

- Единая точка отказа - падение одного компонента может привести к падению всей системы;
- Единая база данных - создает bottleneck;
- Общие процессы деплоя - все компоненты будут ждать самого медленного;
- Медленная реакция на изменения рынка - долгий цикл разработки новых фич;
- Невозможность горизонтального масштабирования отдельных компонентов.


*Если вы считаете, что текущее решение не вызывает проблем, аргументируйте свою позицию.*

Но текущее решение прекрасно подойдет для MVP и проверки гипотезы насколько функционал востребован на рынке.

### 5. Визуализация контекста системы—диаграмма С4

**Диаграмма контекста (System Context)**

<img src="./schemas/as-is/SystemContext.svg">

**Диаграмма контейнеров (Containers)**

<img src="./schemas/as-is/Container.svg">

**Диаграмма компонентов (Components)**

<img src="./schemas/as-is/ComponentServer.svg">

<img src="./schemas/as-is/ComponentAPI.svg">

**Диаграмма кода (Code)**

```mermaid
classDiagram

class DB {
  Pool Pool

  + Close()
  + GetSensors(Context ctx)
  + GetSensorByID(Context ctx, int id)
}

class TemperatureService {
  <<service>>
  string BaseURL
  http.Client HTTPClient

  + GetTemperature(string location)
  + GetTemperatureByID(strig sensorID)
}

class SensorHandler {
  DB DB
  TemperatureService TemperatureService

  + RegisterRoutes(RouterGroup router)
  + GetSensors(Context c)
  + GetSensorByID(Context c)
  + GetTemperatureByLocation(Context c)
  + CreateSensor(Context c)
  + UpdateSensor(Context c)
  + DeleteSensor(Context c)
  + UpdateSensorValue(Context c)
}

SensorHandler --> DB
SensorHandler --> TemperatureService
```

# Задание 2. **Проектирование микросервисной архитектуры**

**Диаграмма контейнеров (System Context)**

<img src="./schemas/to-be/SystemContext.svg">

**Диаграмма контейнеров (Containers)**

<img src="./schemas/to-be/Container.svg">

**Диаграмма компонентов (Components)**

<img src="./schemas/to-be/ComponentUser.svg">

<img src="./schemas/to-be/ComponentDevice.svg">

<img src="./schemas/to-be/ComponentTelemetry.svg">

**Диаграмма кода (Code)**

```mermaid
classDiagram

class DeviceTypeEnum {
    - __init__
}

class DeviceTypeSchema {
    - __init__
}

class DeviceTypeUseCase {
    Session session
    guid device_type_id

    + execute()
}

DeviceTypeSchema --> DeviceTypeEnum
DeviceTypeUseCase --> DeviceTypeSchema
```

# Задание 3. **Разработка ER-диаграммы**

Диаграмма сделана посредствам разметки DBML:

<img src="./schemas/to-be/er.svg">


# Задание 4. **Создание и документирование API**

### 1. Тип API

* На первом этапе используется RestAPI
* На втором этапе дополнительно будет использоваться AsyncAPI для передачи данных датчиков.

### 2. Документация API

Схема расположена в файле [openapi.yaml](./schemas/to-be/openapi.yml)

# Задание 5. **Работа с docker и docker-compose**

В `apps` добавлен сервис `temperature-api`, который рандомно генерирует значение температуры.


# Задание 6. **Разработка MVP**

Необходимо создать новые микросервисы и обеспечить их интеграции с существующим монолитом для плавного перехода к микросервисной архитектуре.

### **Что нужно сделать**

1. Создайте новые микросервисы для управления телеметрией и устройствами (с простейшей логикой), которые будут интегрированы с существующим монолитным приложением. Каждый микросервис на своем ООП языке.
2. Обеспечьте взаимодействие между микросервисами и монолитом (при желании с помощью брокера сообщений), чтобы постепенно перенести функциональность из монолита в микросервисы.

В папке `micro_services` расположены 4 тестовых приложения, каждое предусматривает свой Dockerfile. В приложения реализованы моковые ручки без миграций и подключения к хранилищам:

* `devices` - управление устройствами
* `homes` - управление домами
* `telemetry` - управление телеметрией
* `users` - управление пользователями

Для запуска предусмотрен docker-compose файл.

# Используемые источники

* [DBML](https://dbml.dbdiagram.io/docs/)
* [Какие бывают датчики для умного дома](https://club.dns-shop.ru/blog/t-236-umnyie-datchiki/59493-kakie-byivaut-datchiki-dlya-umnogo-doma/?utm_referrer=https%3A%2F%2Fwww.google.com%2F)
