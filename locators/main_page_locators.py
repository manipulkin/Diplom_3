from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")
    INGREDIENT_BUN = (
        By.XPATH,
        "//p[text()='Флюоресцентная булка R2-D3']"
        "/parent::a[contains(@class, 'BurgerIngredient_ingredient')]",
    )
    INGREDIENT_BUN_DETAILS = (By.XPATH, "//h2[contains(text(), 'Детали ингредиента')]")
    DETAILS_CLOSE_BUTTON = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened')]"
        "//button[contains(@class, 'close')]",
    )
    INGREDIENT_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]")
    INGREDIENT_BEEF = (
        By.XPATH,
        "//p[text()='Говяжий метеорит (отбивная)']"
        "/parent::a[contains(@class, 'BurgerIngredient_ingredient')]",
    )
    ORDER_BASKET = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]")
    INGREDIENT_COUNTER = (
        By.XPATH,
        "//p[text()='Говяжий метеорит (отбивная)']"
        "/parent::a//p[contains(@class, 'counter')]",
    )
    MAKE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    POPUP_STATUS_ORDER = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]")
    DEFAULT_ORDER_NUMBER = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened')]//h2[text()='9999']",
    )
    ORDER_NUMBER = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//h2")
    CLOSE_ORDER_STATUS_WINDOW = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened')]"
        "//button[contains(@class, 'close')]",
    )


class PersonalAccountLocators:
    EMAIL = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD = (By.XPATH, "//input[@type='password']")
    ENTERANCE_BUTTON = (By.XPATH, "//button[text()='Войти']")
