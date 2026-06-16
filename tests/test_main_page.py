import allure

from data import Urls
from pages.main_page import MainPage
from pages.order_page import OrderPage


@allure.feature("Главная страница")
@allure.story("Навигация")
class TestHeader:
    @allure.title("Переход в «Конструктор»")
    def test_click_on_constructor_button(self, driver):
        main_page = MainPage(driver)
        main_page.click_order_feed_button()
        main_page.click_constructor_button()
        main_page.wait_url_constructor()
        assert main_page.get_current_url() == Urls.MAIN

    @allure.title("Переход в «Ленту заказов»")
    def test_move_to_orders(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        main_page.click_order_feed_button()
        order_page.wait_url_orders()
        assert main_page.get_current_url() == Urls.FEED


@allure.feature("Главная страница")
@allure.story("Конструктор")
class TestMainPage:
    @allure.title("Появление всплывающего окна с деталями ингредиента")
    def test_popup_with_details(self, driver):
        main_page = MainPage(driver)
        main_page.click_ingredient()
        main_page.wait_for_popup_details_ingredients()
        details_window = main_page.find_popup_details_window()
        assert details_window.is_displayed()

    @allure.title("Закрытие окна с деталями ингредиента по крестику")
    def test_close_popup_with_details_click_cross(self, driver):
        main_page = MainPage(driver)
        main_page.click_ingredient()
        main_page.wait_for_popup_details_ingredients()
        main_page.close_details_window()
        main_page.check_invisible_popup_details_ingredients()
        assert not main_page.is_ingredient_modal_open()

    @allure.title("Увеличение счётчика ингредиента при добавлении в заказ")
    def test_change_ingredient_counter(self, driver):
        main_page = MainPage(driver)
        initial_counter = main_page.get_ingredient_counter()
        main_page.add_ingredient_to_order_basket()
        main_page.wait_for_ingredient_count_changing()
        new_counter = main_page.get_ingredient_counter()
        assert new_counter > initial_counter
