from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://saucedemo.com"
        self.username_input = (By.ID, "user-name")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "login-button")

    def open(self):
        self.driver.get(self.url)

    def enter_username(self, username: str):
        wait = WebDriverWait(self.driver, 10)
        element = wait.until(
            EC.presence_of_element_located(self.username_input)
        )
        element.send_keys(username)

    def enter_password(self, password: str):
        self.driver.find_element(*self.password_input).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.login_button).click()


class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.backpack_btn = (By.ID, "add-to-cart-sauce-labs-backpack")
        self.bolt_tshirt_btn = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
        self.onesie_btn = (By.ID, "add-to-cart-sauce-labs-onesie")
        self.cart_link = (By.CLASS_NAME, "shopping_cart_link")

    def add_backpack(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.presence_of_element_located(self.backpack_btn)).click()

    def add_bolt_tshirt(self):
        self.driver.find_element(*self.bolt_tshirt_btn).click()

    def add_onesie(self):
        self.driver.find_element(*self.onesie_btn).click()

    def go_to_cart(self):
        self.driver.find_element(*self.cart_link).click()


class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.checkout_btn = (By.ID, "checkout")
        self.item_names = (By.CLASS_NAME, "inventory_item_name")

    def get_cart_items(self) -> list[str]:
        elements = self.driver.find_elements(*self.item_names)
        return [el.text for el in elements]

    def click_checkout(self):
        self.driver.find_element(*self.checkout_btn).click()


class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.first_name_input = (By.ID, "first-name")
        self.last_name_input = (By.ID, "last-name")
        self.postal_code_input = (By.ID, "postal-code")
        self.continue_btn = (By.ID, "continue")
        self.total_label = (By.CLASS_NAME, "summary_total_label")

    def fill_form(self, first_name: str, last_name: str, postal_code: str):
        wait = WebDriverWait(self.driver, 10)
        first_name_el = wait.until(
            EC.presence_of_element_located(self.first_name_input)
        )
        first_name_el.send_keys(first_name)
        self.driver.find_element(*self.last_name_input).send_keys(last_name)
        self.driver.find_element(*self.postal_code_input).send_keys(
            postal_code
        )
        self.driver.find_element(*self.continue_btn).click()

    def get_total_price(self) -> str:
        wait = WebDriverWait(self.driver, 10)
        total_element = wait.until(
            EC.presence_of_element_located(self.total_label)
        )
        return total_element.text
