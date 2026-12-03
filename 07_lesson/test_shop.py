from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from shop_page import LoginPage, InventoryPage, CartPage, CheckoutPage


def test_shop():
    options = Options()
    driver = webdriver.Firefox(options=options)
    driver.maximize_window()

    try:
        login_page = LoginPage(driver)
        login_page.open()

        login_page.enter_username("standard_user")
        login_page.enter_password("secret_sauce")
        login_page.click_login()

        inventory_page = InventoryPage(driver)
        inventory_page.add_backpack()
        inventory_page.add_bolt_tshirt()
        inventory_page.add_onesie()

        inventory_page.go_to_cart()
        cart_page = CartPage(driver)
        expected_items = [
            "Sauce Labs Backpack",
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Onesie",
        ]
        assert cart_page.get_cart_items() == expected_items, (
            "Содержимое корзины не совпадает!"
        )

        cart_page.click_checkout()

        checkout_page = CheckoutPage(driver)
        checkout_page.fill_form("Сергей", "Саватнеев", "452005")

        total_text = checkout_page.get_total_price()

    finally:
        driver.quit()

    assert total_text == "Total: $58.29", (
        f"Ожидалось 'Total: $58.29', но получено '{total_text}'"
    )
