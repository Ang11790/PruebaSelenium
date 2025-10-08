
import puppeteer from 'puppeteer';

const URL = 'https://the-internet.herokuapp.com/login';

async function run() {
  const browser = await puppeteer.launch({ headless: 'new' });
  const page = await browser.newPage();
  await page.setViewport({ width: 1280, height: 900 });

  // Éxito
  await page.goto(URL);
  await page.type('#username', 'tomsmith');
  await page.type('#password', 'SuperSecretPassword!');
  await page.click('button.radius');
  await page.waitForSelector('#flash');
  const ok = await page.$eval('#flash', el => el.textContent || '');
  if (!ok.includes('You logged into a secure area!')) throw new Error('Login exitoso: mensaje no esperado');

  // Fallo
  await page.goto(URL);
  await page.type('#username', 'tomsmith');
  await page.type('#password', 'BadPassword');
  await page.click('button.radius');
  await page.waitForSelector('#flash');
  const bad = await page.$eval('#flash', el => el.textContent || '');
  if (!bad.includes('Your password is invalid!')) throw new Error('Login fallido: mensaje no esperado');

  console.log('Login tests OK');
  await browser.close();
}

run().catch(e => { console.error(e); process.exit(1); });
