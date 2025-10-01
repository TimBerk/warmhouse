workspace "Smart Home" "Учебный проект для YP" {

    !identifiers hierarchical

    model {
        user = person "Пользователь"{
            tags "Person"

            description "Использует систему отопления в доме"
        }

        motion_sensor = element "Датчик движения" "" "" "external"
        smoke_sensor = element "Датчик газа" "" "" "external"
        light_sensor = element "Датчик света" "" "" "external"
        temperature_sensor = element "Датчик отопления" "" "" "external"

        notification_system = element "Email System" "Отправляет уведомления" "" "external"

        kafka_broker = element "Kafka" {
            tags "Service"

            description "Брокер сообщений"
        }

        redis = element "Redis"  {
            tags "Database"

            description "Кэширование данных"
        }

        web = softwareSystem "Web" {
            tags "Web"

            description "SPA приложение для управления умным домом"

            api_gateway = container "Nginx" {
              tags "Service"
            }

            spa_container = container "SPA" {
              tags "Service"

              technology "React"

              api_gateway -> this "Направляет запрос"
            }

          user -> this "Запрашивает информацию об умном доме и его датчиках" "HTTP"
        }

        auth = softwareSystem "Пользователи" {
            tags "Service"

            server = container "Сервер" {
                tags "Backend"

                description "Управление данными пользователей"

                technology "Python, FastAPI"
            }

            database = container "База данных" {
                description "Информация о пользователе, профиле"

                tags "Database"

                technology "PostgreSQL"

                server -> this "Запись/чтение данных" "SQL"
            }
        }

        home = softwareSystem "Управление домами" {
            tags "Service"

            server = container "Сервер" {
                tags "Backend"

                description "Управление адресами и домами клиентов"

                technology "Python, FastAPI"
            }

            database = container "База данных" {
                description "Информация о домах и их расположении"

                tags "Database"

                technology "PostgreSQL"

                server -> this "Запись/чтение данных" "SQL"
            }
        }

        device = softwareSystem "Управление датчиками" {
            tags "Service"

            server = container "Сервер" {
                tags "Backend"

                description "Управление состоянием датчиков, подключение новых"

                technology "Python, FastAPI"

                auth_middleware = component "Auth MiddleWare" "Обработка токенов, проверка прав"
                device_api_view = component "ApiView" "Обработка запроса детальной информации об устройстве"
                device_use_case = component "UseCase" "Обработка бизнес-логики для устройства"
                device_broker = component "Broker" "Обработчик для отправки данных в топик"
                device_repository = component "Repository" "Обработка запросов к БД для устройств"
            }

            database = container "База данных" {
                description "Информация состоянии датчика"

                tags "Database"

                technology "PostgreSQL"

                server -> this "Запись/чтение данных" "SQL"
            }

            server.auth_middleware -> server.device_api_view
            server.device_api_view -> server.device_use_case
            server.device_use_case -> temperature_sensor "Запрос состояния датчика" "HTTP"
            server.device_use_case -> server.device_broker "Передача данных по температуре"
            server.device_use_case -> server.device_repository
            server.device_repository -> database "Query" "SQL"
            server.device_broker -> kafka_broker "Сообщение о температуре" "TCP"

            server -> redis "Часто используемы данные"
            server -> kafka_broker "Отправка данных по датчику" "HTTP" "device_topik"
            server -> notification_system "Отправка уведомлений" "HTTP"

            motion_sensor -> server "Данные о движении" "HTTP"
            smoke_sensor -> server "Данные о газе" "HTTP"
            light_sensor -> server "Данные о свете" "HTTP"
            temperature_sensor -> server "Данные о температуре" "HTTP"
        }

        telemetry = softwareSystem "Телеметрия" {
            tags "Service"

            server = container "Сервер" {
                tags "Backend"

                description "Агрегация данных по датчикам"

                technology "Python, FastAPI"


                this -> redis "Часто используемы данные"

                this -> kafka_broker "Получение данных по датчику" "HTTP" "device_topik"
            }

            database = container "База данных" {
                description "Информация состоянии датчика"

                tags "Database"

                technology "ClickHouse"

                server -> this "Запись/чтение данных" "SQL"
            }
        }

        web.api_gateway -> auth.server "Запрос данных пользователя" "HTTP"
        web.api_gateway -> home.server "Запрос данных дома" "HTTP"
        web.api_gateway -> device.server.auth_middleware "Запрос данных датчика" "HTTP"
        web.api_gateway -> telemetry.server "Запрос данных телеметрии" "HTTP"
    }

    views {
        systemLandscape {
            include *
            autolayout tb
        }

        container device {
            include * web telemetry
            exclude device.server.auth_middleware web.api_gateway
            autolayout tb
        }

        component device.server {
            include *
            autolayout lr
        }

        theme default

        styles {
            element "Service" {
                shape RoundedBox
                background #438CD4
                color #ffffff
            }

            element "Web" {
                shape WebBrowser
            }

            element "Database" {
                shape cylinder
                background #438CD4
                color #ffffff
            }
        }
    }
}