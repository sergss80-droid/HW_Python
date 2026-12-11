from selenium import webdriver
from calculator_page import CalculatorPage


def test_slow_calculator():
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        calculator = CalculatorPage(driver)
        calculator.open()
        calculator.set_delay("45")
        calculator.click_button("7")
        calculator.click_button("+")
        calculator.click_button("8")
        calculator.click_button("=")

        result = calculator.get_result("15", timeout=47)
        assert result == "15", (
            f"Ожидался результат '15', но получено '{result}'"
        )

    finally:
        driver.quit()
