# Diplom_3
# UI-тесты Stellar Burgers

Автотесты веб-приложения [Stellar Burgers](https://stellarburgers.education-services.ru/) на Python, Selenium, pytest и Allure.


АРХИТЕКТУРА ПРОЕКТА (PAGE OBJECT)


locators/
- main_page_locators.py   — локаторы главной страницы и авторизации
- order_page_locators.py  — локаторы ленты заказов

pages/
- base_page.py      — базовые методы (клик, ожидания, drag-and-drop)
- main_page.py      — действия на главной странице / конструкторе
- order_page.py     — действия в ленте заказов

tests/
- test_main_page.py       — тесты навигации и конструктора
- test_orders_feed.py     — тесты ленты заказов

conftest.py               — фикстуры Chrome/Firefox, авторизация
data.py                   — URL-адреса сервиса
api_client.py, endpoints.py, helpers.py — подготовка тестового пользователя
allure-results/           — результаты прогона для Allure

## Установка

pip install -r requirements.txt


## Запуск тестов

pytest tests/ -v --alluredir=allure-results


## Allure-отчёт

allure serve allure-results


## Покрытие

- навигация: «Конструктор», «Лента заказов»
- модальное окно ингредиента
- счётчик ингредиента в заказе
- счётчики «Выполнено за всё время» и «Выполнено за сегодня»
- номер заказа в разделе «В работе»
