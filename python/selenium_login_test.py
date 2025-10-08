
import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

# Opcional: usar webdriver-manager (descomenta si lo deseas)
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager

URL = "https://the-internet.herokuapp.com/login"

def get_driver():
    options = Options()
    # options.add_argument("--headless=new")  # descomenta para headless
    driver = webdriver.Chrome(options=options)
    # driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.set_window_size(1280, 900)
    return driver

def test_login_exitoso():
    driver = get_driver()
    try:
        driver.get(URL)
        driver.find_element(By.ID, "username").send_keys("tomsmith")
        driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
        driver.find_element(By.CSS_SELECTOR, "button.radius").click()
        mensaje = driver.find_element(By.ID, "flash").text
        assert "You logged into a secure area!" in mensaje
    finally:
        driver.quit()

def test_login_fallido():
    driver = get_driver()
    try:
        driver.get(URL)
        driver.find_element(By.ID, "username").send_keys("tomsmith")
        driver.find_element(By.ID, "password").send_keys("BadPassword")
        driver.find_element(By.CSS_SELECTOR, "button.radius").click()
        mensaje = driver.find_element(By.ID, "flash").text
        assert "Your password is invalid!" in mensaje
    finally:
        driver.quit()

if __name__ == "__main__":
    # Permite ejecución directa sin pytest
    test_login_exitoso()
    test_login_fallido()
    print("Login tests OK")
