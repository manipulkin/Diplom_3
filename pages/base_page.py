import re

import allure
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Перейти по URL")
    def navigate_to_url(self, url):
        self.driver.get(url)

    @allure.step("Поиск по локатору")
    def find_locator(self, locator):
        return self.driver.find_element(*locator)

    @allure.step("Ожидание видимости элемента")
    def wait_for_visibility(self, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Ожидание кликабельности элемента")
    def wait_for_clickable(self, locator):
        return WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step("Скролл до элемента")
    def scroll_to_element(self, element):
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element,
        )

    @allure.step("Клик по элементу")
    def click_element(self, locator):
        element = self.wait_for_clickable(locator)
        self.scroll_to_element(element)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Получение текста элемента")
    def get_text_of_element(self, locator):
        return self.driver.find_element(*locator).text

    @allure.step("Извлечение числа из текста счётчика")
    def parse_counter_value(self, text):
        match = re.search(r"\d+", text)
        if not match:
            raise ValueError(f"Не удалось извлечь число из текста: '{text}'")
        return int(match.group())

    @allure.step("Ожидание URL")
    def wait_for_url(self, url):
        return WebDriverWait(self.driver, 10).until(EC.url_to_be(url))

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Проверка исчезновения элемента")
    def check_close_element(self, locator):
        return WebDriverWait(self.driver, 15).until(
            EC.invisibility_of_element_located(locator)
        )

    @allure.step("Перетащить ингредиент в конструктор")
    def drag_and_drop_ingredient(self, ingredient_locator, constructor_locator):
        ingredient = self.wait_for_visibility(ingredient_locator)
        constructor = self.wait_for_visibility(constructor_locator)
        self.scroll_to_element(ingredient)
        self.scroll_to_element(constructor)
        actions = ActionChains(self.driver)
        actions.click_and_hold(ingredient).move_to_element(constructor).release().perform()
        self.driver.execute_script(
            "arguments[1].dispatchEvent(new Event('drop', { bubbles: true }));",
            ingredient,
            constructor,
        )
