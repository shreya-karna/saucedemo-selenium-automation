from pages.login_page import LoginPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage


def test_complete_checkout(driver):
    driver.get("https://www.saucedemo.com/")
    LoginPage(driver).login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    assert inventory.is_inventory_displayed()
    inventory.add_backpack_to_cart()

    checkout = CheckoutPage(driver)
    checkout.open_cart()
    checkout.click_checkout()
    checkout.enter_customer_information("Test", "User", "12345")
    checkout.click_continue()
    checkout.click_finish()

    assert checkout.is_order_complete()
