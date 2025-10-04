import os
import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


def get_driver():
    """Inicializa el navegador Chrome."""
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)


def screenshot(driver, folder, prefix):
    """Genera y guarda un pantallazo dentro de la carpeta del caso."""
    if not os.path.exists(folder):
        os.makedirs(folder)  

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(folder, f"{prefix}_{timestamp}.png")
    driver.save_screenshot(filename)


def login_case(username, password, case_number):
    """Ejecuta un caso de prueba de login con credenciales dadas."""
    driver = get_driver()
    driver.get("https://the-internet.herokuapp.com/login")
    time.sleep(1)

    folder = f"Caso_{case_number}"  

    screenshot(driver, folder, "01_login_page")

    
    driver.find_element(By.ID, "username").send_keys(username)
    screenshot(driver, folder, "01_username_filled")

    driver.find_element(By.ID, "password").send_keys(password)
    screenshot(driver, folder, "01_password_filled")

    
    driver.find_element(By.CSS_SELECTOR, "button.radius").click()
    time.sleep(1)

    
    try:
        success = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".flash.success"))
        )
        print(f"✅ Caso {case_number}: Login exitoso ->", success.text.strip())
        screenshot(driver, folder, "02_login_success")

    except:
        error = driver.find_element(By.CSS_SELECTOR, ".flash")
        print(f"❌ Caso {case_number}: Login fallido ->", error.text.strip())
        screenshot(driver, folder, "02_login_failed")

    driver.quit()


def main():
    """Define y ejecuta los casos de prueba."""
    casos = [
        ("tomsmith", "SuperSecretPassword!"),
        ("tomsmith", "juan"),                
        ("usuario", "1234"),                  
        ("tomsmith", ""),                     
        ("", "SuperSecretPassword!"),       
        ("", ""),                             
        ("TOMSMITH", "SuperSecretPassword!"), 
        ("tomsmith", "supersecretpassword!"), 
        ("tom smith", "SuperSecretPassword!"),
    ]

    for i, (user, pwd) in enumerate(casos, start=1):
        print(f"\n--- Ejecutando Caso {i} ---")
        login_case(user, pwd, i)


if __name__ == "__main__":
    main()
