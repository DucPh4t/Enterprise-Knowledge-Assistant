import { expect, test } from '@playwright/test';

test('packaged SPA authenticates and receives validated cited SSE through Nginx', async ({ page }) => {
  const email = process.env.EKA_DEPLOY_EMAIL;
  const password = process.env.EKA_DEPLOY_PASSWORD;
  if (!email || !password) throw new Error('Private deployment fixture credentials required');
  await page.goto('/login');
  await page.getByLabel('Email', { exact: true }).fill(email);
  await page.getByLabel('Mật khẩu', { exact: true }).fill(password);
  await page.getByRole('button', { name: 'Đăng nhập', exact: true }).click();
  const question = page.getByLabel('Câu hỏi', { exact: true });
  await expect(question).toBeVisible();
  await question.fill('How many annual leave days do employees receive?');
  const delivered = page.waitForResponse(r => r.url().endsWith('/messages/stream') && r.request().method() === 'POST');
  await page.getByRole('button', { name: 'Gửi câu hỏi', exact: true }).click();
  const response = await delivered;
  expect(response.status()).toBe(200);
  await response.finished();
  await expect(page.getByRole('button', { name: /Mở nguồn S1/ }).first()).toBeVisible();
  await page.getByRole('button', { name: /Mở nguồn S1/ }).first().click();
  await expect(page.getByRole('dialog')).toContainText('fifteen');
  expect(await page.evaluate(() => Object.keys(localStorage))).toEqual([]);
});
