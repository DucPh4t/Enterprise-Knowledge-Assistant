import { beforeEach, describe, expect, it, vi } from 'vitest'
import { pendingTurn, readDraft, reconcileWorkspace, rememberTurn, restoreRoute, saveDraft, saveRoute } from './workspace'

beforeEach(() => {
  const values = new Map<string, string>()
  vi.stubGlobal('sessionStorage', {
    getItem: (key: string) => values.get(key) ?? null,
    setItem: (key: string, value: string) => values.set(key, value),
    removeItem: (key: string) => values.delete(key),
  })
})

describe('workspace recovery', () => {
  it('restores a question only for its original owner and conversation', () => {
    saveRoute('first-user', '/chat/first-conversation')
    saveDraft('first-user', '/chat/first-conversation', 'Chính sách nghỉ phép thế nào?')

    expect(readDraft('first-user', '/chat/first-conversation')).toBe('Chính sách nghỉ phép thế nào?')
    expect(restoreRoute('first-user')).toBe('/chat/first-conversation')
    expect(readDraft('first-user', '/chat/another-conversation')).toBe('')
    expect(readDraft('another-user', '/chat/first-conversation')).toBe('')
    expect(restoreRoute('another-user')).toBe('/chat')
  })

  it('rejects external or unrelated return routes and clears a sent draft', () => {
    saveRoute('owner', '//external.invalid/login')
    expect(restoreRoute('owner')).toBe('/chat')

    saveRoute('owner', '/documents')
    saveRoute('owner', '/api/v1/auth/logout')
    saveDraft('owner', '/chat', 'Nội dung bản nháp')
    saveDraft('owner', '/chat', '')

    expect(restoreRoute('owner')).toBe('/documents')
    expect(readDraft('owner', '/chat')).toBe('')
  })
})

describe('pending turn ownership', () => {
  const route = '/chat/one'
  const question = 'Câu hỏi cần tiếp tục'
  const requestId = '5c865524-3c14-42d2-9406-c6588426e731'

  it('restores the newly created conversation if auth expires during its first send', () => {
    saveRoute('owner', '/chat')
    rememberTurn('owner', route, { question, requestId })
    reconcileWorkspace(null, 'Vui lòng đăng nhập lại.')
    reconcileWorkspace('owner', null)

    expect(restoreRoute('owner')).toBe(route)
    expect(readDraft('owner', route)).toBe(question)
    expect(pendingTurn('owner', route)?.requestId).toBe(requestId)
  })

  it.each(['peer logout', 'account switch'])('discards both text and retry ID on %s', (change) => {
    rememberTurn('owner', route, { question, requestId })
    expect(readDraft('other', route)).toBe('')
    expect(pendingTurn('other', route)).toBeUndefined()
    reconcileWorkspace(change === 'peer logout' ? null : 'other', null)

    expect(readDraft('owner', route)).toBe('')
    expect(pendingTurn('owner', route)).toBeUndefined()
    expect(sessionStorage.getItem('eka.workspace')).toBeNull()
  })
})
