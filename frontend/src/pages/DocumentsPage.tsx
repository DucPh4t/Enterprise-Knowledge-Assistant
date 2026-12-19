import { useQuery, useQueryClient } from '@tanstack/react-query'
import { useEffect, useState, type FormEvent } from 'react'
import { Dialog } from '../components/Dialog'
import { DownloadButton } from '../components/DownloadButton'
import { GroupField } from '../components/GroupField'
import { FileTextIcon, SearchIcon, ShieldCheckIcon, SparklesIcon, UploadIcon } from '../components/Icons'
import { Empty, Failure, Loading, Notice } from '../components/Status'
import { json, usePagedResource, useSession } from '../components/requests'
import { auth } from '../lib/auth'
import { ApiError, type DocumentItem, type Job, type User } from '../lib/types'

type DocumentAction =
  | { type: 'upload' }
  | { type: 'version' | 'title' | 'acl' | 'delete'; document: DocumentItem }

const actionLabels = {
  upload: 'Tải tài liệu lên',
  version: 'Phiên bản mới',
  title: 'Đổi tên',
  acl: 'Quyền truy cập',
  delete: 'Xóa tài liệu',
}

const statusLabels: Record<string, string> = {
  QUEUED: 'Chờ xử lý',
  UPLOADED: 'Chờ xử lý',
  PROCESSING: 'Đang xử lý',
  RUNNING: 'Đang xử lý',
  RETRY_WAIT: 'Chờ thử lại',
  FAILED: 'Xử lý thất bại',
  READY: 'Sẵn sàng',
  SUCCEEDED: 'Sẵn sàng',
  SUPERSEDED: 'Đã có phiên bản mới',
}

const pendingStatuses = new Set(['UPLOADED', 'PROCESSING', 'QUEUED', 'RUNNING', 'RETRY_WAIT'])

function documentUrl(id: string) {
  return `/api/v1/documents/${encodeURIComponent(id)}`
}

function jobUrl(id: string) {
  return `/api/v1/jobs/${encodeURIComponent(id)}`
}

function DocumentEditor({
  action, onClose, onSave, onBlocked,
}: {
  action: DocumentAction
  onClose: () => void
  onSave: (message: string) => void
  onBlocked: (error: ApiError) => void
}) {
  const document = 'document' in action ? action.document : null
  const [groups, setGroups] = useState(document?.group_ids ?? [])
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<unknown>(null)
  const [formNotice, setFormNotice] = useState('')
  const titleField = action.type === 'upload' || action.type === 'title'
  const groupField = action.type === 'upload' || action.type === 'acl'
  const fileField = action.type === 'upload' || action.type === 'version'

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    if (busy) return
    const form = new FormData(event.currentTarget)
    const title = String(form.get('title') ?? '').trim()
    setError(null)
    setFormNotice('')
    if (titleField && !title) return setFormNotice('Nhập tiêu đề tài liệu.')
    if (groupField && !groups.length) return setFormNotice('Chọn ít nhất một nhóm truy cập.')
    const url = document ? documentUrl(document.id) : '/api/v1/documents'
    setBusy(true)
    try {
      if (fileField) {
        const file = form.get('file')
        if (!(file instanceof File) || !file.size) {
          setFormNotice('Chọn tệp tài liệu có nội dung.')
          return
        }
        const effectiveFrom = form.get('effective_from')
        const metadata = {
          ...(action.type === 'upload' ? { title, group_ids: groups } : {}),
          ...(effectiveFrom ? { effective_from: effectiveFrom } : {}),
        }
        const upload = new FormData()
        upload.append('file', file)
        upload.append('metadata', JSON.stringify(metadata))
        await auth.request(action.type === 'version' ? `${url}/versions` : url, { method: 'POST', body: upload })
        onSave('Đã nhận tệp. Bạn có thể theo dõi trạng thái xử lý trong danh sách.')
      } else if (action.type === 'title') {
        await auth.request(url, json('PATCH', { title }))
        onSave('Đã đổi tên tài liệu.')
      } else if (action.type === 'acl') {
        await auth.request(`${url}/acl`, json('PUT', { group_ids: groups }))
        onSave('Đã cập nhật quyền truy cập.')
      } else {
        await auth.request(url, { method: 'DELETE' })
        onSave('Đã xóa tài liệu.')
      }
    } catch (failure) {
      if (document && failure instanceof ApiError && [403, 404].includes(failure.status)) onBlocked(failure)
      else setError(failure)
    } finally {
      setBusy(false)
    }
  }

  const label = action.type === 'delete' ? 'Xác nhận xóa' : fileField ? 'Tải lên' : 'Lưu thay đổi'
  return (
    <Dialog title={actionLabels[action.type]} busy={busy} onClose={onClose}>
      <form className="form-stack" onSubmit={submit} aria-busy={busy}>
        {action.type === 'delete' && <p>Bạn có muốn xóa tài liệu <strong>{document?.title}</strong>?</p>}
        {document && action.type !== 'delete' && action.type !== 'title' && <p className="muted">{document.title}</p>}
        {titleField && (
          <label className="field">Tiêu đề
            <input name="title" defaultValue={document?.title} maxLength={200} required disabled={busy} />
          </label>
        )}
        {fileField && (
          <>
            <label className="field">Tệp tài liệu
              <input name="file" type="file" accept=".pdf,.docx,.md,.txt" required disabled={busy} />
              <small className="muted">PDF, DOCX, Markdown hoặc TXT.</small>
            </label>
            <label className="field">Ngày hiệu lực (không bắt buộc)
              <input name="effective_from" type="date" disabled={busy} />
            </label>
          </>
        )}
        {groupField && <GroupField ids={groups} onChange={setGroups} required disabled={busy} />}
        {formNotice && <Notice>{formNotice}</Notice>}
        {error != null && <Failure error={error} />}
        <div className="form-actions">
          <button className={`button ${action.type === 'delete' ? 'danger' : 'primary'}`} type="submit" disabled={busy}>
            {busy ? 'Đang gửi…' : label}
          </button>
        </div>
      </form>
    </Dialog>
  )
}

function DocumentRow({
  document, user, onEdit, onRefresh,
}: {
  document: DocumentItem
  user: User
  onEdit: (action: DocumentAction) => void
  onRefresh: () => void
}) {
  const { epoch } = useSession()
  const manageable = user.role === 'admin' || (user.role === 'manager' && document.owner_id === user.id)
  const jobId = manageable ? document.latest_job_id : null
  const job = useQuery({
    queryKey: ['job', jobId, epoch],
    queryFn: ({ signal }) => auth.request<Job>(jobUrl(jobId!), { signal }),
    enabled: Boolean(jobId),
    refetchInterval: ({ state }) => state.error || (state.data && !pendingStatuses.has(state.data.status)) ? false : 1_250,
  })
  const [retrying, setRetrying] = useState(false)
  const [retryError, setRetryError] = useState<unknown>(null)
  const forbiddenJob = job.error instanceof ApiError && [403, 404].includes(job.error.status)
  const latestJobStatus = job.isSuccess ? job.data.status : null
  const latestStatus = document.latest_version_status ?? document.latest_version?.status
  const status = latestJobStatus ?? latestStatus ?? (document.active_version_id ? 'READY' : 'UPLOADED')

  useEffect(() => {
    if (forbiddenJob || (latestJobStatus === 'SUCCEEDED' && latestStatus !== 'READY')
      || (latestJobStatus === 'FAILED' && latestStatus !== 'FAILED')) onRefresh()
  }, [forbiddenJob, latestJobStatus, latestStatus, onRefresh])

  async function retry() {
    if (!jobId || retrying) return
    setRetrying(true)
    setRetryError(null)
    try {
      await auth.request(`${jobUrl(jobId)}/retry`, { method: 'POST' })
      onRefresh()
    } catch (failure) {
      setRetryError(failure)
      if (failure instanceof ApiError && [403, 404, 409].includes(failure.status)) onRefresh()
    } finally {
      setRetrying(false)
    }
  }

  return (
    <tr>
      <th scope="row">
        <div className="entity-cell">
          <span className="entity-icon" aria-hidden="true"><FileTextIcon width={16} height={16} /></span>
          <div>
            <span className="table-title">{document.title}</span>
            {document.latest_version && <small className="muted">{document.latest_version.original_filename}</small>}
          </div>
        </div>
      </th>
      <td><span className="version-badge">{document.latest_version ? `v${document.latest_version.version_number}` : 'Chưa có'}</span></td>
      <td>
        <span className={`status-pill ${status === 'FAILED' ? 'status-failed' : pendingStatuses.has(status) ? 'status-pending' : 'status-ready'}`}>
          {statusLabels[status] ?? status}
        </span>
        {job.isSuccess && status === 'FAILED' && job.data.error_detail_safe && <small className="muted job-detail">{job.data.error_detail_safe}</small>}
        {job.isError && !forbiddenJob && <Failure error={job.error} retry={() => void job.refetch()} />}
      </td>
      <td>
        <div className="button-row table-actions">
          {document.active_version_id && <DownloadButton key={document.active_version_id} documentId={document.id}
            versionId={document.active_version_id} onUnavailable={onRefresh} />}
          {!forbiddenJob && manageable && (
            <>
              <button className="button small" type="button" onClick={() => onEdit({ type: 'version', document })}
                disabled={pendingStatuses.has(status)}>{actionLabels.version}</button>
              <button className="button small" type="button" onClick={() => onEdit({ type: 'title', document })}>{actionLabels.title}</button>
            </>
          )}
          {!forbiddenJob && user.role === 'admin' && (
            <>
              <button className="button small" type="button" onClick={() => onEdit({ type: 'acl', document })}>{actionLabels.acl}</button>
              <button className="button small danger-text" type="button" onClick={() => onEdit({ type: 'delete', document })}>Xóa</button>
            </>
          )}
          {!forbiddenJob && document.can_retry && jobId && status === 'FAILED' && (
            <button className="button small" type="button" onClick={() => void retry()} disabled={retrying}>
              {retrying ? 'Đang thử lại…' : 'Thử lại'}
            </button>
          )}
        </div>
        {retryError != null && <Failure error={retryError} />}
      </td>
    </tr>
  )
}

export function DocumentsPage({ user }: { user: User }) {
  const client = useQueryClient()
  const [search, setSearch] = useState('')
  const [filter, setFilter] = useState('')
  const [editor, setEditor] = useState<DocumentAction | null>(null)
  const [notice, setNotice] = useState('')
  const [actionError, setActionError] = useState<ApiError | null>(null)
  const query = usePagedResource<DocumentItem>(['documents', filter], '/api/v1/documents',
    filter ? { limit: '20', q: filter } : { limit: '20' })
  const [stableRefresh] = useState(() => () => { void client.invalidateQueries({ queryKey: ['documents'] }) })
  const items = query.data?.pages.flatMap((page) => page.items) ?? []
  const readyCount = items.filter((doc) => {
    const st = doc.latest_version_status ?? doc.latest_version?.status ?? (doc.active_version_id ? 'READY' : 'UPLOADED')
    return st === 'READY' || Boolean(doc.active_version_id)
  }).length

  function openEditor(action: DocumentAction) {
    setNotice('')
    setActionError(null)
    setEditor(action)
  }

  function onSave(message: string) {
    if (editor?.type === 'upload') {
      setSearch('')
      setFilter('')
    }
    setEditor(null)
    setNotice(message)
    stableRefresh()
  }

  return (
    <section className="management" aria-labelledby="documents-title">
      <header className="page-header">
        <div className="page-heading">
          <span className="header-eyebrow">Quản trị kho tri thức</span>
          <h1 id="documents-title">Tài liệu</h1>
          <p className="muted">Kho tri thức nội bộ có kiểm soát phiên bản hiệu lực và quyền truy cập theo nhóm.</p>
        </div>
        {user.role !== 'employee' && <button className="button primary" type="button" onClick={() => openEditor({ type: 'upload' })}><UploadIcon width={16} height={16} />Tải tài liệu lên</button>}
      </header>

      {query.isSuccess && (
        <div className="kpi-grid" aria-label="Tổng quan kho tài liệu">
          <div className="kpi-card">
            <span className="kpi-icon tone-terracotta"><FileTextIcon width={17} height={17} /></span>
            <div>
              <span className="kpi-label">Tài liệu trong phạm vi</span>
              <strong className="kpi-value">{items.length}{query.hasNextPage ? '+' : ''}</strong>
            </div>
          </div>
          <div className="kpi-card">
            <span className="kpi-icon tone-sage"><SparklesIcon width={17} height={17} /></span>
            <div>
              <span className="kpi-label">Sẵn sàng truy xuất RAG</span>
              <strong className="kpi-value">{readyCount}</strong>
            </div>
          </div>
          <div className="kpi-card">
            <span className="kpi-icon tone-indigo"><ShieldCheckIcon width={17} height={17} /></span>
            <div>
              <span className="kpi-label">Cơ chế bảo vệ</span>
              <strong className="kpi-value kpi-text">RBAC · Group ACL</strong>
            </div>
          </div>
        </div>
      )}

      <form className="table-filter" onSubmit={(event) => { event.preventDefault(); setFilter(search.trim()) }}>
        <label className="field search-field">
          <span className="sr-only">Tìm tài liệu</span>
          <span className="input-icon-wrap">
            <SearchIcon className="input-icon" />
            <input
              name="search"
              type="search"
              placeholder="Tìm kiếm theo tiêu đề tài liệu…"
              value={search}
              maxLength={200}
              onChange={(event) => setSearch(event.target.value)}
            />
          </span>
        </label>
        <button className="button" type="submit">Tìm kiếm</button>
        {filter && <button className="button" type="button" onClick={() => { setSearch(''); setFilter('') }}>Xóa bộ lọc</button>}
        <span className="filter-meta">Định dạng hỗ trợ: PDF · DOCX · MD · TXT</span>
      </form>
      {actionError && <Failure error={actionError} />}
      {notice && <Notice tone="success">{notice}</Notice>}
      {query.isPending && <Loading>Đang tải tài liệu…</Loading>}
      {query.isError && <Failure error={query.error} retry={() => void query.refetch()} />}
      {query.isSuccess && (
        <>
          {items.length === 0 ? <Empty title={filter ? 'Không tìm thấy tài liệu phù hợp.' : 'Chưa có tài liệu.'} /> : (
            <div className="table-wrap" tabIndex={0} role="region" aria-label="Bảng tài liệu">
              <table>
                <thead><tr><th scope="col">Tên tài liệu</th><th scope="col">Phiên bản</th><th scope="col">Trạng thái</th><th scope="col">Thao tác</th></tr></thead>
                <tbody>{items.map((document) => <DocumentRow key={document.id} document={document} user={user} onEdit={openEditor} onRefresh={stableRefresh} />)}</tbody>
              </table>
            </div>
          )}
          {query.hasNextPage && <button className="button" type="button" disabled={query.isFetching}
            onClick={() => void query.fetchNextPage()}>{query.isFetchingNextPage ? 'Đang tải…' : 'Xem thêm tài liệu'}</button>}
        </>
      )}
      {editor && !query.isError && <DocumentEditor action={editor} onClose={() => setEditor(null)} onSave={onSave} onBlocked={(failure) => {
        setEditor(null)
        setActionError(failure)
        stableRefresh()
      }} />}
    </section>
  )
}
