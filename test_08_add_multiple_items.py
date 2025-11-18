from selenium.webdriver.common.by import By
import time
from test_03_add_to_cart import login

def test_add_multiple_items(driver):
    login(driver)
    time.sleep(1)

    # Productos a agregar
    items = [
        "add-to-cart-sauce-labs-backpack",
        "add-to-cart-sauce-labs-bike-light",
        "add-to-cart-sauce-labs-bolt-t-shirt"
    ]

    # Agregar cada uno
    for item in items:
        driver.find_element(By.ID, item).click()
        time.sleep(0.5)

    # Validar badge
    badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
    assert badge == "3"

    # Ir al carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    time.sleep(1)

    # Validar que los 3 productos están en el DOM
    cart_items = driver.find_elements(By.CLASS_NAME, "cart_item")
    assert len(cart_items) == 3