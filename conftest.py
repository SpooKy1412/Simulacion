import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture
def driver():
    chrome_options = Options()

    # Modo incógnito
    chrome_options.add_argument("--incognito")

    # Desactivar los servicios de seguridad
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--disable-popup-blocking")
    chrome_options.add_argument("--disable-infobars")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-features=PasswordManagerOnboarding,PasswordLeakDetection,PasswordCheck,OptInRelaunchRecommendation,AutofillServerCommunication")
    chrome_options.add_argument("--disable-save-password-bubble")
    chrome_options.add_argument("--disable-autofill-keyboard-accessory-view")

    chrome_options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.default_content_setting_values.notifications": 2,
        "profile.default_content_setting_values.popups": 0,
        "profile.password_manager_leak_detection": False
    })

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )

    driver.maximize_window()
    return driver