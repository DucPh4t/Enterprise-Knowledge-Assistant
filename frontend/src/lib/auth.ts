import { ApiError, isRecord } from './types'
import type { User } from './types'

export { ApiError } from './types'
export interface AuthSnapshot {
  user: User | null
  ready: boolean
  notice: string | null
  epoch: number
}

interface Grant {
  token: string
  user: User
  expiresAt: number
  issuedAt: number
}
type Message =
  | { type: 'grant'; reason: 'login' | 'refresh'; grant: Grant }
  | { type: 'clear'; notice: string | null; time: number }
  | { type: 'query'; id: string; userId: string | null; since: number }
  | { type: 'reply'; id: string; grant: Grant }

const lockName = 'eka-auth-session-v1'
const loginRequired = 'Phiên làm việc đã kết thúc. Vui lòng đăng nhập lại.'
const unsupported = 'Trình duyệt không hỗ trợ đồng bộ phiên. Vui lòng đăng nhập để tiếp tục.'
const changed = () => new ApiError(401, 'SESSION_CHANGED', 'Phiên làm việc đã thay đổi.')
const timestamp = () => performance.timeOrigin + performance.now()

function validUser(value: unknown): value is User {
  return isRecord(value) && typeof value.id === 'string' && typeof value.email === 'string'
    && typeof value.display_name === 'string' && ['admin', 'manager', 'employee'].includes(String(value.role))
    && Array.isArray(value.groups) && value.groups.every(group => isRecord(group)
      && ['id', 'slug', 'name'].every(key => typeof group[key] === 'string'))
}

function allowedPath(path: string) {
  if (!path.startsWith('/api/v1/')) return false
  const url = new URL(path, 'https://eka.invalid')
  return url.origin === 'https://eka.invalid' && url.pathname.startsWith('/api/v1/')
    && !['/api/v1/auth/login', '/api/v1/auth/logout', '/api/v1/auth/refresh'].includes(url.pathname)
}

/** All credentials, peer messages, and request lifetimes belong to this tab. */
export class BrowserAuth {
  private snapshot: AuthSnapshot = { user: null, ready: false, notice: null, epoch: 0 }
  private listeners = new Set<() => void>()
  private clearListeners = new Set<() => void>()
  private grant: Grant | null = null
  private channel: BroadcastChannel | null = null
  private initialized = false
  private startup?: Promise<void>
  private recovering?: Promise<void>
  private queue = Promise.resolve()
  private intent = 0
  private explicitAction: number | null = null
  private allowBootstrap = true
  private latestChange = 0
  private lifetime = new AbortController()
  private inquiry?: { id: string; accept: (grant: Grant) => void }

  getSnapshot = () => this.snapshot
  subscribe = (fn: () => void) => {
    this.listeners.add(fn)
    return () => { this.listeners.delete(fn) }
  }
  onClear = (fn: () => void) => {
    this.clearListeners.add(fn)
    return () => { this.clearListeners.delete(fn) }
  }

  private publish(user: User | null, notice: string | null, clear = false) {
    this.snapshot = { user, notice, ready: true, epoch: this.snapshot.epoch + Number(clear) }
    if (clear) {
      this.lifetime.abort()
      this.lifetime = new AbortController()
      this.clearListeners.forEach(fn => fn())
    }
    this.listeners.forEach(fn => fn())
  }

  private initialize() {
    if (this.initialized) return
    this.initialized = true
    try {
      if (!globalThis.navigator?.locks || typeof BroadcastChannel !== 'function') return
      this.channel = new BroadcastChannel(lockName)
      this.channel.onmessage = ({ data }: MessageEvent<Message>) => this.receive(data)
    } catch {
      this.channel = null
    }
  }

  private receive(msg: Message) {
    if (msg.type === 'query') {
      const grant = this.grant
      if (grant && grant.expiresAt > Date.now() && grant.issuedAt >= msg.since &&
          (msg.userId === null || msg.userId === grant.user.id)) {
        this.send({ type: 'reply', id: msg.id, grant })
      }
    } else if (msg.type === 'reply') {
      if (this.inquiry?.id === msg.id) this.inquiry.accept(msg.grant)
    } else if (msg.type === 'clear') {
      if (msg.time < this.latestChange) return
      this.invalidate(msg.notice, msg.time)
    } else if (msg.type === 'grant' && this.explicitAction === null) {
      if (msg.grant.issuedAt <= this.latestChange) return
      if (msg.reason === 'login') this.intent++
      else if (!this.grant && !this.allowBootstrap) return
      this.install(msg.grant, msg.reason === 'login')
    }
  }

  private send(msg: Message) {
    this.channel?.postMessage(msg)
  }

  private install(grant: Grant, login: boolean) {
    const clear = login || grant.user.id !== this.grant?.user.id
    this.grant = grant
    this.allowBootstrap = false
    this.latestChange = grant.issuedAt
    this.publish(grant.user, null, clear)
  }

  private invalidate(notice: string | null, time = timestamp()) {
    this.intent++
    this.latestChange = time
    this.grant = null
    this.allowBootstrap = false
    this.publish(null, notice, true)
  }

  private assertIntent(expected: number) {
    if (expected !== this.intent) throw changed()
  }

  private assertEpoch(expected: number) {
    if (expected !== this.snapshot.epoch) throw changed()
  }

  private locked<T>(work: () => Promise<T>): Promise<T> {
    const result = this.queue.then(() => this.withBrowserLock(work))
    this.queue = result.then(() => undefined, () => undefined)
    return result
  }

  private async withBrowserLock<T>(work: () => Promise<T>): Promise<T> {
    if (!this.channel) return work()
    let acquired = false
    try {
      return await navigator.locks.request(lockName, () => {
        acquired = true
        return work()
      })
    } catch (error) {
      if (acquired || !(error instanceof DOMException) ||
          !['SecurityError', 'NotSupportedError'].includes(error.name)) throw error
      // Some browsers expose the API but deny lock acquisition. Refresh checks
      // for coordination inside work() and requires an explicit login in this mode.
      this.channel.close()
      this.channel = null
      return work()
    }
  }

  private async exchange(action: 'login' | 'refresh', credentials?: { email: string; password: string }): Promise<Grant> {
    const response = await fetch('/api/v1/auth/' + action, {
      method: 'POST', credentials: 'same-origin', cache: 'no-store', redirect: 'error',
      headers: credentials && { 'Content-Type': 'application/json' },
      body: credentials && JSON.stringify(credentials),
    })
    if (!response.ok) throw await ApiError.fromResponse(response)
    const body: unknown = await response.json()
    if (!isRecord(body) || typeof body.access_token !== 'string' || !body.access_token ||
        typeof body.expires_in !== 'number' || !Number.isFinite(body.expires_in) || !validUser(body.user)) {
      throw new ApiError(0, 'INVALID_SESSION', loginRequired)
    }
    return { token: body.access_token, user: body.user, expiresAt: Date.now() + body.expires_in * 1000, issuedAt: timestamp() }
  }

  start = (): Promise<void> => {
    this.initialize()
    if (!this.startup) {
      if (this.snapshot.ready) this.startup = Promise.resolve()
      else if (!this.channel) {
        this.invalidate(unsupported)
        this.startup = Promise.resolve()
      } else this.startup = this.refresh(null, timestamp()).catch(() => undefined)
    }
    return this.startup
  }

  login = async (email: string, password: string): Promise<void> => {
    this.initialize()
    const operation = ++this.intent
    this.explicitAction = operation
    try {
      await this.locked(async () => {
        this.assertIntent(operation)
        const grant = await this.exchange('login', { email, password })
        this.assertIntent(operation)
        this.install(grant, true)
        this.send({ type: 'grant', reason: 'login', grant })
      })
    } catch (error) {
      if (operation === this.intent && error instanceof ApiError) this.publish(this.snapshot.user, error.message)
      throw error
    } finally {
      if (this.explicitAction === operation) this.explicitAction = null
    }
  }

  logout = async (): Promise<void> => {
    this.initialize()
    const bearer = this.grant?.token
    this.invalidate(null)
    const operation = this.intent
    this.explicitAction = operation
    this.send({ type: 'clear', time: this.latestChange, notice: null })
    try {
      await this.locked(async () => {
        try {
          const response = await fetch('/api/v1/auth/logout', {
            method: 'POST', credentials: 'same-origin', cache: 'no-store', redirect: 'error',
            headers: bearer ? { Authorization: 'Bearer ' + bearer } : undefined,
          })
          if (!response.ok) throw await ApiError.fromResponse(response)
        } finally {
          // Peer grants queued before this lock completed must never reopen a closed session.
          this.latestChange = timestamp()
          this.send({ type: 'clear', time: this.latestChange, notice: null })
        }
      })
    } catch (error) {
      if (this.intent === operation) this.publish(null, 'Không thể xác nhận đăng xuất trên máy chủ. Vui lòng đăng nhập lại.')
      throw error
    } finally {
      if (this.explicitAction === operation) this.explicitAction = null
    }
  }

  /** A newly opened tab rotates on load. A peer that just rotated under this lock
   * can supply its result even when BroadcastChannel delivery trails lock release. */
  private async consultPeers(rejected: string | null, since: number) {
    const id = crypto.randomUUID()
    await new Promise<void>(resolve => {
      const timeout = setTimeout(resolve, 60)
      this.inquiry = { id, accept: grant => {
        if (this.explicitAction !== null || (!this.grant && !this.allowBootstrap) ||
            grant.issuedAt < this.latestChange || grant.issuedAt < since || grant.token === rejected ||
            grant.expiresAt <= Date.now() || (this.grant && grant.user.id !== this.grant.user.id)) return
        this.install(grant, false)
        clearTimeout(timeout)
        resolve()
      } }
      this.send({ type: 'query', id, userId: this.grant?.user.id ?? null, since })
    })
    this.inquiry = undefined
  }

  private refresh(rejected: string | null, since = 0): Promise<void> {
    if (this.recovering) return this.recovering
    const operation = this.intent
    const usable = () => this.grant && this.grant.token !== rejected && this.grant.expiresAt > Date.now()
    this.recovering = this.locked(async () => {
      this.assertIntent(operation)
      if (usable()) return
      if (!this.channel || (!this.grant && !this.allowBootstrap)) throw new ApiError(401, 'AUTH_REQUIRED', loginRequired)
      await this.consultPeers(rejected, since)
      this.assertIntent(operation)
      if (usable()) return
      const grant = await this.exchange('refresh')
      this.assertIntent(operation)
      this.install(grant, false)
      this.send({ type: 'grant', reason: 'refresh', grant })
    }).catch(error => {
      if (operation === this.intent) {
        const notice = error instanceof ApiError && error.status === 429 ? error.message + ' ' + loginRequired : loginRequired
        this.invalidate(notice)
        this.send({ type: 'clear', time: this.latestChange, notice })
      }
      throw error
    }).finally(() => { this.recovering = undefined })
    return this.recovering
  }

  fetch = async (path: string, init: RequestInit = {}): Promise<Response> => {
    if (!allowedPath(path)) throw new ApiError(0, 'INVALID_API_PATH', 'Đường dẫn API không hợp lệ.')
    const epoch = this.snapshot.epoch
    const original = this.grant
    if (!original) throw new ApiError(401, 'AUTH_REQUIRED', loginRequired)
    const signal = init.signal ? AbortSignal.any([init.signal, this.lifetime.signal]) : this.lifetime.signal
    const send = async (bearer: string) => {
      this.assertEpoch(epoch)
      signal.throwIfAborted()
      const headers = new Headers(init.headers)
      headers.set('Authorization', 'Bearer ' + bearer)
      const response = await fetch(path, { ...init, headers, signal, credentials: 'same-origin', cache: 'no-store', redirect: 'error' })
      this.assertEpoch(epoch)
      return response
    }
    if (original.expiresAt <= Date.now()) await this.refresh(original.token)
    this.assertEpoch(epoch)
    let bearer = this.grant!.token
    let response = await send(bearer)
    if (response.status === 401) {
      await response.body?.cancel()
      this.assertEpoch(epoch)
      await this.refresh(bearer)
      this.assertEpoch(epoch)
      if (init.body instanceof ReadableStream) throw new ApiError(401, 'RETRY_REQUIRED', 'Vui lòng gửi lại yêu cầu.')
      bearer = this.grant!.token
      response = await send(bearer)
    }
    if (!response.ok) {
      const error = await ApiError.fromResponse(response)
      this.assertEpoch(epoch)
      if (error.status === 401 && this.grant?.token === bearer) {
        this.invalidate(loginRequired)
        this.send({ type: 'clear', time: this.latestChange, notice: loginRequired })
      } else if (error.status === 429) this.publish(this.snapshot.user, error.message)
      throw error
    }
    return response
  }

  request = async <T>(path: string, init?: RequestInit): Promise<T> => {
    const epoch = this.snapshot.epoch
    const response = await this.fetch(path, init)
    const result = response.status === 204 ? undefined : await response.json()
    this.assertEpoch(epoch)
    return result as T
  }

  dispose() {
    this.intent++
    this.allowBootstrap = false
    this.lifetime.abort()
    this.channel?.close()
    this.channel = null
    this.grant = null
    this.listeners.clear()
    this.clearListeners.clear()
  }
}

export const auth = new BrowserAuth()
