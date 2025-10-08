
import { test, expect } from '@playwright/test';

const URL = 'https://testsheepnz.github.io/BasicCalculator.html';

async function operar(page, a: string | number, b: string | number, operacion: string, integerOnly: boolean) {
  await page.goto(URL);
  await page.fill('#number1Field', String(a));
  await page.fill('#number2Field', String(b));
  await page.selectOption('#selectOperationDropdown', { label: operacion });
  const chk = page.locator('#integerSelect');
  if (integerOnly) {
    if (!await chk.isChecked()) await chk.check();
  } else {
    if (await chk.isChecked()) await chk.uncheck();
  }
  await page.click('#calculateButton');
  const value = await page.getAttribute('#numberAnswerField', 'value');
  return value;
}

test('Suma', async ({ page }) => {
  const res = await operar(page, 5, 7, 'Add', false);
  expect(res).toBe('12');
});

test('División con decimales', async ({ page }) => {
  const res = await operar(page, 7, 2, 'Divide', false);
  expect(['3.5', '3.50']).toContain(res!);
});

test('División entera', async ({ page }) => {
  const res = await operar(page, 7, 2, 'Divide', true);
  expect(res).toBe('3');
});
