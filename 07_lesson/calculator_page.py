from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = (
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )
        self.delay_input = (By.CSS_SELECTOR, "#delay")
        self.result_screen = (By.CSS_SELECTOR, ".screen")

    def open(self):
        self.driver.get(self.url)

    def set_delay(self, seconds: str):
        wait = WebDriverWait(self.driver, 10)
        field_delay = wait.until(
            (EC.presence_of_element_located(self.delay_input))
        )
        field_delay.clear()
        field_delay.send_keys(seconds)

    def click_button(self, symbol: str):
        button_locator = (
            By.XPATH,
            f"//*[contains(@class, 'btn') and text()='{symbol}']"
        )
        self.driver.find_element(*button_locator).click()

    def get_result(self, expected_text: str, timeout: int = 50) -> str:
        wait = WebDriverWait(self.driver, timeout)
        wait.until(
            EC.text_to_be_present_in_element(self.result_screen, expected_text)
        )
        return self.driver.find_element(*self.result_screen).text
