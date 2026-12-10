import { expect, test, type Page } from '@playwright/test'
import type { CitationItem, Conversation, DocumentItem, MessageItem, User } from '../src/lib/types'

const user: User = { id: 'manager', display_name: 'Quản lý', email: 'manager@example.test', role: 'manager', groups: [] }
const grant = { user, expires_in: 900, access_token: 'test-only' }
const chat: Conversation = { id: 'test-chat', title: 'Hội thoại', created_at: '', updated_at: '' }
const locator = { page: 1, section: null, line_start: null, line_end: null, paragraph_start: null, paragraph_end: null }
const citation: CitationItem = { ...locator, locator, label: 'S1', title: 'Nguồn', document_id: 'doc',
  version_id: 'v1', version_number: 1, effective_from: '', snippet: 'Trích dẫn', is_stale: false,
  chunk_id: 'chunk', source_path: '/api/v1/messages/m/sources/S1' }
const assistant: MessageItem = { message_id: 'm', turn_index: 1, role: 'assistant', storage_status: 'completed',
  client_request_id: 'r', conversation_id: chat.id, content: null, answer: 'Nội dung trả lời',
  answer_status: 'answered', error_code: null, visibility_status: 'visible', citations: [citation] }
const doc: DocumentItem = { id: 'doc', title: 'Tiêu đề bị thu hồi', owner_id: user.id, status: 'READY',
  active_version_id: 'v1', group_ids: [], created_at: '', latest_version: null, latest_version_id: 'v1',
  latest_version_status: 'READY', latest_job_id: null, can_retry: false }

async function workspace(page: Page) {
  const state = { signedIn: true, messages: [] as MessageItem[], documents: [] as DocumentItem[] }
  await page.route('**/api/v1/**', route => {
    const path = new URL(route.request().url()).pathname.slice('/api/v1'.length)
    if (path === '/auth/refresh' && !state.signedIn) return route.fulfill({ status: 401, json: {} })
    if (path === '/auth/refresh' || path === '/auth/login') return route.fulfill({ json: grant })
    if (path === '/conversations') return route.fulfill({ json: { items: [chat], next_cursor: null } })
    if (path === '/conversations/test-chat') return route.fulfill({ json: chat })
    if (path === '/conversations/test-chat/messages') return route.fulfill({ json: { items: state.messages, next_cursor: null } })
    if (path === '/documents') return route.fulfill({ json: { items: state.documents, next_cursor: null } })
    if (path === '/messages/m/sources/S1') return route.fulfill({ json: { citation, snippet: citation.snippet, can_download: true } })
    return route.fulfill({ status: 404, json: {} })
  })
  return state
}

async function submitLogin(page: Page, password: string) {
  await page.getByLabel('Email').fill(user.email)
  await page.getByLabel('Mật khẩu').focus()
  await page.keyboard.insertText(password)
  await page.getByRole('button', { name: 'Đăng nhập', exact: true }).click()
}

test('pre-meta retry after navigation, F5 and same-account re-login keeps one idempotency key', async ({ page }) => {
  const state = await workspace(page)
  const posted: string[] = []
  await page.route('**/messages/stream', route => {
    posted.push(route.request().postDataJSON().client_request_id)
    return route.abort('failed')
  })
  await page.goto('/chat/test-chat')
  const question = 'Chính sách áp dụng thế nào?'
  const editor = page.getByLabel('Câu hỏi', { exact: true })
  await editor.fill(question)
  await page.getByRole('button', { name: 'Gửi câu hỏi' }).click()
  await expect(page.getByRole('alert')).toBeVisible()
  await page.getByRole('link', { name: 'Tài liệu', exact: true }).click()
  await page.getByRole('link', { name: chat.title, exact: true }).click()
  await expect(editor).toHaveValue(question)
  state.signedIn = false
  await page.reload()
  await expect(page).toHaveURL(/\/login$/)
  await submitLogin(page, 'correct-password')
  await expect(editor).toHaveValue(question)
  await page.getByRole('button', { name: 'Gửi câu hỏi' }).click()
  await expect(page.getByRole('alert')).toBeVisible()
  expect(posted).toHaveLength(2)
  expect(posted[1]).toBe(posted[0])
  state.signedIn = true
  state.messages = [{ ...assistant, client_request_id: posted[0] }]
  await page.reload()
  await expect(page.getByText(assistant.answer!, { exact: true })).toBeVisible()
  await expect(editor).toHaveValue('')
  expect(posted).toHaveLength(2)
})

test('an interrupted turn gets a new request ID only on explicit retry', async ({ page }) => {
  const state = await workspace(page)
  const posted: string[] = []
  await page.route('**/messages/stream', route => {
    posted.push(route.request().postDataJSON().client_request_id)
    return route.abort('failed')
  })
  await page.goto('/chat/test-chat')
  const editor = page.getByLabel('Câu hỏi', { exact: true })
  await editor.fill('Khi nào chính sách có hiệu lực?')
  await page.getByRole('button', { name: 'Gửi câu hỏi' }).click()
  await expect(page.getByRole('alert')).toBeVisible()
  await editor.fill('Câu hỏi đang soạn tiếp')
  state.messages = [{ ...assistant, client_request_id: posted[0], storage_status: 'failed',
    answer: null, answer_status: null, error_code: 'INTERRUPTED', citations: [] }]
  await page.reload()
  await expect(page.getByText('Yêu cầu đã bị gián đoạn.', { exact: true })).toBeVisible()
  await expect(editor).toHaveValue('Câu hỏi đang soạn tiếp')
  expect(posted).toHaveLength(1)
  await editor.fill('Khi nào chính sách có hiệu lực?')
  await page.getByRole('button', { name: 'Gửi câu hỏi' }).click()
  await expect(page.getByRole('alert')).toBeVisible()
  expect(posted).toHaveLength(2)
  expect(posted[1]).not.toBe(posted[0])
})

test('new conversation titles and long questions preserve Unicode code points', async ({ page }) => {
  await workspace(page)
  let title = ''
  const posted: string[] = []
  await page.route('**/api/v1/conversations', route => {
    if (route.request().method() === 'POST') {
      title = route.request().postDataJSON().title
      return route.fulfill({ json: chat })
    }
    return route.fulfill({ json: { items: [chat], next_cursor: null } })
  })
  await page.route('**/messages/stream', route => {
    posted.push(route.request().postDataJSON().question)
    return route.abort('failed')
  })
  await page.goto('/chat')
  const question = 'a'.repeat(89) + '😊' + '🙂'.repeat(1110)
  await page.getByLabel('Câu hỏi', { exact: true }).fill(question)
  await page.getByRole('button', { name: 'Gửi câu hỏi' }).click()
  await expect.poll(() => posted.length).toBe(1)
  expect(title).toBe('a'.repeat(89) + '😊')
  expect(posted[0]).toBe(question)
})

test('denied rename closes the editor and drops the revoked title', async ({ page }) => {
  const state = await workspace(page)
  state.documents = [doc]
  await page.route('**/documents/doc', route => {
    state.documents = []
    return route.fulfill({ status: 404, json: { error: { code: 'NOT_FOUND', message: 'Missing' } } })
  })
  await page.goto('/documents')
  await page.getByRole('button', { name: 'Đổi tên' }).click()
  await expect(page.getByLabel('Tiêu đề')).toHaveValue(doc.title)
  await page.getByRole('button', { name: 'Lưu thay đổi' }).click()
  await expect(page.getByText('Chưa có tài liệu.')).toBeVisible()
  await expect(page.getByRole('dialog')).toHaveCount(0)
  await expect(page.getByText(doc.title)).toHaveCount(0)
  await expect(page.getByRole('alert')).toContainText('không có quyền')
})

test('login preserves all 128 supplementary code points and rejects 129 code points', async ({ page }) => {
  const state = await workspace(page)
  state.signedIn = false
  let submitted: string | undefined
  await page.route('**/auth/login', route => {
    submitted = route.request().postDataJSON().password
    return route.fulfill({ json: grant })
  })
  await page.goto('/login')
  await submitLogin(page, 'a'.repeat(129))
  await expect(page.getByRole('alert')).toContainText('128')
  expect(submitted).toBeUndefined()
  await page.getByLabel('Mật khẩu').fill('')
  const password = '😊'.repeat(128)
  await submitLogin(page, password)
  await expect(page.getByLabel('Câu hỏi', { exact: true })).toBeVisible()
  expect(submitted).toBe(password)
})

test('source download preserves a transient failure and retries in the same drawer', async ({ page }) => {
  const state = await workspace(page)
  state.messages = [assistant]
  let attempts = 0
  await page.route('**/documents/doc/download?version_id=v1', route => {
    attempts++
    if (attempts === 1) return route.fulfill({ status: 503, json: { error: { code: 'UNAVAILABLE', message: 'Kho tệp tạm ngừng.' } } })
    return route.fulfill({ headers: { 'Content-Disposition': 'attachment; filename="doc.txt"' }, body: 'Tệp' })
  })
  await page.goto('/chat/test-chat')
  await page.getByRole('button', { name: /Mở nguồn S1/ }).click()
  const drawer = page.getByRole('dialog')
  const download = drawer.getByRole('button', { name: 'Tải xuống', exact: true })
  await download.click()
  await expect(drawer.getByRole('alert')).toContainText('Kho tệp tạm ngừng.')
  const result = page.waitForEvent('download')
  await download.click()
  expect((await result).suggestedFilename()).toBe('doc.txt')
  await expect(drawer.getByRole('alert')).toHaveCount(0)
})
