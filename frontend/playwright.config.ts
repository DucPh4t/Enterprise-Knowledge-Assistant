import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './e2e',
  testIgnore: '**/deployment.spec.ts',
  fullyParallel: false,
  workers: 1,
  retries: 0,
  timeout: 60_000,
  expect: { timeout: 15_000 },
  reporter: 'list',
  use: {
    baseURL: 'http://localhost:5173',
    ...devices['Desktop Chrome'],
    trace: 'off', // Traces include Authorization headers; never record credentials.
    screenshot: 'only-on-failure',
  },
  webServer: [
    {
      command: 'uv run --directory ../backend python -m tests.e2e.server' +
        (process.env.EKA_E2E_REAL_MODELS === '1' ? ' --real-models' : ''),
      url: 'http://127.0.0.1:8000/api/v1/health/live',
      reuseExistingServer: !process.env.CI,
      timeout: 120_000,
      env: { ALLOW_EXTERNAL_LLM: 'false', APP_ENV: 'test', UV_NO_SYNC: '1' },
      gracefulShutdown: { signal: 'SIGTERM', timeout: 30_000 },
    },
    {
      command: 'npm run dev',
      url: 'http://localhost:5173',
      reuseExistingServer: !process.env.CI,
      timeout: 30_000,
      gracefulShutdown: { signal: 'SIGTERM', timeout: 5_000 },
    },
  ],
});
