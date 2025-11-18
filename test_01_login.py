from selenium.webdriver.common.by import By
import time

BASE = "https://www.saucedemo.com/"

def login(driver):
    driver.get("https://www.saucedemo.com/")

    user = driver.find_element(By.ID, "user-name")
    pwd = driver.find_element(By.ID, "password")

    user.clear()
    pwd.clear()

    user.send_keys("standard_user")
    pwd.send_keys("secret_sauce")

    driver.find_element(By.ID, "login-button").click()
    time.sleep(1)

    # PRUEBA: confirmamos login
    assert "inventory" in driver.current_url, "NO SE LOGUEÓ"