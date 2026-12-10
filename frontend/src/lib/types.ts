export type Role = 'employee' | 'manager' | 'admin'
export interface Group {
  id: string
  slug: string
  name: string
  is_system?: boolean
}
export interface User {
  id: string
  email: string
  display_name: string
  role: Role
  groups: Group[]
}
export interface AdminUser extends Omit<User, 'groups'> {
  is_active: boolean
  group_ids: string[]
  created_at: string
}

export interface Locator {
  page: number | null
  section: string | null
  line_start: number | null
  line_end: number | null
  paragraph_start: number | null
  paragraph_end: number | null
}
export interface CitationItem extends Locator {
  label: string
  chunk_id: string
  document_id: string
  version_id: string
  title: string
  version_number: number
  effective_from: string
  locator: Locator
  snippet: string
  is_stale: boolean
  source_path: string
}
export interface Conversation {
  id: string
  title: string
  created_at: string
  updated_at: string
}
export interface MessageItem {
  message_id: string
  turn_index: number
  role: 'user' | 'assistant'
  storage_status: string
  client_request_id: string | null
  conversation_id: string | null
  content: string | null
  answer: string | null
  answer_status: string | null
  error_code: string | null
  visibility_status: string | null
  citations: CitationItem[]
}
export interface DocumentVersion {
  id: string
  version_number: number
  status: string
  original_filename: string
  mime: string
  size_bytes: number
  effective_from: string
  created_at: string
}
export interface DocumentItem {
  id: string
  title: string
  status: string
  owner_id: string
  active_version_id: string | null
  group_ids: string[]
  created_at: string
  latest_version: DocumentVersion | null
  latest_version_id: string | null
  latest_version_status: string | null
  latest_job_id: string | null
  can_retry: boolean
}
export interface Job {
  id: string
  version_id: string
  document_id: string
  status: string
  attempt: number
  max_attempts: number
  is_retriable: boolean
  error_code: string | null
  error_detail_safe: string | null
  created_at: string
  started_at: string | null
  finished_at: string | null
}

export function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value)
}

export class ApiError extends Error {
  constructor(
    readonly status: number,
    readonly code: string,
    message: string,
    readonly retryAfter: string | null = null,
    readonly details: Record<string, unknown> | null = null,
  ) {
    super(message)
    this.name = 'ApiError'
  }

  static async fromResponse(response: Response): Promise<ApiError> {
    const body: unknown = await response.json().catch(() => null)
    const error = isRecord(body) && isRecord(body.error) ? body.error : {}
    const retryAfter = response.headers.get('Retry-After')
    const message = response.status === 429
      ? 'Quá nhiều yêu cầu. ' + (retryAfter ? 'Vui lòng thử lại sau ' + retryAfter + ' giây.' : 'Vui lòng thử lại sau.')
      : typeof error.message === 'string' ? error.message : 'Yêu cầu không thành công.'
    return new ApiError(response.status, typeof error.code === 'string' ? error.code : 'HTTP_ERROR',
      message, retryAfter, isRecord(error.details) ? error.details : null)
  }
}
