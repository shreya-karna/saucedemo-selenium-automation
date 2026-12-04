from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_products_are_displayed(driver):
    driver.get("https://www.saucedemo.com/")
    LoginPage(driver).login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    assert inventory.is_inventory_displayed()
    assert inventory.get_product_count() == 6
