import os
import time
import pytest
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

URL = "https://the-internet.herokuapp.com/login"

# Crear carpeta de screenshots si no existe
if not os.path.exists("screenshots"):
    os.makedirs("screenshots")


def get_driver():
    options = Options()
    driver = webdriver.Chrome(options=options)
    driver.set_window_size(1280, 900)
    return driver


def guardar_captura(driver, nombre_base):
    """
    Guarda un screenshot con timestamp para evitar sobreescrituras.
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    filename = f"screenshots/{nombre_base}_{timestamp}.png"
    driver.save_screenshot(filename)
    return filename


# ======================================================
# 50 pruebas (1 válida + 49 inválidas)
# ======================================================

credenciales = [
    ("tomsmith", "SuperSecretPassword!", True),

    ("tomsmith", "", False),
    ("", "SuperSecretPassword!", False),
    ("", "", False),
    ("tomsmith", "123456", False),
    ("usuario", "password", False),
    ("tomsmith", "SuperSecretPassword", False),
    ("admin", "admin", False),
    ("test", "test123", False),
    ("tomsmith ", "SuperSecretPassword!", False),
    (" tomsmith", "SuperSecretPassword!", False),
    ("TOMSMITH", "SuperSecretPassword!", False),
    ("tomsmith", "supersecretpassword!", False),
    ("tomsmith", "SuperSecretPassword! ", False),
    ("tomsmith", " SuperSecretPassword!", False),
    ("tom", "SuperSecretPassword!", False),
    ("smith", "SuperSecretPassword!", False),

    ("' OR '1'='1", "1234", False),
    ("admin' --", "1234", False),
    ("tomsmith'; DROP TABLE users;", "1234", False),

    ("<script>alert(1)</script>", "1234", False),
    ("tomsmith", "<script>alert(1)</script>", False),

    ("@@@", "***", False),
    ("%%%%%", "#####", False),
    ("123456", "!@#$%", False),

    ("   ", "SuperSecretPassword!", False),
    ("tomsmith", "   ", False),
    ("  tomsmith  ", "SuperSecretPassword!", False),

    ("ñandú", "clave", False),
    ("用户名", "密码", False),
    ("😊", "😂", False),

    ("a" * 50, "b" * 50, False),
    ("tomsmith", "a" * 200, False),
    ("a" * 200, "SuperSecretPassword!", False),

    ("correo@example.com", "SuperSecretPassword!", False),
    ("12345", "12345", False),

    ("tomsmith123", "SuperSecretPassword!", False),
    ("T0msm1th", "SuperSecretPassword!", False),

    ("tomsmith", "SuperSecret", False),
    ("tomsmith", "Password!", False),

    ("tom", "SuperSecretPassword!", False),
    ("smithtom", "SuperSecretPassword!", False),

    ("SuperSecretPassword!", "tomsmith", False),

    ("usuario_test", "clave_invalida", False),
    ("us3r", "p4ss", False),
    ("root", "toor", False),
    ("guest", "guest123", False),
    ("login", "password123", False),
]


@pytest.mark.parametrize("username,password,esperado", credenciales)
def test_login(username, password, esperado):
    driver = get_driver()

    nombre_base = f"login_{username.replace(' ', '_')}_{'OK' if esperado else 'FAIL'}"

    try:
        driver.get(URL)
        guardar_captura(driver, nombre_base + "_inicio")

        # Llenar formulario
        driver.find_element(By.ID, "username").send_keys(username)
        driver.find_element(By.ID, "password").send_keys(password)
        guardar_captura(driver, nombre_base + "_formulario_lleno")

        # Enviar
        driver.find_element(By.CSS_SELECTOR, "button.radius").click()
        time.sleep(1)

        mensaje = driver.find_element(By.ID, "flash").text
        guardar_captura(driver, nombre_base + "_despues_login")

        if esperado:
            assert "You logged into a secure area!" in mensaje
        else:
            assert "Your username is invalid!" in mensaje or "Your password is invalid!" in mensaje

        guardar_captura(driver, nombre_base + "_resultado_final")

    finally:
        driver.quit()
