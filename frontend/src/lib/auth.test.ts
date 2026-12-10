import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { BrowserAuth } from './auth'

const alice = { id: 'a', email: 'a@example.com', display_name: 'Alice', role: 'employee', groups: [] }
const bob = { ...alice, id: 'b', display_name: 'Bob' }
const session = (token: string, user = alice, ttl = 900) => Response.json({ access_token: token, expires_in: ttl, user })
const failure = (status: number, code = 'AUTH_REQUIRED') => Response.json({ error: { code, message: 'Có lỗi.', details: { field: 'email' } } }, {
  status, headers: status === 429 ? { 'Retry-After': '42' } : undefined,
})
function deferred<T>() {
  let resolve!: (value: T) => void
  const promise = new Promise<T>(r => { resolve = r })
  return { promise, resolve }
}

let stores: BrowserAuth[]
let network: ReturnType<typeof vi.fn<typeof fetch>>
function tab() {
  const store = new BrowserAuth()
  stores.push(store)
  return store
}

beforeEach(() => {
  stores = []
  let tail = Promise.resolve()
  const request = <T>(_name: string, fn: () => Promise<T>) => {
    const work = tail.then(fn)
    tail = work.then(() => undefined, () => undefined)
    return work
  }
  vi.stubGlobal('navigator', { locks: { request } })
  network = vi.fn<typeof fetch>()
  vi.stubGlobal('fetch', network)
  for (const storage of ['localStorage', 'sessionStorage']) {
    vi.stubGlobal(storage, { setItem() { throw new Error('Credentials must stay in memory') } })
  }
})
afterEach(() => {
  stores.forEach(store => store.dispose())
  vi.unstubAllGlobals()
})

describe('browser authorization', () => {
  it('coalesces page load, sends cookies and uses the bearer only on API requests', async () => {
    network.mockResolvedValueOnce(session('first')).mockResolvedValueOnce(Response.json({ ok: true }))
    const store = tab()
    await Promise.all([store.start(), store.start()])
    expect(store.getSnapshot()).toMatchObject({ ready: true, user: alice })
    expect(store.getSnapshot()).toBe(store.getSnapshot())
    await expect(store.request('/api/v1/groups')).resolves.toEqual({ ok: true })
    expect(network.mock.calls.map(([url]) => url)).toEqual(['/api/v1/auth/refresh', '/api/v1/groups'])
    const init = network.mock.calls[1][1]!
    expect(new Headers(init.headers).get('authorization')).toBe('Bearer first')
    expect(init.credentials).toBe('same-origin')
    await expect(store.fetch('https://example.com/private')).rejects.toThrow()
    await expect(store.fetch('/api/v1/../../outside')).rejects.toThrow()
    expect(network).toHaveBeenCalledTimes(2)
  })

  it('retries a pre-handler 401 once with the replacement bearer and identical JSON body', async () => {
    network.mockResolvedValueOnce(session('first')).mockResolvedValueOnce(failure(401))
      .mockResolvedValueOnce(session('new')).mockResolvedValueOnce(Response.json({ ok: 1 }))
    const store = tab()
    await store.start()
    const body = JSON.stringify({ client_request_id: 'same-id', question: 'abc' })
    await store.request('/api/v1/conversations/c/messages', { method: 'POST', body })
    expect(network.mock.calls.map(([url]) => url)).toEqual([
      '/api/v1/auth/refresh', '/api/v1/conversations/c/messages',
      '/api/v1/auth/refresh', '/api/v1/conversations/c/messages',
    ])
    expect(network.mock.calls[1][1]?.body).toBe(body)
    expect(network.mock.calls[3][1]?.body).toBe(body)
    expect(new Headers(network.mock.calls[3][1]?.headers).get('Authorization')).toBe('Bearer new')
  })

  it('never replays a mutation after an ambiguous network failure', async () => {
    network.mockResolvedValueOnce(session('token')).mockRejectedValueOnce(new TypeError('network'))
    const store = tab()
    await store.start()
    await expect(store.request('/api/v1/conversations', { method: 'POST', body: '{}' })).rejects.toThrow()
    expect(network).toHaveBeenCalledTimes(2)
  })

  it('rechecks inside the lock and shares a concurrent page-load rotation across tabs', async () => {
    const exchange = deferred<Response>()
    network.mockReturnValueOnce(exchange.promise)
    const first = tab(), second = tab()
    const loading = Promise.all([first.start(), second.start()])
    exchange.resolve(session('shared'))
    await loading
    expect(first.getSnapshot().user).toEqual(alice)
    expect(second.getSnapshot().user).toEqual(alice)
    expect(network).toHaveBeenCalledTimes(1)
    network.mockResolvedValueOnce(new Response(null, { status: 204 }))
    await first.logout()
    await vi.waitFor(() => expect(second.getSnapshot().user).toBeNull())
    expect(new Headers(network.mock.calls[1][1]?.headers).get('Authorization')).toBe('Bearer shared')
  })

  it('fences an in-flight rotation and rejects old-user request results at logout', async () => {
    const store = tab()
    const old = deferred<Response>(), refresh = deferred<Response>(), started = deferred<void>()
    network.mockResolvedValueOnce(session('old')).mockReturnValueOnce(old.promise)
      .mockResolvedValueOnce(failure(401)).mockImplementationOnce(() => { started.resolve(); return refresh.promise })
      .mockResolvedValueOnce(new Response(null, { status: 204 }))
    await store.start()
    const oldRequest = store.request('/api/v1/conversations').catch(e => e)
    const expiring = store.request('/api/v1/groups').catch(e => e)
    await started.promise
    const clear = vi.fn()
    store.onClear(clear)
    const logout = store.logout()
    expect(store.getSnapshot().user).toBeNull()
    old.resolve(Response.json({ confidential: 'old' }))
    refresh.resolve(session('stale'))
    await logout
    expect(await oldRequest).toBeInstanceOf(Error)
    expect(await expiring).toBeInstanceOf(Error)
    expect(store.getSnapshot().user).toBeNull()
    expect(clear).toHaveBeenCalled()
    expect(new Headers(network.mock.calls.at(-1)?.[1]?.headers).get('Authorization')).toBe('Bearer old')
  })

  it('clears peer caches when explicit login changes account', async () => {
    const first = tab(), second = tab()
    network.mockResolvedValueOnce(session('alice'))
    await Promise.all([first.start(), second.start()])
    const oldEpoch = second.getSnapshot().epoch
    const clear = vi.fn()
    second.onClear(clear)
    network.mockResolvedValueOnce(session('bob', bob))
    await first.login('b@example.com', 'password-for-test')
    await vi.waitFor(() => expect(second.getSnapshot().user).toEqual(bob))
    expect(second.getSnapshot().epoch).toBeGreaterThan(oldEpoch)
    expect(clear).toHaveBeenCalled()
  })

  it.each(['locks', 'channel'])('requires explicit login when %s is unavailable', async missing => {
    if (missing === 'locks') vi.stubGlobal('navigator', {})
    else vi.stubGlobal('BroadcastChannel', undefined)
    const store = tab()
    await store.start()
    expect(store.getSnapshot()).toMatchObject({ ready: true, user: null, notice: expect.stringMatching(/đăng nhập/i) })
    expect(network).not.toHaveBeenCalled()
    network.mockResolvedValueOnce(session('manual')).mockResolvedValueOnce(failure(401))
    await store.login('a@example.com', 'password-for-test')
    await expect(store.fetch('/api/v1/groups')).rejects.toMatchObject({ status: 401 })
    expect(store.getSnapshot().user).toBeNull()
    expect(network.mock.calls.map(([url]) => url)).toEqual(['/api/v1/auth/login', '/api/v1/groups'])
  })

  it('surfaces Retry-After and explicitly requires login after a lost rotation response', async () => {
    const store = tab()
    network.mockResolvedValueOnce(session('current')).mockResolvedValueOnce(failure(429, 'RATE_LIMITED'))
      .mockResolvedValueOnce(failure(401)).mockRejectedValueOnce(new TypeError('lost response'))
    await store.start()
    await expect(store.request('/api/v1/groups')).rejects.toMatchObject({ status: 429, code: 'RATE_LIMITED', retryAfter: '42', details: { field: 'email' } })
    expect(store.getSnapshot().notice).toContain('42')
    await expect(store.fetch('/api/v1/groups')).rejects.toThrow()
    expect(store.getSnapshot()).toMatchObject({ user: null, notice: expect.stringMatching(/đăng nhập/i) })
    await expect(store.fetch('/api/v1/groups')).rejects.toThrow()
    expect(network).toHaveBeenCalledTimes(4)
  })
})

it('logs out with the expired bearer and cookie without rotating', async () => {
  network.mockResolvedValueOnce(session('expired', alice, 0)).mockResolvedValueOnce(new Response(null, { status: 204 }))
  const store = tab()
  await store.start()
  await store.logout()
  expect(network.mock.calls.map(([url]) => url)).toEqual(['/api/v1/auth/refresh', '/api/v1/auth/logout'])
  const init = network.mock.calls[1][1]!
  expect(init.credentials).toBe('same-origin')
  expect(new Headers(init.headers).get('Authorization')).toBe('Bearer expired')
})

it('fences the result of an explicit login superseded by logout', async () => {
  const response = deferred<Response>(), started = deferred<void>()
  network.mockImplementationOnce(() => { started.resolve(); return response.promise })
    .mockResolvedValueOnce(new Response(null, { status: 204 }))
  const store = tab()
  const login = store.login('a@example.com', 'password-for-test').catch(e => e)
  await started.promise
  const logout = store.logout()
  response.resolve(session('stale'))
  await logout
  expect(await login).toMatchObject({ code: 'SESSION_CHANGED' })
  expect(store.getSnapshot().user).toBeNull()
})

it('rejects a peer login delivered after logout when that login finished before server-side logout', async () => {
  let listener: (e: { data: unknown }) => void = () => {}
  class QueuedBroadcast {
    set onmessage(fn: typeof listener) { listener = fn }
    postMessage() {}
    close() {}
  }
  vi.stubGlobal('BroadcastChannel', QueuedBroadcast)
  const pending = deferred<Response>(), entered = deferred<void>()
  network.mockResolvedValueOnce(session('alice')).mockImplementationOnce(() => { entered.resolve(); return pending.promise })
  const store = tab()
  await store.start()
  const logout = store.logout()
  await entered.promise
  const queued = {
    type: 'grant', reason: 'login',
    grant: { user: bob, token: 'earlier-login', expiresAt: Date.now() + 90000, issuedAt: performance.timeOrigin + performance.now() },
  }
  pending.resolve(new Response(null, { status: 204 }))
  await logout
  listener({ data: queued })
  expect(store.getSnapshot().user).toBeNull()
})

it('rotates once for a fresh page load when an idle peer holds yesterday’s rotation', async () => {
  network.mockResolvedValueOnce(session('old')).mockResolvedValueOnce(session('new'))
  const first = tab(), second = tab()
  await first.start()
  await second.start()
  expect(network.mock.calls.map(([url]) => url)).toEqual(['/api/v1/auth/refresh', '/api/v1/auth/refresh'])
})

it('rejects a repeated 401 after one authenticated retry and clears peer state', async () => {
  const first = tab(), second = tab()
  network.mockResolvedValueOnce(session('old')).mockResolvedValueOnce(failure(401))
    .mockResolvedValueOnce(session('new')).mockResolvedValueOnce(failure(401))
  await Promise.all([first.start(), second.start()])
  await expect(first.fetch('/api/v1/groups')).rejects.toMatchObject({ status: 401 })
  expect(first.getSnapshot().user).toBeNull()
  await vi.waitFor(() => expect(second.getSnapshot().user).toBeNull())
  expect(network).toHaveBeenCalledTimes(4)
})

it('keeps a newer grant when an older request retry finishes with 401', async () => {
  const retry = deferred<Response>(), retryStarted = deferred<void>()
  network.mockResolvedValueOnce(session('first')).mockResolvedValueOnce(failure(401))
    .mockResolvedValueOnce(session('second')).mockImplementationOnce(() => {
      retryStarted.resolve()
      return retry.promise
    })
    .mockResolvedValueOnce(failure(401)).mockResolvedValueOnce(session('third'))
    .mockResolvedValueOnce(Response.json({ ok: true })).mockResolvedValueOnce(Response.json({ ok: true }))
  const store = tab()
  await store.start()
  const older = store.fetch('/api/v1/groups').catch(error => error)
  await retryStarted.promise
  await store.fetch('/api/v1/conversations')
  retry.resolve(failure(401))
  expect(await older).toMatchObject({ status: 401 })
  expect(store.getSnapshot().user).toEqual(alice)
  await store.fetch('/api/v1/groups')
  expect(new Headers(network.mock.calls.at(-1)?.[1]?.headers).get('Authorization')).toBe('Bearer third')
})

it('discards an old 401 when logout completes during response cancellation', async () => {
  const cancelling = deferred<void>(), cancelled = deferred<void>()
  const body = new ReadableStream({ cancel() {
    cancelling.resolve()
    return cancelled.promise
  } })
  network.mockResolvedValueOnce(session('first')).mockResolvedValueOnce(new Response(body, { status: 401 }))
    .mockResolvedValueOnce(new Response(null, { status: 204 }))
  const store = tab()
  await store.start()
  const request = store.fetch('/api/v1/groups').catch(error => error)
  await cancelling.promise
  await store.logout()
  const signedOut = store.getSnapshot()
  cancelled.resolve()
  expect(await request).toMatchObject({ code: 'SESSION_CHANGED' })
  expect(store.getSnapshot()).toBe(signedOut)
})

it('uses explicit login when the browser denies access to its lock manager', async () => {
  vi.stubGlobal('navigator', { locks: { request: async () => {
    throw new DOMException('Locks disabled by browser', 'SecurityError')
  } } })
  const store = tab()
  await store.start()
  expect(network).not.toHaveBeenCalled()
  expect(store.getSnapshot().notice).toMatch(/đăng nhập/i)
  network.mockResolvedValueOnce(session('manual'))
  await store.login('a@example.com', 'password-for-test')
  expect(store.getSnapshot().user).toEqual(alice)
  expect(network.mock.calls.map(([url]) => url)).toEqual(['/api/v1/auth/login'])
})

it('serializes explicit login and logout in one tab even without cross-tab coordination', async () => {
  vi.stubGlobal('navigator', {})
  const loginResponse = deferred<Response>(), loginEntered = deferred<void>()
  network.mockImplementationOnce(() => { loginEntered.resolve(); return loginResponse.promise })
    .mockResolvedValueOnce(new Response(null, { status: 204 }))
  const store = tab()
  await store.start()
  const login = store.login('a@example.com', 'password-for-test').catch(e => e)
  await loginEntered.promise
  const logout = store.logout()
  await new Promise(resolve => setTimeout(resolve, 0))
  const callsBeforeLoginFinished = network.mock.calls.length
  loginResponse.resolve(session('discarded'))
  await Promise.all([login, logout])
  expect(callsBeforeLoginFinished).toBe(1)
  expect(network.mock.calls.map(([url]) => url)).toEqual(['/api/v1/auth/login', '/api/v1/auth/logout'])
  expect(store.getSnapshot().user).toBeNull()
})
