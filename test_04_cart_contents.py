from selenium.webdriver.common.by import By
import time
from test_03_add_to_cart import login

def test_cart_contents(driver):
    login(driver)
    time.sleep(1)

    # Agregar el producto correcto
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    time.sleep(1)

    # Ir al carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    time.sleep(1)

    # Validar que hay 1 item en el carrito
    items = driver.find_elements(By.CLASS_NAME, "cart_item")
    assert len(items) == 1
