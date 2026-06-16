import pytest
from selenium import webdriver

from api_client import StellarBurgersApi
from data import Urls
from helpers import generate_unique_user
from pages.main_page import MainPage


@pytest.fixture(scope="session")
def test_user():
    user = generate_unique_user()
    response = StellarBurgersApi.register_user(user)
    assert response.status_code == 200, response.text
    token = response.json()["accessToken"]
    yield user
    StellarBurgersApi.delete_user(token)


@pytest.fixture(params=["chrome", "firefox"])
def driver(request, test_user):
    if request.param == "chrome":
        browser = webdriver.Chrome()
    else:
        browser = webdriver.Firefox()

    browser.maximize_window()
    browser.get(Urls.MAIN)
    MainPage(browser).login_in_system(test_user["email"], test_user["password"])

    yield browser
    browser.quit()
