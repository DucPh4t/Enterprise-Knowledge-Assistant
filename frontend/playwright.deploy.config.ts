import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './e2e',
  testMatch: 'deployment.spec.ts',
  workers: 1,
  retries: 0,
  timeout: 90_000,
  use: {
    baseURL: process.env.EKA_DEPLOY_BASE_URL ?? 'http://localhost:18080',
    ...devices['Desktop Chrome'],
    trace: 'off',
    screenshot: 'off',
  },
});
