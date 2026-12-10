import { describe, expect, it } from 'vitest'
import { recoveryAction } from './chat-delivery'

describe('chat delivery recovery', () => {
  it('keeps the original request ID when persisted delivery is unknown or pending', () => {
    expect(recoveryAction('STREAM_INCOMPLETE', undefined)).toBe('same-id')
    expect(recoveryAction('CHAT_IN_PROGRESS', { storage_status: 'pending', error_code: null })).toBe('same-id')
  })

  it('allows a new request for an explicitly interrupted turn', () => {
    expect(recoveryAction('INTERRUPTED', undefined)).toBe('new-id')
    expect(recoveryAction('STREAM_INCOMPLETE', { storage_status: 'failed', error_code: 'INTERRUPTED' })).toBe('new-id')
  })

  it('uses recovered completed history and allows a new attempt after a definitive failure', () => {
    expect(recoveryAction('ACCESS_REVOKED', { storage_status: 'completed', error_code: null })).toBe('history')
    expect(recoveryAction('GENERATION_INVALID', { storage_status: 'failed', error_code: 'GENERATION_INVALID' })).toBe('new-id')
  })
})
