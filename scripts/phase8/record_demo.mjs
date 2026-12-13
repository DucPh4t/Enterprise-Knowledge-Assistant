// Records the packaged synthetic/fake-provider demo; never captures network traces.
import { createRequire } from 'node:module';
import { mkdir, rename, writeFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
const require = createRequire(new URL('../../frontend/package.json', import.meta.url));
const { chromium } = require('@playwright/test');
const root = fileURLToPath(new URL('../../', import.meta.url));
const directory = `${root}.local/phase8/demo`;
await mkdir(directory, { recursive: true });
if (!process.env.EKA_DEPLOY_EMAIL || !process.env.EKA_DEPLOY_PASSWORD) throw new Error('Private synthetic fixture credentials required');
const browser = await chromium.launch({ headless: true });
const context = await browser.newContext({
  baseURL: process.env.EKA_DEPLOY_BASE_URL ?? 'https://localhost:18443',
  ignoreHTTPSErrors: true, // Local one-day self-signed acceptance certificate only.
  viewport: { width: 1440, height: 900 },
  recordVideo: { dir: directory, size: { width: 1440, height: 900 } },
});
const page = await context.newPage();
const video = page.video();
try {
  await page.goto('/login');
  await page.waitForTimeout(8000);
  await page.getByLabel('Email', { exact: true }).fill(process.env.EKA_DEPLOY_EMAIL);
  await page.getByLabel('Mật khẩu', { exact: true }).fill(process.env.EKA_DEPLOY_PASSWORD);
  await page.getByRole('button', { name: 'Đăng nhập', exact: true }).click();
  await page.getByLabel('Câu hỏi', { exact: true }).waitFor();
  await page.waitForTimeout(12000);
  const question = page.getByLabel('Câu hỏi', { exact: true });
  await question.fill('How many annual leave days do employees receive?');
  const response = page.waitForResponse(r => r.url().endsWith('/messages/stream') && r.request().method() === 'POST');
  await page.getByRole('button', { name: 'Gửi câu hỏi', exact: true }).click();
  await (await response).finished();
  await page.waitForTimeout(20000);
  await page.getByRole('button', { name: /Mở nguồn S1/ }).first().click();
  await page.getByRole('dialog').waitFor();
  await page.waitForTimeout(30000);
  await page.keyboard.press('Escape');
  await page.waitForTimeout(30000);
  await page.reload();
  await page.getByLabel('Câu hỏi', { exact: true }).waitFor();
  await page.waitForTimeout(30000);
} finally {
  await context.close();
  await browser.close();
}
await rename(await video.path(), `${directory}/eka-phase8-synthetic-demo.webm`);
await writeFile(`${directory}/scope.json`, JSON.stringify({
  scope: 'Packaged synthetic demo, fake local models and fake LLM; no benchmark or real-provider quality claim',
  paid_api_calls: 0, public_deployment: false, network_traces_recorded: false,
  intended_duration_seconds: 130,
}, null, 2));
console.log('Recorded private synthetic deployment demo; scope receipt saved.');
