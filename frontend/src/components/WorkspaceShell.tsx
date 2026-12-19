import { useLayoutEffect, useState, type ReactNode } from 'react'
import { NavLink, useLocation } from 'react-router-dom'
import { auth } from '../lib/auth'
import type { Conversation, Role, User } from '../lib/types'
import { Dialog } from './Dialog'
import { BrandLogoIcon, FileTextIcon, LogOutIcon, MessageSquareIcon, PlusIcon, UsersIcon } from './Icons'
import { Failure, Loading } from './Status'
import { usePagedResource } from './requests'
import { discardWorkspace, saveRoute } from './workspace'

export const roleNames: Record<Role, string> = {
  employee: 'Nhân viên',
  manager: 'Quản lý',
  admin: 'Quản trị viên',
}

export function initialsOf(name: string) {
  const parts = name.trim().split(/\s+/).filter(Boolean)
  if (parts.length === 0) return 'EK'
  if (parts.length === 1) return Array.from(parts[0]).slice(0, 2).join('').toUpperCase()
  return (Array.from(parts[0])[0] + Array.from(parts[parts.length - 1])[0]).toUpperCase()
}

export function WorkspaceShell({ user, children }: { user: User; children: ReactNode }) {
  const { pathname } = useLocation()
  const [menuOpen, setMenuOpen] = useState(false)
  const [signingOut, setSigningOut] = useState(false)
  const [logoutError, setLogoutError] = useState<unknown>(null)
  const conversations = usePagedResource<Conversation>(['conversations'], '/api/v1/conversations', { limit: '20' })

  useLayoutEffect(() => saveRoute(user.id, pathname), [user.id, pathname])

  async function logout() {
    setSigningOut(true)
    setLogoutError(null)
    discardWorkspace()
    try {
      await auth.logout()
    } catch (failure) {
      setLogoutError(failure)
    } finally {
      setSigningOut(false)
    }
  }

  function closeMenu() {
    setMenuOpen(false)
  }

  const navigation = (
    <>
      <div className="brand">
        <span className="brand-mark" aria-hidden="true"><BrandLogoIcon width={30} height={30} /></span>
        <div className="brand-copy">
          <span>Trợ lý tri thức</span>
          <small>Enterprise AI · v1.0</small>
        </div>
      </div>
      <nav className="workspace-nav" aria-label="Không gian làm việc">
        <NavLink to="/chat" onClick={closeMenu}><MessageSquareIcon />Chat</NavLink>
        <NavLink to="/documents" onClick={closeMenu}><FileTextIcon />Tài liệu</NavLink>
        {user.role === 'admin' && <NavLink to="/admin/users" onClick={closeMenu}><UsersIcon />Quản lý người dùng</NavLink>}
      </nav>
      <section className="sidebar-history" aria-label="Lịch sử trò chuyện">
        <NavLink className="button new-chat" to="/chat" onClick={closeMenu}>
          <PlusIcon width={16} height={16} /> Cuộc trò chuyện mới
        </NavLink>
        <h2>Lịch sử trò chuyện</h2>
        {conversations.isPending && <Loading>Đang tải lịch sử…</Loading>}
        {conversations.isError && <Failure error={conversations.error} retry={() => void conversations.refetch()} />}
        {conversations.isSuccess && (
          <>
            <nav className="conversation-nav" aria-label="Cuộc trò chuyện">
              {conversations.data.pages.flatMap((page) => page.items).map((conversation) => (
                <NavLink key={conversation.id} to={`/chat/${encodeURIComponent(conversation.id)}`} end onClick={closeMenu}>
                  <MessageSquareIcon width={14} height={14} />
                  <span>{conversation.title}</span>
                </NavLink>
              ))}
            </nav>
            {conversations.data.pages[0]?.items.length === 0 && <p className="nav-muted">Chưa có cuộc trò chuyện.</p>}
            {conversations.hasNextPage && (
              <button className="button small nav-more" type="button" disabled={conversations.isFetching} onClick={() => void conversations.fetchNextPage()}>
                Xem thêm cuộc trò chuyện
              </button>
            )}
          </>
        )}
      </section>
      <div className="sidebar-account">
        <div className="account-dock">
          <div className="account-card">
            <span className="avatar-badge" aria-hidden="true">{initialsOf(user.display_name)}</span>
            <div className="account-identity">
              <strong>{user.display_name}</strong>
              <span className="account-role">{roleNames[user.role]}</span>
            </div>
          </div>
          {logoutError != null && <Failure error={logoutError} />}
          <button className="button small nav-logout" type="button" onClick={() => void logout()} disabled={signingOut}>
            <LogOutIcon />
            {signingOut ? 'Đang đăng xuất…' : 'Đăng xuất'}
          </button>
        </div>
      </div>
    </>
  )

  return (
    <div className="workspace">
      <a className="skip-link" href="#main-content">Đến nội dung chính</a>
      <aside className="sidebar">{navigation}</aside>
      <header className="mobile-bar">
        <div className="brand">
          <span className="brand-mark" aria-hidden="true"><BrandLogoIcon width={27} height={27} /></span>
          <span>Trợ lý tri thức</span>
        </div>
        <button type="button" className="button small" onClick={() => setMenuOpen(true)} aria-expanded={menuOpen}>
          Menu
        </button>
      </header>
      {menuOpen && <Dialog title="Điều hướng" drawer onClose={closeMenu}><div className="mobile-nav">{navigation}</div></Dialog>}
      <main id="main-content" tabIndex={-1} className="workspace-main">{children}</main>
    </div>
  )
}
