import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


def main():
    print("⏳ Aguardando 30 segundos antes de iniciar...")
    time.sleep(10)  # Espera inicial para abrir OBS ou se preparar

    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(service=Service(
        ChromeDriverManager().install()), options=options)
    driver.get("https://www.saucedemo.com/")

    time.sleep(1)  # Espera para ver a tela inicial

    # Login
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    time.sleep(1)
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    time.sleep(1)
    driver.find_element(By.ID, "login-button").click()

    time.sleep(3)  # Espera para ver o inventário

    # Adicionar item ao carrinho
    driver.find_element(
        By.XPATH, "//button[contains(text(),'Add to cart')]").click()

    time.sleep(3)  # Espera para mostrar o item adicionado


if __name__ == "__main__":
    main()
