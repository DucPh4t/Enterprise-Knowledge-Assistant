import type { ReactNode } from 'react'
import { ApiError } from '../lib/types'

export function errorMessage(error: unknown) {
  if (!(error instanceof ApiError)) return 'Không thể kết nối. Vui lòng thử lại.'
  if (error.status === 429) {
    const delay = error.retryAfter
    if (delay && /^\d+$/.test(delay)) return `Bạn đã gửi quá nhiều yêu cầu. Vui lòng thử lại sau ${delay} giây.`
    if (delay && Number.isFinite(Date.parse(delay))) {
      return `Bạn đã gửi quá nhiều yêu cầu. Vui lòng thử lại sau ${new Date(delay).toLocaleString('vi-VN')}.`
    }
    return 'Bạn đã gửi quá nhiều yêu cầu. Vui lòng chờ rồi thử lại.'
  }
  switch (error.code) {
    case 'LAST_ACTIVE_ADMIN':
      return 'Hệ thống cần ít nhất một quản trị viên đang hoạt động.'
    case 'STREAM_INCOMPLETE':
    case 'STREAM_PROTOCOL_ERROR':
      return 'Phản hồi bị gián đoạn. Đã kiểm tra lại lịch sử cuộc trò chuyện.'
    case 'ACCESS_REVOKED':
      return 'Quyền truy cập nguồn đã thay đổi. Nội dung không còn khả dụng.'
    case 'SOURCE_VERSION_CHANGED':
      return 'Tài liệu đã có phiên bản mới.'
    case 'INTERRUPTED':
      return 'Yêu cầu đã bị gián đoạn. Bạn có thể gửi lại câu hỏi.'
  }
  if (error.status === 403) return 'Bạn không có quyền thực hiện thao tác này.'
  if (error.status === 404) return 'Nội dung không tồn tại hoặc bạn không có quyền truy cập.'
  return error.message
}

export function Notice({ children, tone = 'error' }: { children: ReactNode; tone?: 'error' | 'warning' | 'info' | 'success' }) {
  return <div className={`notice notice-${tone}`} role={tone === 'error' ? 'alert' : 'status'}>{children}</div>
}

export function Loading({ children = 'Đang tải…' }: { children?: ReactNode }) {
  return <p className="muted loading" role="status">{children}</p>
}

export function Failure({ error, retry }: { error: unknown; retry?: () => void }) {
  return (
    <Notice>
      {errorMessage(error)}
      {retry && <button className="button small notice-action" type="button" onClick={retry}>Thử lại</button>}
    </Notice>
  )
}

export function Empty({ title, children }: { title: string; children?: ReactNode }) {
  return <div className="empty"><strong>{title}</strong>{children && <p>{children}</p>}</div>
}
