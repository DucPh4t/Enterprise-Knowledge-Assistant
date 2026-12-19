import { useQueryClient } from '@tanstack/react-query'
import { useState, type FormEvent } from 'react'
import { Dialog } from '../components/Dialog'
import { GroupField } from '../components/GroupField'
import { LayersIcon, PlusIcon, ShieldCheckIcon, UsersIcon } from '../components/Icons'
import { Empty, Failure, Loading, Notice } from '../components/Status'
import { initialsOf, roleNames } from '../components/WorkspaceShell'
import { json, usePagedResource } from '../components/requests'
import { auth } from '../lib/auth'
import { ApiError, type AdminUser } from '../lib/types'

function UserEditor({
  user, onClose, onSave, onBlocked,
}: {
  user: AdminUser | null
  onClose: () => void
  onSave: (message: string) => void
  onBlocked: () => void
}) {
  const [groups, setGroups] = useState(user?.group_ids ?? [])
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<unknown>(null)
  const [formNotice, setFormNotice] = useState('')

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    if (busy) return
    const form = new FormData(event.currentTarget)
    const role = String(form.get('role'))
    setError(null)
    setFormNotice('')
    setBusy(true)
    try {
      if (user) {
        await auth.request(`/api/v1/admin/users/${encodeURIComponent(user.id)}`, json('PATCH', {
          role, is_active: form.has('is_active'), group_ids: groups,
        }))
        onSave('Đã cập nhật người dùng.')
      } else {
        const name = String(form.get('name')).trim()
        const password = String(form.get('password'))
        const length = Array.from(password).length
        if (!name) return setFormNotice('Nhập tên hiển thị.')
        if (length < 12 || length > 128) return setFormNotice('Mật khẩu phải có từ 12 đến 128 ký tự.')
        await auth.request('/api/v1/admin/users', json('POST', {
          email: String(form.get('email')).trim(), name, password, role, group_ids: groups,
        }))
        onSave('Đã thêm người dùng.')
      }
    } catch (failure) {
      setError(failure)
      if (failure instanceof ApiError && failure.status === 403) onBlocked()
    } finally {
      setBusy(false)
    }
  }

  return (
    <Dialog title={user ? 'Chỉnh sửa người dùng' : 'Thêm người dùng'} busy={busy} onClose={onClose}>
      <form className="form-stack" onSubmit={submit} aria-busy={busy}>
        {user ? (
          <p><strong>{user.display_name}</strong><br /><span className="muted">{user.email}</span></p>
        ) : (
          <>
            <label className="field">Tên hiển thị
              <input name="name" autoComplete="off" maxLength={100} required disabled={busy} />
            </label>
            <label className="field">Email
              <input name="email" type="email" autoComplete="off" maxLength={254} required disabled={busy} />
            </label>
            <label className="field">Mật khẩu
              <input name="password" type="password" autoComplete="new-password" minLength={12} maxLength={256} required disabled={busy} />
              <small className="muted">12 đến 128 ký tự.</small>
            </label>
          </>
        )}
        <label className="field">Vai trò
          <select name="role" defaultValue={user?.role ?? 'employee'} disabled={busy}>
            {Object.entries(roleNames).map(([role, label]) => <option key={role} value={role}>{label}</option>)}
          </select>
        </label>
        {user && <label className="check"><input name="is_active" type="checkbox" defaultChecked={user.is_active} disabled={busy} />Đang hoạt động</label>}
        <GroupField ids={groups} onChange={setGroups} includeAll={false} disabled={busy} />
        {formNotice && <Notice>{formNotice}</Notice>}
        {error != null && <Failure error={error} />}
        <div className="form-actions">
          <button className="button primary" type="submit" disabled={busy}>{busy ? 'Đang gửi…' : user ? 'Lưu thay đổi' : 'Tạo người dùng'}</button>
        </div>
      </form>
    </Dialog>
  )
}

export function UsersPage() {
  const client = useQueryClient()
  const [editor, setEditor] = useState<{ user: AdminUser | null } | null>(null)
  const [notice, setNotice] = useState('')
  const query = usePagedResource<AdminUser>(['admin-users'], '/api/v1/admin/users', { limit: '20' })
  const users = query.data?.pages.flatMap((page) => page.items) ?? []
  const activeCount = users.filter((item) => item.is_active).length
  const privilegedCount = users.filter((item) => item.role === 'admin' || item.role === 'manager').length

  function refresh() {
    void client.invalidateQueries({ queryKey: ['admin-users'] })
  }

  return (
    <section className="management" aria-labelledby="users-title">
      <header className="page-header">
        <div className="page-heading">
          <span className="header-eyebrow">Định danh &amp; phân quyền hệ thống</span>
          <h1 id="users-title">Quản lý người dùng</h1>
          <p className="muted">Quản trị định danh, vai trò hệ thống và phân nhóm quyền truy cập tài liệu ACL.</p>
        </div>
        {!query.isError && <button className="button primary" type="button" onClick={() => setEditor({ user: null })}><PlusIcon width={16} height={16} />Thêm người dùng</button>}
      </header>

      {query.isSuccess && users.length > 0 && (
        <div className="kpi-grid" aria-label="Tổng quan tài khoản">
          <div className="kpi-card">
            <span className="kpi-icon tone-terracotta"><UsersIcon width={17} height={17} /></span>
            <div>
              <span className="kpi-label">Tài khoản hiển thị</span>
              <strong className="kpi-value">{users.length}{query.hasNextPage ? '+' : ''}</strong>
            </div>
          </div>
          <div className="kpi-card">
            <span className="kpi-icon tone-sage"><ShieldCheckIcon width={17} height={17} /></span>
            <div>
              <span className="kpi-label">Đang hoạt động</span>
              <strong className="kpi-value">{activeCount}</strong>
            </div>
          </div>
          <div className="kpi-card">
            <span className="kpi-icon tone-indigo"><LayersIcon width={17} height={17} /></span>
            <div>
              <span className="kpi-label">Quản trị &amp; Quản lý</span>
              <strong className="kpi-value">{privilegedCount}</strong>
            </div>
          </div>
        </div>
      )}

      {notice && <Notice tone="success">{notice}</Notice>}
      {query.isPending && <Loading>Đang tải danh sách người dùng…</Loading>}
      {query.isError && <Failure error={query.error} retry={() => void query.refetch()} />}
      {query.isSuccess && (
        <>
          {users.length === 0 ? <Empty title="Chưa có người dùng." /> : (
            <div className="table-wrap" tabIndex={0} role="region" aria-label="Bảng người dùng">
              <table>
                <thead><tr><th scope="col">Tài khoản</th><th scope="col">Vai trò</th><th scope="col">Trạng thái</th><th scope="col">Nhóm ACL</th><th scope="col">Thao tác</th></tr></thead>
                <tbody>
                  {users.map((user) => (
                    <tr key={user.id}>
                      <th scope="row">
                        <div className="entity-cell">
                          <span className={`user-avatar avatar-${user.role}`} aria-hidden="true">{initialsOf(user.display_name)}</span>
                          <div>
                            <span className="table-title">{user.display_name}</span>
                            <small className="muted">{user.email}</small>
                          </div>
                        </div>
                      </th>
                      <td><span className={`role-chip role-${user.role}`}>{roleNames[user.role]}</span></td>
                      <td><span className={`status-pill ${user.is_active ? 'status-ready' : 'status-pending'}`}>
                        {user.is_active ? 'Đang hoạt động' : 'Đã vô hiệu hóa'}
                      </span></td>
                      <td>
                        <span className={`group-chip ${user.group_ids.length === 0 ? 'group-chip-empty' : ''}`}>
                          {user.group_ids.length > 0 ? `${user.group_ids.length} nhóm` : 'Chưa gán'}
                        </span>
                      </td>
                      <td><button className="button small" type="button" onClick={() => setEditor({ user })}
                        aria-label={`Chỉnh sửa ${user.display_name}`}>Chỉnh sửa</button></td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
          {query.hasNextPage && <button className="button" type="button" disabled={query.isFetching}
            onClick={() => void query.fetchNextPage()}>{query.isFetchingNextPage ? 'Đang tải…' : 'Xem thêm người dùng'}</button>}
        </>
      )}
      {editor && !query.isError && (
        <UserEditor user={editor.user} onClose={() => setEditor(null)} onBlocked={refresh} onSave={(message) => {
          setEditor(null)
          setNotice(message)
          refresh()
        }} />
      )}
    </section>
  )
}
