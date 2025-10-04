const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');

async function ejecutarCaso(caso) {
  console.log(`\n--- Ejecutando Caso: ${caso.id} - ${caso.descripcion} ---`);

  const browser = await puppeteer.launch({
    headless: false,
    defaultViewport: null,
    args: ['--start-maximized']
  });

  const page = await browser.newPage();
  const folderPath = path.join(__dirname, caso.carpeta);

  if (!fs.existsSync(folderPath)) {
    fs.mkdirSync(folderPath, { recursive: true });
  }

  try {
    await page.goto('https://the-internet.herokuapp.com/login');

    await page.screenshot({ path: `${folderPath}/01_login_page.png` });

    await page.type('#username', caso.username);
    await page.screenshot({ path: `${folderPath}/02_username.png` });

    await page.type('#password', caso.password);
    await page.screenshot({ path: `${folderPath}/03_password.png` });

    await page.click('button[type="submit"]');
    await page.waitForTimeout(2000);

    await page.screenshot({ path: `${folderPath}/04_resultado.png` });

    const mensaje = await page.$eval('#flash', el => el.innerText.trim());
    console.log(`Resultado obtenido: ${mensaje}`);

  } catch (error) {
    console.error(`Error en el caso ${caso.id}:`, error);
  } finally {
    await browser.close();
  }
}

(async () => {
  const casos = [
    { id: "TC01", descripcion: "Login exitoso", username: "tomsmith", password: "SuperSecretPassword!", carpeta: "caso1_login_exitoso" },
    { id: "TC02", descripcion: "Login con usuario incorrecto", username: "usuarioIncorrecto", password: "SuperSecretPassword!", carpeta: "caso2_usuario_incorrecto" },
    { id: "TC03", descripcion: "Login con contraseña incorrecta", username: "tomsmith", password: "claveMala", carpeta: "caso3_password_incorrecto" },
    { id: "TC04", descripcion: "Login con usuario vacío", username: "", password: "SuperSecretPassword!", carpeta: "caso4_usuario_vacio" },
    { id: "TC05", descripcion: "Login con contraseña vacía", username: "tomsmith", password: "", carpeta: "caso5_password_vacio" },
    { id: "TC06", descripcion: "Login con ambos campos vacíos", username: "", password: "", carpeta: "caso6_ambos_vacios" },
    { id: "TC07", descripcion: "Login con espacios en blanco", username: "   ", password: "   ", carpeta: "caso7_espacios_blancos" },
    { id: "TC08", descripcion: "Login con caracteres especiales", username: "!@#$%", password: "!@#$%", carpeta: "caso8_caracteres_especiales" },
    { id: "TC09", descripcion: "Login con usuario en mayúsculas", username: "TOMSMITH", password: "SuperSecretPassword!", carpeta: "caso9_usuario_mayusculas" }
  ];

  for (const caso of casos) {
    await ejecutarCaso(caso);
  }
})();
