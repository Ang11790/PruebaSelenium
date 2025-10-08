
import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

CALC_URL = "https://testsheepnz.github.io/BasicCalculator.html"

def get_driver():
    options = Options()
    # options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    driver.set_window_size(1280, 900)
    return driver

def operar(driver, a, b, operacion="Add", integer_only=False):
    driver.get(CALC_URL)
    driver.find_element(By.ID, "number1Field").clear()
    driver.find_element(By.ID, "number1Field").send_keys(str(a))
    driver.find_element(By.ID, "number2Field").clear()
    driver.find_element(By.ID, "number2Field").send_keys(str(b))
    # Seleccionar operación
    driver.find_element(By.ID, "selectOperationDropdown").click()
    driver.find_element(By.CSS_SELECTOR, f"#selectOperationDropdown option[value='{operacion}']").click()
    # Marcar integer only si aplica
    chk = driver.find_element(By.ID, "integerSelect")
    if integer_only and not chk.is_selected():
        chk.click()
    if not integer_only and chk.is_selected():
        chk.click()
    # Calcular
    driver.find_element(By.ID, "calculateButton").click()
    # Espera simple
    time.sleep(0.5)
    return driver.find_element(By.ID, "numberAnswerField").get_attribute("value")

def test_suma():
    d = get_driver()
    try:
        res = operar(d, 5, 7, "Add")
        assert res == "12"
    finally:
        d.quit()

def test_division_con_decimales():
    d = get_driver()
    try:
        res = operar(d, 7, 2, "Divide", integer_only=False)
        assert res in ("3.5", "3.50")  # tolerar formato
    finally:
        d.quit()

def test_division_entera():
    d = get_driver()
    try:
        res = operar(d, 7, 2, "Divide", integer_only=True)
        assert res == "3"
    finally:
        d.quit()

if __name__ == "__main__":
    test_suma()
    test_division_con_decimales()
    test_division_entera()
    print("Calculator tests OK")
