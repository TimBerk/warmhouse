workspace "Smart Home" "Учебный прояект для YP" {

    !identifiers hierarchical

    model {
        u = person "Пользователь" {
            tags "Person"
        }
        sm = softwareSystem "Smart Home" {
            description "Монолит для управления датчиками и получения показателей от них"

            sensor_container = container "Управление датчиками" {
                sensor_server = component "Сервер" {
                    description "Сервер для работы с датчиками"

                    technology "Go"

                    u -> this "Запрашивает/отправляет данные по датчику" "HTTP"
                }

                database = component "База данных" {
                    description "БД для хранения датчиков"

                    tags "Database"

                    technology "PostgreSQL"

                    sensor_server -> this "Запись/чтение данных датчика" "SQL"
                }
            }

            temperature_container = container "Датчики температуры" {

                temperature_device = component "Датчик отопления" {
                    description "Микросервис для эмуляции работы датчиков"

                    technology "Python, FastAPI"

                    sm.sensor_container.sensor_server -> this "Запрашивает значение датчика" "HTTP"
                }
            }

        }
    }

    views {
        systemContext sm {
            include *
            autolayout lr
        }

         container sm {
            include *
            autolayout lr
        }

        component sm.sensor_container {
            include *
            autolayout lr
        }

        component sm.temperature_container {
            include *
            autolayout lr
        }

        styles {
            element "Person" {
                shape Person
            }
            element "Database" {
                shape cylinder
            }
        }
    }

}