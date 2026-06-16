import allure

from pages.main_page import MainPage
from pages.order_page import OrderPage


@allure.feature("Лента заказов")
class TestOrderFeedPage:
    @allure.story("Счётчики заказов")
    @allure.title(
        "При создании нового заказа счётчик «Выполнено за всё время» увеличивается"
    )
    def test_count_all_times_changed(self, driver):
        order_page = OrderPage(driver)
        main_page = MainPage(driver)
        order_page.click_order_feed_button()
        order_page.wait_url_orders()
        order_page.wait_for_counter_of_orders_total()
        before_count = order_page.get_counter_number_total()
        main_page.click_constructor_button()
        main_page.wait_url_constructor()
        main_page.make_order_and_get_order_number()
        main_page.wait_for_click_order_feed_button()
        main_page.click_order_feed_button()
        order_page.wait_url_orders()
        order_page.wait_for_counter_of_orders_total()
        after_count = order_page.get_counter_number_total()
        assert after_count > before_count

    @allure.story("Счётчики заказов")
    @allure.title(
        "При создании нового заказа счётчик «Выполнено за сегодня» увеличивается"
    )
    def test_count_today_changed(self, driver):
        order_page = OrderPage(driver)
        main_page = MainPage(driver)
        order_page.click_order_feed_button()
        order_page.wait_url_orders()
        order_page.wait_for_counter_of_orders_today()
        before_count = order_page.get_counter_number_today()
        main_page.click_constructor_button()
        main_page.wait_url_constructor()
        main_page.make_order_and_get_order_number()
        main_page.wait_for_click_order_feed_button()
        main_page.click_order_feed_button()
        order_page.wait_url_orders()
        order_page.wait_for_counter_of_orders_today()
        after_count = order_page.get_counter_number_today()
        assert after_count > before_count

    @allure.story("Заказы в работе")
    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_current_order_number_in_work(self, driver):
        order_page = OrderPage(driver)
        main_page = MainPage(driver)
        order_number = main_page.make_order_and_get_order_number()
        main_page.click_order_feed_button()
        order_page.wait_url_orders()
        order_page.wait_invisible_all_orders_are_ready()
        orders_in_work = order_page.get_orders_in_work()
        assert f"0{order_number}" in orders_in_work
