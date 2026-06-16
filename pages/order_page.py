import allure

from data import Urls
from locators.main_page_locators import MainPageLocators
from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):
    @allure.step("Клик по кнопке «Лента заказов»")
    def click_order_feed_button(self):
        self.click_element(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Ожидание URL ленты заказов")
    def wait_url_orders(self):
        return self.wait_for_url(Urls.FEED)

    @allure.step("Ожидание счётчика «Выполнено за всё время»")
    def wait_for_counter_of_orders_total(self):
        return self.wait_for_visibility(OrderPageLocators.TOTAL_COUNTER)

    @allure.step("Получение значения счётчика «Выполнено за всё время»")
    def get_counter_number_total(self):
        text = self.get_text_of_element(OrderPageLocators.TOTAL_COUNTER)
        return self.parse_counter_value(text)

    @allure.step("Ожидание счётчика «Выполнено за сегодня»")
    def wait_for_counter_of_orders_today(self):
        return self.wait_for_visibility(OrderPageLocators.TODAY_COUNTER)

    @allure.step("Получение значения счётчика «Выполнено за сегодня»")
    def get_counter_number_today(self):
        text = self.get_text_of_element(OrderPageLocators.TODAY_COUNTER)
        return self.parse_counter_value(text)

    @allure.step("Ожидание исчезновения надписи «Все текущие заказы готовы»")
    def wait_invisible_all_orders_are_ready(self):
        return self.check_close_element(OrderPageLocators.TEXT_ALL_ORDERS_COMPLETE_ALREADY)

    @allure.step("Ожидание появления заказов в разделе «В работе»")
    def wait_for_orders_in_work(self):
        return self.wait_for_visibility(OrderPageLocators.CURRENT_ORDERS_IN_WORK)

    @allure.step("Получение номеров заказов в разделе «В работе»")
    def get_orders_in_work(self):
        self.wait_for_orders_in_work()
        elements = self.driver.find_elements(*OrderPageLocators.CURRENT_ORDERS_IN_WORK)
        return [element.text for element in elements]
