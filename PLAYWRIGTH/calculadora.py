from playwright.sync_api import sync_playwright
from pathlib import Path
import time

# Lista de casos de prueba
pruebas = [
    dict(id="TC01", desc="Login exitoso",
         username="tomsmith", password="SuperSecretPassword!",
         esperado="You logged into a secure area!"),
    dict(id="TC02", desc="Password incorrecto",
         username="tomsmith", password="juan",
         esperado="Your password is invalid!"),
    dict(id="TC03", desc="Usuario y password incorrectos",
         username="usuario", password="1234",
         esperado="Your username is invalid!"),
    dict(id="TC04", desc="Password vacío",
         username="tomsmith", password="",
         esperado="Your password is invalid!"),
    dict(id="TC05", desc="Usuario vacío",
         username="", password="SuperSecretPassword!",
         esperado="Your username is invalid!"),
    dict(id="TC06", desc="Usuario y password vacíos",
         username="", password="",
         esperado="Your username is invalid!"),
    dict(id="TC07", desc="Usuario en mayúsculas",
         username="TOMSMITH", password="SuperSecretPassword!",
         esperado="Your username is invalid!"),
    dict(id="TC08", desc="Password en minúsculas",
         username="tomsmith", password="supersecretpassword!",
         esperado="Your password is invalid!"),
    dict(id="TC09", desc="Usuario con espacio",
         username="tom smith", password="SuperSecretPassword!",
         esperado="Your username is invalid!"),
]


def ejecutar_caso(page, caso, numero):
    print(f"\n--- Ejecutando Caso {numero}: {caso['id']} - {caso['desc']} ---")

    # Crear carpeta para este caso
    carpeta = Path(f"screenshots/Caso_{numero}")
    carpeta.mkdir(parents=True, exist_ok=True)

    # Abrir página
    page.goto("https://the-internet.herokuapp.com/login")
    time.sleep(1)

    # Llenar credenciales
    page.fill("#username", caso["username"])
    page.fill("#password", caso["password"])

    # Captura antes de login
    page.screenshot(path=carpeta / "01_datos_ingresados.png")

    # Click en botón login
    page.click("button.radius")
    page.wait_for_selector(".flash", timeout=5000)

    # Captura después del login
    page.screenshot(path=carpeta / "02_resultado.png")

    # Verificación del resultado
    mensaje = page.inner_text(".flash").strip()
    print(f"Resultado obtenido: {mensaje}")

    if caso["esperado"] in mensaje:
        print("✅ Prueba EXITOSA")
    else:
        print("❌ Prueba FALLIDA")

    time.sleep(1)


def main():
    Path("screenshots").mkdir(exist_ok=True)

    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(headless=False)
        pagina = navegador.new_page()

        for i, caso in enumerate(pruebas, start=1):
            ejecutar_caso(pagina, caso, i)

        navegador.close()


if __name__ == "__main__":
    main()
