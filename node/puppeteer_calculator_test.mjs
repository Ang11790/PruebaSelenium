
import puppeteer from 'puppeteer';

const URL = 'https://testsheepnz.github.io/BasicCalculator.html';

async function operar(page, a, b, operacion, integerOnly) {
  await page.goto(URL);
  await page.$eval('#number1Field', (el, v) => (el.value = v), String(a));
  await page.$eval('#number2Field', (el, v) => (el.value = v), String(b));
  // Seleccionar operación por label
  await page.select('#selectOperationDropdown', operacion);
  // integerOnly
  const isChecked = await page.$eval('#integerSelect', el => el.checked);
  if (integerOnly && !isChecked) await page.click('#integerSelect');
  if (!integerOnly && isChecked) await page.click('#integerSelect');
  await page.click('#calculateButton');
  await page.waitForSelector('#numberAnswerField');
  return await page.$eval('#numberAnswerField', el => el.value);
}

async function run() {
  const browser = await puppeteer.launch({ headless: 'new' });
  const page = await browser.newPage();
  await page.setViewport({ width: 1280, height: 900 });

  let res = await operar(page, 5, 7, 'Add', false);
  if (res !== '12') throw new Error('Suma incorrecta');

  res = await operar(page, 7, 2, 'Divide', false);
  if (!['3.5', '3.50'].includes(res)) throw new Error('División con decimales incorrecta');

  res = await operar(page, 7, 2, 'Divide', true);
  if (res !== '3') throw new Error('División entera incorrecta');

  console.log('Calculator tests OK');
  await browser.close();
}

run().catch(e => { console.error(e); process.exit(1); });
