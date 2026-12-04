from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class InventoryPage:
    INVENTORY_CONTAINER = (By.ID, "inventory_container")
    PRODUCT_ITEMS = (By.CLASS_NAME, "inventory_item")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    ADD_BACKPACK_BUTTON = (By.ID, "add-to-cart-sauce-labs-backpack")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def is_inventory_displayed(self):
        return self.wait.until(EC.visibility_of_element_located(self.INVENTORY_CONTAINER)).is_displayed()

    def get_product_count(self):
        self.wait.until(EC.visibility_of_all_elements_located(self.PRODUCT_ITEMS))
        return len(self.driver.find_elements(*self.PRODUCT_ITEMS))

    def add_backpack_to_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.ADD_BACKPACK_BUTTON)).click()

    def click_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()
