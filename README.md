
# Laboratorio: Pruebas Funcionales Automatizadas (Selenium · Playwright · Puppeteer)

Este paquete contiene:
- **Plantillas** para Casos de Uso y Casos de Prueba (Excel).
- **Scripts de ejemplo** en Selenium (Python), Playwright (TypeScript) y Puppeteer (Node.js).
- **Pruebas** para:
  - Login en `https://the-internet.herokuapp.com/login`
  - Calculadora en `https://testsheepnz.github.io/BasicCalculator.html`

---

## Requisitos

- **Selenium (Python 3.8+)**
  - Python 3.8+ instalado
  - `pip install selenium pytest`
  - **WebDriver**: ChromeDriver (Chrome) o GeckoDriver (Firefox).
    - En Chrome moderno, puedes usar `webdriver-manager` para evitar descargas manuales:
      - `pip install webdriver-manager`

- **Playwright (TypeScript/Node.js)**
  - Node.js 18+
  - `npm init -y`
  - `npm i -D @playwright/test ts-node typescript`
  - Instalar navegadores: `npx playwright install`

- **Puppeteer (Node.js)**
  - Node.js 18+
  - `npm i puppeteer`

---

## Estructura

```
lab_selenium_playwright_puppeteer/
├─ README.md
├─ python/
│  ├─ selenium_login_test.py
│  └─ selenium_calculator_test.py
├─ ts/
│  ├─ playwright.config.ts
│  ├─ playwright_login_test.spec.ts
│  └─ playwright_calculator.spec.ts
├─ node/
│  ├─ puppeteer_login_test.mjs
│  └─ puppeteer_calculator_test.mjs
└─ test_plan.xlsx
```

---

## Ejecución rápida

### Selenium (Python + pytest)
```bash
cd python
pytest -q
```
> O ejecuta un archivo individual:
```bash
python selenium_login_test.py
python selenium_calculator_test.py
```

### Playwright (TypeScript)
```bash
cd ts
npx playwright test
```
> Ejecutar un archivo concreto:
```bash
npx playwright test playwright_login_test.spec.ts
npx playwright test playwright_calculator.spec.ts
```

### Puppeteer (Node.js)
```bash
cd node
node puppeteer_login_test.mjs
node puppeteer_calculator_test.mjs
```

---

## Métricas sugeridas para tu informe
- % de casos pasados/total
- Tiempo de ejecución por suite
- Evidencia (capturas o trazas)
- Defectos detectados (ID, severidad, pasos)
- Comparativa: **Selenium vs Playwright vs Puppeteer** (velocidad, estabilidad, DX)

---

## Notas
- Ajusta **selectores** si la UI cambia.
- Para CI, considera usar **headless** y artefactos (screenshots/videos/traces).
- Las URL de prueba usadas:
  - `https://the-internet.herokuapp.com/login`
  - `https://testsheepnz.github.io/BasicCalculator.html`
