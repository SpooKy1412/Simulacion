from selenium.webdriver.common.by import By
import time
from test_03_add_to_cart import login

def test_sort_products(driver):
    # Iniciar sesión
    login(driver)
    time.sleep(1)

    # Selector de ordenamiento
    sort_select = driver.find_element(By.CLASS_NAME, "product_sort_container")

    # Ordenar de Z a A
    sort_select.click()
    sort_select.find_element(By.CSS_SELECTOR, "option[value='za']").click()
    time.sleep(1)

    # Obtener nombres de productos después del ordenamiento
    items = driver.find_elements(By.CLASS_NAME, "inventory_item_name")
    names = [item.text for item in items]

    # Revisar que efectivamente estén en orden descendente
    assert names == sorted(names, reverse=True), "Los productos NO se están ordenando correctamente"
