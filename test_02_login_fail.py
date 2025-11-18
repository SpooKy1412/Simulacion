from selenium.webdriver.common.by import By
import time

BASE = "https://www.saucedemo.com/"

def test_login_fail_invalid_user(driver):
    driver.get(BASE)
    driver.find_element(By.ID, "user-name").send_keys("invalid_user")
    driver.find_element(By.ID, "password").send_keys("wrong_pass")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(0.5)
    errors = driver.find_elements(By.CSS_SELECTOR, "h3[data-test='error']")
    assert len(errors) == 1