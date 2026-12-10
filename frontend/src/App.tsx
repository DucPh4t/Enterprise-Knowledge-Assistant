import { Navigate, Route, Routes } from 'react-router-dom'
import { WorkspaceShell } from './components/WorkspaceShell'
import { Loading, Notice } from './components/Status'
import { useSession } from './components/requests'
import { ChatPage } from './pages/ChatPage'
import { DocumentsPage } from './pages/DocumentsPage'
import { LoginPage } from './pages/LoginPage'
import { UsersPage } from './pages/UsersPage'

export function App() {
  const { user, ready, epoch } = useSession()
  if (!ready) return <main className="session-loading"><Loading>Đang xác thực phiên đăng nhập…</Loading></main>

  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route path="*" element={
        user ? (
          <WorkspaceShell key={epoch} user={user}>
            <Routes>
              <Route path="/chat/:conversationId?" element={<ChatPage user={user} />} />
              <Route path="/documents" element={<DocumentsPage user={user} />} />
              <Route path="/admin/users" element={user.role === 'admin' ? <UsersPage /> : (
                <section className="management">
                  <h1>Quản lý người dùng</h1>
                  <Notice>Bạn không có quyền truy cập trang này.</Notice>
                </section>
              )} />
              <Route path="*" element={<Navigate to="/chat" replace />} />
            </Routes>
          </WorkspaceShell>
        ) : <Navigate to="/login" replace />
      } />
    </Routes>
  )
}
