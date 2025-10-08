
import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: '.',
  use: {
    headless: true,
    viewport: { width: 1280, height: 900 },
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
  },
});
