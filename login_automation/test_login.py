import pytest

from login_automation.driver_setup import create_driver
from login_automation.login_page import LoginPage


@pytest.fixture
def driver():
    browser = create_driver(headless=True)
    yield browser
    browser.quit()


def test_successful_login(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url
    assert login_page.get_products_title() == "Products"
