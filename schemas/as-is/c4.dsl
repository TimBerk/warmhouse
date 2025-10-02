workspace "Smart Home" "Учебный проект для YP" {

    !identifiers hierarchical

    model {
        user = person "Пользователь"{
            tags "Person"

            description "Использует систему отопления в доме"
        }

        worker = person "Специалист"{
            tags "Person"

            description "Подключает/настраивает систему отопления в доме к текущей версии системы"
        }

        warm_sensor = element "Датчик отопления" "" "" "sensor"

        worker -> warm_sensor "Настраивает датчик"

        sm = softwareSystem "Smart Home" {
            tags "Service"

            description "Монолит для управления датчиками и получения показателей от них"

            web = container "Dashboard" {
                tags "Web"

                description "SPA приложение для управления умным домом"

                technology "React"
            }

            temperature = container "Система отопления" {
                tags "Service"

                server = component "Сервер" {
                    tags "Backend"

                    description "Сервис для регулирования датчиков"

                    technology "Go"

                    web -> this "Запрос/отправка данных по датчику" "HTTP"
                }

                database = component "База данных" {
                    description "Информация о датчиках"

                    tags "Database"

                    technology "PostgreSQL"

                    server -> this "Запись/чтение данных датчика" "SQL"
                }
            }

            sensor = container "Сервер устройства" {
                tags "Backend"

                description "Микросервис для эмуляции работы датчиков"

                technology "Python, FastAPI"

                temperature.server -> this "Запрос значение датчика" "HTTP"
                this -> warm_sensor "Запрос данных о температуре/состоянии" "HTTP"
            }

          user -> sm.web "Запрос данных"
        }

        user -> sm "Проверяет датчики"
        worker -> sm "Синхронизирует датчик с системой"
    }

    views {
        systemContext sm {
            include *
            exclude sm.web
            autolayout lr
        }

        container sm {
            include *
            autolayout lr
        }

        component sm.temperature {
            include * user sm.sensor sm.web warm_sensor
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