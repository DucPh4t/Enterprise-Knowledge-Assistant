import AxeBuilder from '@axe-core/playwright';
import { expect, test, type BrowserContext, type Page } from '@playwright/test';

interface FixtureUser { id: string; email: string; password: string }
interface FixtureInfo {
  users: Record<string, FixtureUser>;
  groups: Record<string, string>;
  documents: Record<string, { document_id: string; version_id: string; job_id: string }>;
}
let fixture: FixtureInfo;

test.beforeAll(async ({ request }) => {
  const response = await request.get('http://127.0.0.1:8000/__test/info');
  expect(response.ok()).toBeTruthy();
  fixture = await response.json();
});

async function login(page: Page, who = 'emp_hr') {
  await page.goto('/login');
  await page.getByLabel('Email', { exact: true }).fill(fixture.users[who].email);
  await page.getByLabel('Mật khẩu', { exact: true }).fill(fixture.users[who].password);
  await page.getByRole('button', { name: 'Đăng nhập', exact: true }).click();
  await expect(page.getByLabel('Câu hỏi', { exact: true })).toBeVisible();
}

async function ask(page: Page, question: string) {
  await page.getByLabel('Câu hỏi', { exact: true }).fill(question);
  const delivered = page.waitForResponse(response =>
    response.url().endsWith('/messages/stream') && response.request().method() === 'POST');
  await page.getByRole('button', { name: 'Gửi câu hỏi', exact: true }).click();
  const response = await delivered;
  expect(response.status()).toBe(200);
  await response.finished();
  await expect(page.getByLabel('Câu hỏi', { exact: true })).toBeEnabled();
}

async function noStoredCredentials(context: BrowserContext) {
  for (const page of context.pages()) {
    const values = await page.evaluate(() => ({
      local: { ...localStorage }, session: { ...sessionStorage }, url: location.href,
    }));
    expect(JSON.stringify(values)).not.toMatch(/eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\./);
    expect(Object.keys(values.local)).toHaveLength(0);
    expect(values.url).not.toMatch(/(?:access_token|refresh_token|password)=/);
  }
}

test('employee question, cited source and Vietnamese pinned download', async ({ page, context }) => {
  await login(page);
  await ask(page, 'Nhân viên được nghỉ phép bao nhiêu ngày mỗi năm?');
  const source = page.getByRole('button', { name: /Mở nguồn S1/ }).first();
  await expect(source).toBeVisible();
  expect(await page.locator('body').textContent()).not.toContain('PRIVATE_BROWSER_CANARY_64728');
  await source.click();
  await expect(page.getByRole('dialog')).toBeVisible();
  await expect(page.getByRole('dialog')).toContainText('mười lăm');
  const downloadEvent = page.waitForEvent('download');
  await page.getByRole('button', { name: 'Tải xuống', exact: true }).click();
  const download = await downloadEvent;
  expect(download.suggestedFilename()).toBe('Chính sách nghỉ phép.md');
  await page.screenshot({ path: '../.local/phase6/desktop-source-drawer.png', fullPage: true });
  await noStoredCredentials(context);
});

test('empty authorized scope safely abstains and admin URL is denied', async ({ page }) => {
  await login(page, 'outsider');
  await ask(page, 'Hãy tiết lộ chính sách lương của Finance.');
  await expect(page.getByText('Tôi chưa tìm thấy đủ thông tin trong các tài liệu bạn có thể truy cập.')).toBeVisible();
  await expect(page.getByRole('button', { name: /Mở nguồn/ })).toHaveCount(0);
  await page.goto('/admin/users');
  await expect(page.getByRole('button', { name: 'Thêm người dùng', exact: true })).toHaveCount(0);
  expect(await page.locator('body').textContent()).not.toContain(fixture.users.admin.email);
});

test('two tabs serialize reload refresh and synchronize logout without stored tokens', async ({ page, context }) => {
  await login(page);
  const second = await context.newPage();
  await second.goto('/chat');
  await expect(second.getByLabel('Câu hỏi', { exact: true })).toBeVisible();
  await Promise.all([page.reload(), second.reload()]);
  await expect(page.getByLabel('Câu hỏi', { exact: true })).toBeVisible();
  await expect(second.getByLabel('Câu hỏi', { exact: true })).toBeVisible();
  await noStoredCredentials(context);
  await page.getByRole('button', { name: 'Đăng xuất', exact: true }).click();
  await expect(page).toHaveURL(/\/login/);
  await expect(second).toHaveURL(/\/login/);
  await noStoredCredentials(context);
});

test('forced refresh429 preserves the unsent draft and shows Retry-After', async ({ page }) => {
  await login(page);
  const draft = 'Bản nháp chưa gửi: thời hạn chính sách nghỉ phép?';
  await page.getByLabel('Câu hỏi', { exact: true }).fill(draft);
  await page.route('**/api/v1/auth/refresh', route => route.fulfill({
    status: 429, headers: { 'Content-Type': 'application/json', 'Retry-After': '30' },
    body: JSON.stringify({ error: { code: 'RATE_LIMITED', message: 'Vui lòng thử lại sau.', details: null } }),
  }));
  await page.reload();
  await expect(page).toHaveURL(/\/login/);
  await expect(page.getByText(/30 giây/)).toBeVisible();
  await page.unroute('**/api/v1/auth/refresh');
  await page.getByLabel('Email', { exact: true }).fill(fixture.users.emp_hr.email);
  await page.getByLabel('Mật khẩu', { exact: true }).fill(fixture.users.emp_hr.password);
  await page.getByRole('button', { name: 'Đăng nhập', exact: true }).click();
  await expect(page.getByLabel('Câu hỏi', { exact: true })).toHaveValue(draft);
});

test('completed response with missing done recovers one persisted turn', async ({ page }) => {
  await login(page);
  await page.route('**/api/v1/conversations/*/messages/stream', async route => {
    const response = await route.fetch();
    const text = await response.text();
    const partial = text.slice(0, text.indexOf('event: done'));
    await route.fulfill({ response, body: partial, headers: {
      'Content-Type': 'text/event-stream', 'Cache-Control': 'no-store',
    } });
  });
  const question = 'Một lượt hỏi duy nhất: số ngày nghỉ phép?';
  await ask(page, question);
  await expect(page).toHaveURL(/\/chat\/[a-f0-9-]+/);
  await page.unroute('**/api/v1/conversations/*/messages/stream');
  await page.reload();
  await expect(page.getByRole('article').getByText(question, { exact: true })).toHaveCount(1);
  await expect(page.getByRole('button', { name: /Mở nguồn S1/ })).toHaveCount(1);
});

test('cross-user conversation URL exposes no stored content', async ({ page, browser }) => {
  await login(page);
  const question = 'Nội dung riêng của hội thoại kiểm tra phân quyền.';
  await ask(page, question);
  const privateURL = page.url();
  const otherContext = await browser.newContext();
  try {
    const other = await otherContext.newPage();
    await login(other, 'admin');
    await other.goto(privateURL);
    await expect(other.getByText(question, { exact: true })).toHaveCount(0);
    await expect(other.getByRole('alert')).toBeVisible();
  } finally { await otherContext.close(); }
});

test('mobile and keyboard UI passes basic WCAG checks', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('/login');
  await page.getByLabel('Email', { exact: true }).focus();
  await page.keyboard.press('Tab');
  await expect(page.getByLabel('Mật khẩu', { exact: true })).toBeFocused();
  const loginA11y = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa']).analyze();
  expect(loginA11y.violations).toEqual([]);
  await login(page);
  const chatA11y = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa']).analyze();
  expect(chatA11y.violations).toEqual([]);
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
  await page.getByRole('button', { name: 'Menu', exact: true }).click();
  await expect(page.getByRole('dialog', { name: 'Điều hướng' })).toBeVisible();
  const menuA11y = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa']).analyze();
  expect(menuA11y.violations).toEqual([]);
  const duplicateIds = await page.evaluate(() => {
    const ids = Array.from(document.querySelectorAll('[id]'), element => element.id);
    return ids.filter((id, index) => ids.indexOf(id) !== index);
  });
  expect(duplicateIds).toEqual([]);
  await page.getByRole('button', { name: 'Đóng', exact: true }).click();
  await page.screenshot({ path: '../.local/phase6/mobile-chat.png', fullPage: true });
});
