import { expect, it, vi } from 'vitest'
import { parseSSE, readValidatedStream } from './sse'

const frame = (event: string, data: unknown) => 'event: ' + event + '\r\ndata: ' + JSON.stringify(data) + '\r\n\r\n'
const meta = frame('meta', { request_id: 'r', message_id: 'm', client_request_id: 'c', turn_index: 2, visibility_status: 'visible' })
const progress = frame('progress', { stage: 'retrieving' })
const delta = frame('delta', { text: 'Nghỉ phép năm ☀️' })
const citations = frame('citations', { items: [] })
const done = frame('done', { message_id: 'm', storage_status: 'completed', visibility_status: 'visible', answer_status: 'answered', error_code: null })
function response(text: string) {
  const bytes = new TextEncoder().encode(text)
  return new Response(new ReadableStream({
    start(controller) {
      for (const byte of bytes) controller.enqueue(Uint8Array.of(byte))
      controller.close()
    },
  }), { headers: { 'Content-Type': 'text/event-stream; charset=utf-8' } })
}

it('decodes one-byte UTF8 chunks, split CRLF and heartbeat comments', async () => {
  const events = vi.fn()
  await readValidatedStream(response(': ping\r\n\r\n' + meta + progress + delta + citations + done), events)
  expect(events.mock.calls.map(([e]) => e.event)).toEqual(['meta', 'progress', 'delta', 'citations', 'done'])
  expect(events.mock.calls[2][0].data.text).toBe('Nghỉ phép năm ☀️')
})

it('joins multiple data lines and supports LF/CR delimiters', async () => {
  const events = []
  for await (const item of parseSSE(response('event: custom\rdata: {"a":\rdata: 1}\r\r: ping\n\n').body!)) events.push(item)
  expect(events).toEqual([{ event: 'custom', data: { a: 1 } }])
})

it.each([
  [meta + progress, 'STREAM_INCOMPLETE'],
  [meta + progress + delta + citations + done.trimEnd(), 'STREAM_INCOMPLETE'],
  [meta + delta + citations + done, 'STREAM_PROTOCOL_ERROR'],
  [meta + progress + citations + done, 'STREAM_PROTOCOL_ERROR'],
  [meta + progress + delta + done, 'STREAM_PROTOCOL_ERROR'],
  [meta + progress + delta + citations + done + delta, 'STREAM_PROTOCOL_ERROR'],
  [meta + progress + frame('delta', { text: 4 }), 'STREAM_PROTOCOL_ERROR'],
  [meta + progress + delta + frame('citations', { items: [{}] }), 'STREAM_PROTOCOL_ERROR'],
  [meta + progress + delta + citations + done.replace('"m"', '"x"'), 'STREAM_PROTOCOL_ERROR'],
  [meta + 'event: delta\ndata: {invalid}\n\n', 'STREAM_PROTOCOL_ERROR'],
])('rejects malformed or incomplete streams (case %#)', async (stream, code) => {
  await expect(readValidatedStream(response(stream), vi.fn())).rejects.toMatchObject({ code })
})

it.each(['ACCESS_REVOKED', 'SOURCE_VERSION_CHANGED', 'INTERRUPTED'])('preserves terminal %s error and stops callbacks', async code => {
  const events = vi.fn()
  await expect(readValidatedStream(response(meta + progress + delta + frame('error', { code, message: 'Dừng', message_id: 'm' }) + citations + done), events))
    .rejects.toMatchObject({ code })
  expect(events.mock.calls.map(([e]) => e.event)).toEqual(['meta', 'progress', 'delta'])
})

it('bounds unterminated frames without waiting for EOF', async () => {
  const cancel = vi.fn()
  const stream = new ReadableStream<Uint8Array>({
    start(controller) { controller.enqueue(new Uint8Array(1024 * 1024 + 1).fill(97)) }, cancel,
  })
  await expect(parseSSE(stream).next()).rejects.toMatchObject({ code: 'STREAM_PROTOCOL_ERROR' })
  expect(cancel).toHaveBeenCalled()
})

it('cancels an idle reader on abort', async () => {
  const cancel = vi.fn(), abort = new AbortController()
  const next = parseSSE(new ReadableStream({ cancel }), abort.signal).next()
  abort.abort()
  await expect(next).rejects.toMatchObject({ name: 'AbortError' })
  expect(cancel).toHaveBeenCalled()
})
