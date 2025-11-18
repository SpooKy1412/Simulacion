from selenium.webdriver.common.by import By
from test_03_add_to_cart import login
import time

def test_checkout_complete(driver):
    login(driver)
    time.sleep(1)

    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    time.sleep(1)

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    time.sleep(1)

    driver.find_element(By.ID, "checkout").click()

    driver.find_element(By.ID, "first-name").send_keys("Justin")
    driver.find_element(By.ID, "last-name").send_keys("Aguirre")
    driver.find_element(By.ID, "postal-code").send_keys("10101")

    driver.find_element(By.ID, "continue").click()
    time.sleep(1)

    driver.find_element(By.ID, "finish").click()
    time.sleep(1)

    msg = driver.find_element(By.CLASS_NAME, "complete-header").text

    # Validacion
    assert "thank you for your order" in msg.lower()