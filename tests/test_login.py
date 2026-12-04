from pages.login_page import LoginPage


def test_valid_login(driver):
    driver.get("https://www.saucedemo.com/")
    LoginPage(driver).login("standard_user", "secret_sauce")
    assert "inventory.html" in driver.current_url


def test_invalid_login(driver):
    driver.get("https://www.saucedemo.com/")
    page = LoginPage(driver)
    page.login("standard_user", "wrong_password")
    assert "Username and password do not match" in page.get_error_message()
