import { expect, test, type Page } from '@playwright/test';
import { writeFile } from 'node:fs/promises';

interface FixtureInfo {
  users: Record<string, { id: string; email: string; password: string }>;
  groups: Record<string, string>;
  documents: Record<string, { document_id: string }>;
}
let fixture: FixtureInfo;
const origin = { Origin: 'http://localhost:5173' };

test.beforeAll(async ({ request }) => {
  fixture = await (await request.get('http://127.0.0.1:8000/__test/info')).json();
});

async function login(page: Page, who: string) {
  await page.goto('/login');
  await page.getByLabel('Email', { exact: true }).fill(fixture.users[who].email);
  await page.getByLabel('Mật khẩu', { exact: true }).fill(fixture.users[who].password);
  await page.getByRole('button', { name: 'Đăng nhập', exact: true }).click();
  await expect(page.getByLabel('Câu hỏi', { exact: true })).toBeVisible();
}

async function bearer(page: Page) {
  const response = await page.request.post('/api/v1/auth/refresh', { headers: origin });
  expect(response.status()).toBe(200);
  return { Authorization: 'Bearer ' + (await response.json()).access_token };
}

test('manager pending and failed jobs survive reload, retry, ingest and ask', async ({ page, request }) => {
  const title = `Hướng dẫn hội nhập browser ${Date.now()}`;
  await login(page, 'mgr_hr');
  await request.post('http://127.0.0.1:8000/__test/worker', { data: { pause: true } });
  try {
    await page.goto('/documents');
    await page.getByRole('button', { name: 'Tải tài liệu lên', exact: true }).click();
    await page.getByLabel('Tiêu đề', { exact: true }).fill(title);
    await page.getByLabel(/^Tệp tài liệu/).setInputFiles({
      name: 'Hướng dẫn hội nhập.md', mimeType: 'text/markdown',
      buffer: Buffer.from('# Hội nhập\n\nBROWSER_ONBOARD_POLICY: Đào tạo hoàn tất trong bảy ngày đầu.'),
    });
    await page.locator('summary').filter({ hasText: /Chọn nhóm|nhóm đã chọn/ }).click();
    await page.getByRole('checkbox', { name: /^HR / }).check();
    const accepted = page.waitForResponse(r => r.url().endsWith('/api/v1/documents') && r.request().method() === 'POST');
    await page.getByRole('button', { name: 'Tải lên', exact: true }).click();
    const upload = await accepted;
    expect(upload.status()).toBe(202);
    const item = await upload.json();
    await page.reload();
    let row = page.getByRole('row').filter({ hasText: title });
    await expect(row).toBeVisible();
    await request.post(`http://127.0.0.1:8000/__test/fail-job/${item.job_id}`);
    await page.reload();
    row = page.getByRole('row').filter({ hasText: title });
    await expect(row.getByRole('button', { name: 'Thử lại', exact: true })).toBeVisible();
    const retried = page.waitForResponse(r => r.url().endsWith(`/jobs/${item.job_id}/retry`));
    await row.getByRole('button', { name: 'Thử lại', exact: true }).click();
    expect((await retried).status()).toBe(202);
  } finally {
    await request.post('http://127.0.0.1:8000/__test/worker', { data: { pause: false } });
  }
  await expect(page.getByRole('row').filter({ hasText: title })).toContainText(/READY|Sẵn sàng/, { timeout: 45_000 });
  await page.goto('/chat');
  await page.getByLabel('Câu hỏi', { exact: true }).fill('BROWSER_ONBOARD_POLICY đào tạo hoàn tất trong bao nhiêu ngày?');
  await page.getByRole('button', { name: 'Gửi câu hỏi', exact: true }).click();
  const source = page.getByRole('button', { name: new RegExp(`Mở nguồn S1 ${title}`) });
  await expect(source).toBeVisible({ timeout: 30_000 });
  await source.click();
  await expect(page.getByRole('dialog')).toContainText('bảy ngày');
  if (process.env.EKA_E2E_REAL_MODELS === '1') {
    const { models } = await (await request.get('http://127.0.0.1:8000/__test/info')).json();
    expect(models.shared_sidecar).toBe(true);
    expect(models.embedding).toBe('BAAI/bge-m3');
    expect(models.reranker).toBe('BAAI/bge-reranker-v2-m3');
    expect(models.embedding_revision).not.toBe('unknown');
    expect(models.reranker_revision).not.toBe('unknown');
    await writeFile('../.local/phase6/real-model-browser.json', JSON.stringify({
      status: 'PASS', flow: 'manager upload, job reload, retry, ingest, ask, cited source',
      models, external_llm_calls: 0,
    }, null, 2) + '\n');
  }
});

test('admin revocation redacts prior answer in employee browser', async ({ page, browser }) => {
  await login(page, 'emp_hr');
  await page.getByLabel('Câu hỏi', { exact: true }).fill('Nhân viên nghỉ phép bao nhiêu ngày?');
  await page.getByRole('button', { name: 'Gửi câu hỏi', exact: true }).click();
  await expect(page.getByRole('button', { name: /Mở nguồn S1/ })).toBeVisible();
  const adminContext = await browser.newContext();
  const admin = await adminContext.newPage();
  let headers: Record<string, string> | undefined;
  try {
    await login(admin, 'admin');
    headers = await bearer(admin);
    const response = await admin.request.put(`/api/v1/documents/${fixture.documents.hr.document_id}/acl`, {
      headers, data: { group_ids: [fixture.groups.g_fin] },
    });
    expect(response.status()).toBe(200);
    // The answer used the HR source; a second authorized HR doc must not make
    // revoked context available through the stored historical turn.
    await page.reload();
    await expect(page.getByText('Nội dung không còn khả dụng.', { exact: true })).toBeVisible();
    await expect(page.getByRole('button', { name: /Mở nguồn/ })).toHaveCount(0);
  } finally {
    if (headers) await admin.request.put(`/api/v1/documents/${fixture.documents.hr.document_id}/acl`, {
      headers, data: { group_ids: [fixture.groups.g_hr] },
    });
    await adminContext.close();
  }
});

test('logout accepts an expired bearer with the browser refresh cookie', async ({ page }) => {
  await login(page, 'emp_hr');
  const expired = await (await page.request.get(`http://127.0.0.1:8000/__test/expired-access/${fixture.users.emp_hr.id}`)).json();
  const response = await page.request.post('/api/v1/auth/logout', {
    headers: { ...origin, Authorization: 'Bearer ' + expired.access_token },
  });
  expect(response.status()).toBe(204);
  await page.reload();
  await expect(page).toHaveURL(/\/login/);
});

test('admin can create a user but cannot disable the last active admin', async ({ page }) => {
  const email = `browser-created-${Date.now()}@eka.local`;
  await login(page, 'admin');
  await page.goto('/admin/users');
  await page.getByRole('button', { name: 'Thêm người dùng', exact: true }).click();
  await page.getByLabel('Email', { exact: true }).fill(email);
  await page.getByLabel(/Tên hiển thị|Họ tên/, { exact: false }).fill('Nhân viên browser');
  await page.getByLabel(/^Mật khẩu/).fill('Browser created password 123');
  await page.getByRole('button', { name: /Tạo người dùng|Thêm người dùng/, exact: false }).last().click();
  await expect(page.getByRole('row').filter({ hasText: email })).toBeVisible();
  const row = page.getByRole('row').filter({ hasText: fixture.users.admin.email });
  await row.getByRole('button', { name: /^Chỉnh sửa / }).click();
  await page.getByRole('checkbox', { name: 'Đang hoạt động', exact: true }).uncheck();
  await page.getByRole('button', { name: 'Lưu thay đổi', exact: true }).click();
  await expect(page.getByRole('alert')).toContainText(/quản trị|LAST_ACTIVE_ADMIN/i);
});
