from selenium.webdriver.common.by import By
import time

BASE = "https://www.saucedemo.com/"

def login(driver):
    driver.get(BASE)

    user = driver.find_element(By.ID, "user-name")
    pwd = driver.find_element(By.ID, "password")

    user.clear()
    pwd.clear()

    user.send_keys("standard_user")
    pwd.send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

def test_add_to_cart(driver):
    login(driver)
    time.sleep(1)

    # Botón ADD correcto basado en la pagina web
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    time.sleep(1)

    # Validación del contador del carrito
    cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert cart_badge.text == "1"