import { ApiError, isRecord } from './types'
import type { CitationItem, Locator } from './types'

const protocolError = () => new ApiError(0, 'STREAM_PROTOCOL_ERROR', 'Dữ liệu trả lời không đúng định dạng.')
const incomplete = () => new ApiError(0, 'STREAM_INCOMPLETE', 'Luồng trả lời bị gián đoạn. Vui lòng tải lại hội thoại.')
const maxFrameBytes = 1024 * 1024

export interface SSEFrame { event: string; data: unknown }

/** Decode complete lines independently of transport chunk boundaries. CRLF counts as one newline. */
export async function* parseSSE(stream: ReadableStream<Uint8Array>, signal?: AbortSignal): AsyncGenerator<SSEFrame> {
  const reader = stream.getReader()
  const decoder = new TextDecoder('utf-8', { fatal: true })
  function decode(bytes: Uint8Array, streaming = false) {
    try { return decoder.decode(bytes, { stream: streaming }) } catch { throw protocolError() }
  }
  const abort = () => { void reader.cancel(signal?.reason).catch(() => undefined) }
  signal?.addEventListener('abort', abort, { once: true })
  let eof = false
  let skipLF = false
  let size = 0
  let event = ''
  let line = ''
  let data: string[] = []
  try {
    while (true) {
      signal?.throwIfAborted()
      const chunk = await reader.read()
      signal?.throwIfAborted()
      if (chunk.done) {
        eof = true
        if (size || line || data.length || event) throw incomplete()
        break
      }
      const bytes = chunk.value
      let start = 0
      for (let i = 0; i < bytes.length; i++) {
        const byte = bytes[i]
        if (skipLF) {
          skipLF = false
          if (byte === 10) { start = i + 1; continue }
        }
        if (++size > maxFrameBytes) throw protocolError()
        if (byte !== 10 && byte !== 13) continue
        skipLF = byte === 13
        line += decode(bytes.subarray(start, i))
        start = i + 1
        if (line === '') {
          if (data.length) {
            let payload: unknown
            try { payload = JSON.parse(data.join('\n')) } catch { throw protocolError() }
            yield { event: event || 'message', data: payload }
          }
          event = ''
          data = []
          size = 0
        } else {
          const split = line.indexOf(':')
          const field = split < 0 ? line : line.slice(0, split)
          const value = split < 0 ? '' : line.slice(split + 1).replace(/^ /, '')
          if (field === 'data') data.push(value)
          if (field === 'event') event = value
          line = ''
        }
      }
      if (start < bytes.length) line += decode(bytes.subarray(start), true)
    }
  } catch (error) {
    signal?.throwIfAborted()
    if (error instanceof ApiError) throw error
    throw incomplete()
  } finally {
    signal?.removeEventListener('abort', abort)
    if (!eof) await reader.cancel().catch(() => undefined)
    reader.releaseLock()
  }
}

interface Meta {
  request_id: string
  message_id: string
  turn_index: number
  client_request_id: string
  visibility_status: string
}
interface Done {
  storage_status: 'completed'
  answer_status: string | null
  visibility_status: string
  error_code: string | null
  message_id: string
}
export type ValidatedEvent =
  | { event: 'meta'; data: Meta }
  | { event: 'progress'; data: { stage: string } }
  | { event: 'delta'; data: { text: string } }
  | { event: 'citations'; data: { items: CitationItem[] } }
  | { event: 'done'; data: Done }

function isLocator(value: unknown): value is Locator {
  if (!isRecord(value) || (value.section !== null && typeof value.section !== 'string')) return false
  return ['page', 'line_start', 'line_end', 'paragraph_start', 'paragraph_end']
    .every(key => value[key] === null || Number.isInteger(value[key]))
}

function isCitation(value: unknown): value is CitationItem {
  if (!isRecord(value) || !isLocator(value.locator)) return false
  return ['label', 'chunk_id', 'document_id', 'version_id', 'title', 'effective_from', 'snippet', 'source_path']
    .every(key => typeof value[key] === 'string')
    && Number.isInteger(value.version_number) && typeof value.is_stale === 'boolean' && isLocator(value)
}

export async function readValidatedStream(response: Response, onEvent: (event: ValidatedEvent) => void, signal?: AbortSignal): Promise<void> {
  if (!response.ok) throw await ApiError.fromResponse(response)
  if (!response.body || response.headers.get('content-type')?.split(';')[0].trim() !== 'text/event-stream') throw protocolError()
  let stage: 'start' | 'meta' | 'progress' | 'delta' | 'citations' | 'done' = 'start'
  let messageId = ''
  let terminal: Done | undefined
  for await (const { event, data } of parseSSE(response.body, signal)) {
    signal?.throwIfAborted()
    if (!isRecord(data) || stage === 'done') throw protocolError()
    if (event === 'error') {
      const error = isRecord(data.error) ? data.error : data
      if (typeof error.code !== 'string' || typeof error.message !== 'string') throw protocolError()
      const details = isRecord(error.details) ? error.details : typeof error.message_id === 'string' ? { message_id: error.message_id } : null
      throw new ApiError(0, error.code, error.message, null, details)
    }
    switch (event) {
      case 'meta': {
        const { request_id, message_id, turn_index, client_request_id, visibility_status } = data
        if (stage !== 'start' || typeof request_id !== 'string' || typeof message_id !== 'string' ||
            typeof turn_index !== 'number' || !Number.isInteger(turn_index) || typeof client_request_id !== 'string' || typeof visibility_status !== 'string') throw protocolError()
        messageId = message_id
        onEvent({ event, data: { request_id, message_id, turn_index, client_request_id, visibility_status } })
        break
      }
      case 'progress':
        if ((stage !== 'meta' && stage !== 'progress') || typeof data.stage !== 'string') throw protocolError()
        onEvent({ event, data: { stage: data.stage } })
        break
      case 'delta':
        if ((stage !== 'progress' && stage !== 'delta') || typeof data.text !== 'string') throw protocolError()
        onEvent({ event, data: { text: data.text } })
        break
      case 'citations':
        if (stage !== 'delta' || !Array.isArray(data.items) || !data.items.every(isCitation)) throw protocolError()
        onEvent({ event, data: { items: data.items } })
        break
      case 'done': {
        const { message_id, storage_status, answer_status, visibility_status, error_code } = data
        if (stage !== 'citations' || message_id !== messageId || storage_status !== 'completed' || typeof visibility_status !== 'string' ||
            (answer_status !== null && typeof answer_status !== 'string') || (error_code !== null && typeof error_code !== 'string')) throw protocolError()
        terminal = { message_id: messageId, storage_status, answer_status, visibility_status, error_code }
        break
      }
      default: throw protocolError()
    }
    stage = event
  }
  signal?.throwIfAborted()
  if (!terminal) throw incomplete()
  onEvent({ event: 'done', data: terminal })
}
