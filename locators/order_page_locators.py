from selenium.webdriver.common.by import By


class OrderPageLocators:
    TOTAL_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    TEXT_ALL_ORDERS_COMPLETE_ALREADY = (By.XPATH, "//p[text()='Все текущие заказы готовы!']")
    CURRENT_ORDERS_IN_WORK = (
        By.XPATH,
        "//p[text()='В работе:']/following-sibling::ul[1]/li",
    )
