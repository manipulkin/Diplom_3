import allure

from data import Urls
from locators.main_page_locators import MainPageLocators, PersonalAccountLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step("Вход в личный кабинет")
    def login_in_system(self, email, password):
        self.navigate_to_url(Urls.LOGIN)
        self.wait_for_visibility(PersonalAccountLocators.ENTERANCE_BUTTON)
        self.find_locator(PersonalAccountLocators.EMAIL).send_keys(email)
        self.find_locator(PersonalAccountLocators.PASSWORD).send_keys(password)
        self.click_element(PersonalAccountLocators.ENTERANCE_BUTTON)
        self.wait_for_visibility(MainPageLocators.MAKE_ORDER_BUTTON)

    @allure.step("Клик по кнопке «Конструктор»")
    def click_constructor_button(self):
        self.click_element(MainPageLocators.CONSTRUCTOR)

    @allure.step("Ожидание URL страницы «Конструктор»")
    def wait_url_constructor(self):
        return self.wait_for_url(Urls.MAIN)

    @allure.step("Клик по кнопке «Лента заказов»")
    def click_order_feed_button(self):
        self.click_element(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Клик по ингредиенту")
    def click_ingredient(self):
        self.click_element(MainPageLocators.INGREDIENT_BUN)

    @allure.step("Ожидание открытия окна с деталями ингредиента")
    def wait_for_popup_details_ingredients(self):
        return self.wait_for_visibility(MainPageLocators.INGREDIENT_BUN_DETAILS)

    @allure.step("Поиск окна с деталями ингредиента")
    def find_popup_details_window(self):
        return self.wait_for_visibility(MainPageLocators.INGREDIENT_BUN_DETAILS)

    @allure.step("Закрытие окна с деталями по крестику")
    def close_details_window(self):
        self.click_element(MainPageLocators.DETAILS_CLOSE_BUTTON)

    @allure.step("Проверка закрытия всплывающего окна с деталями")
    def check_invisible_popup_details_ingredients(self):
        return self.check_close_element(MainPageLocators.INGREDIENT_MODAL)

    @allure.step("Проверить, отображается ли модальное окно ингредиента")
    def is_ingredient_modal_open(self):
        elements = self.driver.find_elements(*MainPageLocators.INGREDIENT_MODAL)
        return any(element.is_displayed() for element in elements)

    @allure.step("Добавление начинки в заказ")
    def add_ingredient_to_order_basket(self):
        self.drag_and_drop_ingredient(
            MainPageLocators.INGREDIENT_BEEF,
            MainPageLocators.ORDER_BASKET,
        )

    @allure.step("Получение количества добавленного ингредиента")
    def get_ingredient_counter(self):
        text = self.get_text_of_element(MainPageLocators.INGREDIENT_COUNTER)
        return self.parse_counter_value(text)

    @allure.step("Ожидание увеличения счётчика ингредиента")
    def wait_for_ingredient_count_changing(self):
        return self.wait_for_visibility(MainPageLocators.INGREDIENT_COUNTER)

    @allure.step("Создание заказа и получение его номера")
    def make_order_and_get_order_number(self):
        self.drag_and_drop_ingredient(
            MainPageLocators.INGREDIENT_BUN,
            MainPageLocators.ORDER_BASKET,
        )
        self.drag_and_drop_ingredient(
            MainPageLocators.INGREDIENT_BEEF,
            MainPageLocators.ORDER_BASKET,
        )
        self.click_element(MainPageLocators.MAKE_ORDER_BUTTON)
        self.wait_for_visibility(MainPageLocators.POPUP_STATUS_ORDER)
        self.check_close_element(MainPageLocators.DEFAULT_ORDER_NUMBER)
        order_number = self.get_text_of_element(MainPageLocators.ORDER_NUMBER)
        self.click_element(MainPageLocators.CLOSE_ORDER_STATUS_WINDOW)
        return order_number

    @allure.step("Ожидание кликабельности кнопки «Лента заказов»")
    def wait_for_click_order_feed_button(self):
        return self.wait_for_clickable(MainPageLocators.ORDER_FEED_BUTTON)
