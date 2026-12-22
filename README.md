# Проект Internet Shop

## Описание
Данный проект служит для выполнения домашнего задания. Предполагается создание интернет-магазина

## Установка
1. Клонируйте репозитори: \
 ```git clone git@github.com:AlinaKhlus/inrternet_shop.git```
2. Установите зависимости:\
`poetry install`\
`poetry add --group lint flake8`\
`poetry add --group lint mypy`\
`poetry add --group lint black`\
`poetry add --group lint isort`

## Использование
Созданы два класса `Category` и `Product` с атрибутами

### Тестирование
В программе используются тесты функций, для их запуска используйте команду `pytest --cov`
После будет виден результат тестирования всех функций с полным отчетом о покрытии
