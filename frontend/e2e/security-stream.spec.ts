import { expect, test, type Page } from '@playwright/test'
import type { CitationItem, Conversation, DocumentItem, Locator, MessageItem, User } from '../src/lib/types'

const user: User = {
  id: 'security-manager', display_name: 'Quản lý', email: 'security@example.test', role: 'manager', groups: [],
}
const created = '2026-12-01T00:00:00Z'
const chat: Conversation = { id: 'security-chat', title: 'Kiểm tra quyền truy cập', created_at: created, updated_at: created }
const conversationPath = `/api/v1/conversations/${chat.id}`
const historyPath = `${conversationPath}/messages`
const streamPath = `${historyPath}/stream`
const messageId = 'security-assistant'
const sourcePath = `/api/v1/messages/${messageId}/sources/S1`
const question = 'Tôi có thể xem chính sách này không?'
const answer = 'Nội dung chính sách được lưu theo phiên bản.'
const location: Locator = {
  page: 1, section: null, line_start: null, line_end: null, paragraph_start: null, paragraph_end: null,
}
const citation: CitationItem = {
  ...location, locator: location, label: 'S1', chunk_id: 'security-chunk', document_id: 'security-doc',
  version_id: 'version-1', version_number: 1, effective_from: created, title: 'Chính sách nội bộ',
  snippet: 'Đoạn trích từ phiên bản một.', is_stale: false, source_path: sourcePath,
}
const staleCitation: CitationItem = { ...citation, is_stale: true }

// Controlled HTTP responses drive the real React application, auth client and SSE reader in Chromium.
async function workspace(page: Page) {
  const state = {
    messages: [] as MessageItem[], documents: [] as DocumentItem[], source: citation,
    historyReady: Promise.resolve(),
  }
  await page.route('**/api/v1/**', async route => {
    switch (new URL(route.request().url()).pathname) {
      case '/api/v1/auth/refresh':
        return route.fulfill({ json: { user, expires_in: 900, access_token: 'browser-fixture' } })
      case '/api/v1/conversations':
        return route.fulfill({ json: { items: [chat], next_cursor: null } })
      case conversationPath:
        return route.fulfill({ json: chat })
      case historyPath:
        await state.historyReady
        return route.fulfill({ json: { items: state.messages, next_cursor: null } })
      case '/api/v1/documents':
        return route.fulfill({ json: { items: state.documents, next_cursor: null } })
      case sourcePath:
        return route.fulfill({ json: {
          citation: state.source, snippet: state.source.snippet, can_download: !state.source.is_stale,
        } })
      default:
        return route.fulfill({ status: 404, json: { error: { code: 'NOT_FOUND', message: 'Không tìm thấy.' } } })
    }
  })
  return state
}

function storedTurn(requestId: string, text: string, visibility: 'visible' | 'stale' | 'redacted', citations: CitationItem[]): MessageItem[] {
  const assistant: MessageItem = {
    message_id: messageId, turn_index: 1, conversation_id: chat.id, client_request_id: requestId,
    role: 'assistant', storage_status: 'completed', answer: text, content: null,
    answer_status: visibility === 'redacted' ? null : 'answered', error_code: null,
    visibility_status: visibility, citations,
  }
  return [{
    ...assistant, message_id: 'security-question', role: 'user', content: question, answer: null,
    answer_status: null, visibility_status: null, citations: [],
  }, assistant]
}

function frame(event: string, data: unknown) {
  return `event: ${event}\ndata: ${JSON.stringify(data)}\n\n`
}

function startStream(requestId: string, text: string, visibility: 'visible' | 'stale') {
  return frame('meta', {
    request_id: 'security-stream', message_id: messageId, turn_index: 1,
    client_request_id: requestId, visibility_status: visibility,
  }) + frame('progress', { stage: visibility === 'stale' ? 'replaying' : 'generating' })
    + frame('delta', { text })
}

function finishStream(source: CitationItem, visibility: 'visible' | 'stale') {
  return frame('citations', { items: [source] }) + frame('done', {
    message_id: messageId, storage_status: 'completed', answer_status: 'answered',
    visibility_status: visibility, error_code: null,
  })
}

async function ask(page: Page) {
  await page.getByLabel('Câu hỏi', { exact: true }).fill(question)
  await page.getByRole('button', { name: 'Gửi câu hỏi', exact: true }).click()
}

async function pauseTerminalFrame(page: Page) {
  // Playwright's route fulfillment buffers the response. Pace the original SSE bytes here so the
  // test must observe a rendered delta before the application's reader receives the terminal error.
  await page.addInitScript(() => {
    const fetchResponse = window.fetch.bind(window)
    window.fetch = async (...args) => {
      const response = await fetchResponse(...args)
      if (!response.headers.has('X-EKA-E2E-Pause-Terminal')) return response
      const body = await response.text()
      const terminal = body.indexOf('event: error\n')
      const encoder = new TextEncoder()
      const stream = new ReadableStream<Uint8Array>({
        start(controller) {
          window.addEventListener('eka-e2e-release-terminal', () => {
            controller.enqueue(encoder.encode(body.slice(terminal)))
            controller.close()
          }, { once: true })
          controller.enqueue(encoder.encode(body.slice(0, terminal)))
        },
      })
      return new Response(stream, { status: response.status, headers: response.headers })
    }
  })
}

test.describe('security UI with controlled API responses', () => {
  test('SEC24 renders markup in answers, file titles and filenames as inert text', async ({ page }) => {
    const state = await workspace(page)
    // Use non-executable probes for script nodes and image requests if text is parsed as HTML.
    const probeUrl = 'eka-security-probe.png'
    const answerMarkup = `<script type="application/json" data-eka-security-probe>{}</script><img src="${probeUrl}" data-eka-security-probe>`
    const titleMarkup = '<strong data-eka-security-probe>Chính sách thử nghiệm</strong>'
    const filenameMarkup = `<img src="${probeUrl}" data-eka-security-probe>.md`
    state.source = { ...citation, title: titleMarkup }
    state.documents = [{
      id: citation.document_id, title: titleMarkup, owner_id: user.id, status: 'READY', group_ids: [],
      created_at: created, active_version_id: citation.version_id, latest_version_id: citation.version_id,
      latest_version_status: 'READY', latest_job_id: null, can_retry: false,
      latest_version: {
        id: citation.version_id, version_number: 1, status: 'READY', original_filename: filenameMarkup,
        mime: 'text/markdown', size_bytes: 4, effective_from: created, created_at: created,
      },
    }]
    const probeRequests: string[] = []
    page.on('request', request => {
      if (request.url().endsWith(`/${probeUrl}`)) probeRequests.push(request.url())
    })
    await page.addInitScript(() => {
      const probe = '[data-eka-security-probe]'
      const observed = { parsed: false }
      Object.assign(window, { ekaSecurityProbe: observed })
      new MutationObserver(records => {
        for (const record of records) {
          for (const node of record.addedNodes) {
            if (node instanceof Element && (node.matches(probe) || node.querySelector(probe))) observed.parsed = true
          }
        }
      }).observe(document, { childList: true, subtree: true })
    })
    await page.route(`**${streamPath}`, route => {
      const requestId = route.request().postDataJSON().client_request_id
      state.messages = storedTurn(requestId, answerMarkup, 'visible', [state.source])
      return route.fulfill({
        contentType: 'text/event-stream', body: startStream(requestId, answerMarkup, 'visible') + finishStream(state.source, 'visible'),
      })
    })

    await page.goto(`/chat/${chat.id}`)
    await ask(page)
    await expect(page.getByText(answerMarkup, { exact: true })).toBeVisible()
    await page.getByRole('button', { name: `Mở nguồn S1 ${titleMarkup}` }).click()
    const drawer = page.getByRole('dialog')
    await expect(drawer.getByRole('heading', { name: titleMarkup, exact: true })).toBeVisible()
    await page.keyboard.press('Escape')
    await page.getByRole('link', { name: 'Tài liệu', exact: true }).click()
    await expect(page.getByText(titleMarkup, { exact: true })).toBeVisible()
    await expect(page.getByText(filenameMarkup, { exact: true })).toBeVisible()
    await expect(page.locator('[data-eka-security-probe]')).toHaveCount(0)
    expect(await page.evaluate(() => Reflect.get(window, 'ekaSecurityProbe').parsed)).toBe(false)
    expect(probeRequests).toEqual([])
  })

  const terminalCases = [
    { code: 'ACCESS_REVOKED', visibility: 'redacted', notice: 'Quyền truy cập nguồn đã thay đổi.',
      persisted: 'Nội dung không còn khả dụng.', citations: [] },
    { code: 'SOURCE_VERSION_CHANGED', visibility: 'stale', notice: 'Tài liệu đã có phiên bản mới.',
      persisted: answer, citations: [staleCitation] },
  ] as const

  for (const { code, visibility, notice, persisted, citations } of terminalCases) {
    test(`${code} removes the rendered delta before reloading ${visibility} history`, async ({ page }) => {
      const state = await workspace(page)
      await pauseTerminalFrame(page)
      const partial = 'Nội dung tạm thời cần xóa khỏi màn hình.'
      let releaseHistory!: () => void
      const historyReady = new Promise<void>(resolve => { releaseHistory = resolve })
      await page.route(`**${streamPath}`, route => {
        const requestId = route.request().postDataJSON().client_request_id
        state.historyReady = historyReady
        state.messages = storedTurn(requestId, persisted, visibility, [...citations])
        return route.fulfill({
          contentType: 'text/event-stream', headers: { 'X-EKA-E2E-Pause-Terminal': '1' },
          body: startStream(requestId, partial, 'visible') + frame('error', { code, message: notice, message_id: messageId }),
        })
      })

      await page.goto(`/chat/${chat.id}`)
      await ask(page)
      const renderedDelta = page.getByText(partial, { exact: true })
      const sources = page.getByRole('button', { name: /^Mở nguồn S1/ })
      try {
        await expect(renderedDelta).toBeVisible()
        const reloading = page.waitForRequest(request => new URL(request.url()).pathname === historyPath)
        await page.evaluate(() => window.dispatchEvent(new Event('eka-e2e-release-terminal')))
        await reloading
        await expect(renderedDelta).toHaveCount(0)
        await expect(sources).toHaveCount(0)
      } finally {
        releaseHistory()
      }

      await expect(page.getByRole('alert')).toContainText(notice)
      await expect(page.getByText(persisted, { exact: true })).toBeVisible()
      await expect(renderedDelta).toHaveCount(0)
      if (visibility === 'stale') {
        await expect(page.getByRole('status').filter({ hasText: 'Câu trả lời sử dụng phiên bản tài liệu cũ' })).toBeVisible()
        await expect(sources).toContainText('Phiên bản cũ')
      } else {
        await expect(sources).toHaveCount(0)
        await expect(page.getByRole('group', { name: 'Phản hồi về câu trả lời' })).toHaveCount(0)
      }
    })
  }

  test('SEC74 historical stale SSE replay keeps the source snippet available with download disabled', async ({ page }) => {
    const state = await workspace(page)
    const requestIds: string[] = []
    await page.route(`**${streamPath}`, route => {
      const requestId = route.request().postDataJSON().client_request_id
      requestIds.push(requestId)
      if (requestIds.length === 1) return route.abort('failed')
      state.source = staleCitation
      state.messages = storedTurn(requestId, answer, 'stale', [state.source])
      return route.fulfill({
        contentType: 'text/event-stream', body: startStream(requestId, answer, 'stale') + finishStream(state.source, 'stale'),
      })
    })

    await page.goto(`/chat/${chat.id}`)
    await ask(page)
    await expect(page.getByRole('alert')).toBeVisible()
    const editor = page.getByLabel('Câu hỏi', { exact: true })
    await expect(editor).toHaveValue(question)
    await page.getByRole('button', { name: 'Gửi câu hỏi', exact: true }).click()
    await expect(page.getByText(answer, { exact: true })).toBeVisible()
    await expect(editor).toHaveValue('')
    await expect(page.getByRole('alert')).toHaveCount(0)
    expect(requestIds).toHaveLength(2)
    expect(requestIds[1]).toBe(requestIds[0])
    await expect(page.getByRole('status').filter({ hasText: 'Câu trả lời sử dụng phiên bản tài liệu cũ' })).toBeVisible()
    const source = page.getByRole('button', { name: /^Mở nguồn S1/ })
    await expect(source).toContainText('Phiên bản cũ')
    await source.click()
    const drawer = page.getByRole('dialog')
    await expect(drawer.getByText('Nguồn sử dụng phiên bản tài liệu cũ.')).toBeVisible()
    await expect(drawer.getByText(staleCitation.snippet, { exact: true })).toBeVisible()
    await expect(drawer.getByRole('button', { name: 'Tải xuống', exact: true })).toHaveCount(0)
  })
})
