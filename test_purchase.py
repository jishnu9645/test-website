
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():

    d = webdriver.Edge()
    d.maximize_window()

    try:
        d.get("https://www.saucedemo.com/")

        d.find_element(By.ID, "user-name").send_keys("standard_user")
        d.find_element(By.ID, "password").send_keys("secret_sauce")
        d.find_element(By.ID, "login-button").click()

        WebDriverWait(d, 10).until(
            EC.presence_of_element_located(
                (By.CLASS_NAME, "inventory_item")
            )
        )

        yield d

    finally:
        d.quit()


def add_product(driver):

    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()


def open_cart(driver):

    driver.find_element(
        By.CLASS_NAME, "shopping_cart_link"
    ).click()


def checkout(driver):

    driver.find_element(By.ID, "checkout").click()

    driver.find_element(By.ID, "first-name").send_keys("John")
    driver.find_element(By.ID, "last-name").send_keys("Peter")
    driver.find_element(By.ID, "postal-code").send_keys("12345")

    driver.find_element(By.ID, "continue").click()

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (By.CLASS_NAME, "checkout_summary_container")
        )
    )


# 1. Login Validation

def test_login_success(driver):

    assert "inventory.html" in driver.current_url


# 2. Add Product to Cart

def test_add_to_cart(driver):

    add_product(driver)

    cart_count = driver.find_element(
        By.CLASS_NAME, "shopping_cart_badge"
    ).text

    assert cart_count == "1"


# 3. Cart Validation

def test_cart_validation(driver):

    add_product(driver)
    open_cart(driver)

    wait = WebDriverWait(driver,10)

    product_name = driver.find_element(
        By.CLASS_NAME, "inventory_item_name"
    ).text

    product_price = driver.find_element(
        By.CLASS_NAME, "inventory_item_price"
    ).text

    assert product_name == "Sauce Labs Backpack"
    assert product_price == "$29.99"


# 4. Checkout Validation

def test_checkout(driver):

    add_product(driver)
    open_cart(driver)
    checkout(driver)

    assert "checkout-step-two.html" in driver.current_url


# 5. Price Validation

def test_price_validation(driver):

    add_product(driver)
    open_cart(driver)
    checkout(driver)

    item_price = driver.find_element(
        By.CLASS_NAME, "inventory_item_price"
    ).text

    subtotal = driver.find_element(
        By.CLASS_NAME, "summary_subtotal_label"
    ).text

    total = driver.find_element(
        By.CLASS_NAME, "summary_total_label"
    ).text

    assert item_price == "$29.99"
    assert subtotal == "Item total: $29.99"
    assert total == "Total: $32.39"



def test_price_validation(driver):

    add_product(driver)
    open_cart(driver)
    checkout(driver)

    item_price = driver.find_element(
        By.CLASS_NAME, "inventory_item_price"
    ).text

    subtotal = driver.find_element(
        By.CLASS_NAME, "summary_subtotal_label"
    ).text

    total = driver.find_element(
        By.CLASS_NAME, "summary_total_label"
    ).text

    assert item_price == "$29.99"
    assert subtotal == "Item total: $29.99"
    assert total == "Total: $99.99"   # wrong on purpose (actual: Total: $32.39)


# 6. Complete Product Purchase

def test_purchase_complete(driver):

    add_product(driver)
    open_cart(driver)
    checkout(driver)

    driver.find_element(By.ID, "finish").click()

    confirmation = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "complete-header")
        )
    )

    assert confirmation.text == "Thank you for your order!"
