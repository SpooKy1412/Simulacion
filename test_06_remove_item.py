from selenium.webdriver.common.by import By
import time
from test_03_add_to_cart import login

def test_remove_item(driver):
    login(driver)
    time.sleep(1)

    # Agregar producto correct
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    time.sleep(1)

    # Ir al carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    time.sleep(1)

    # Botón REMOVE de la web
    driver.find_element(By.ID, "remove-sauce-labs-backpack").click()
    time.sleep(1)

    # Validar que el carrito quedó vacío
    items = driver.find_elements(By.CLASS_NAME, "cart_item")
    assert len(items) == 0
