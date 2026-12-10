import { useState, type FormEvent } from 'react'
import { Navigate } from 'react-router-dom'
import { auth } from '../lib/auth'
import { Failure, Notice } from '../components/Status'
import { useSession } from '../components/requests'
import { restoreRoute } from '../components/workspace'

export function LoginPage() {
  const { user, notice } = useSession()
  const [busy, setBusy] = useState(false)
  const [formNotice, setFormNotice] = useState('')
  const [error, setError] = useState<unknown>(null)

  if (user) return <Navigate to={restoreRoute(user.id)} replace />

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    if (busy) return
    const form = new FormData(event.currentTarget)
    const password = String(form.get('password'))
    const length = Array.from(password).length
    setError(null)
    if (length < 12 || length > 128) {
      setFormNotice('Mật khẩu phải có từ 12 đến 128 ký tự.')
      return
    }
    setFormNotice('')
    setBusy(true)
    try {
      await auth.login(String(form.get('email')).trim(), password)
    } catch (failure) {
      setError(failure)
    } finally {
      setBusy(false)
    }
  }

  return (
    <main className="login">
      <section className="login-panel" aria-labelledby="login-title">
        <div className="brand">
          <span className="brand-mark" aria-hidden="true">EKA</span>
          <span>Trợ lý tri thức</span>
        </div>
        <h1 id="login-title">Đăng nhập</h1>
        {formNotice ? <Notice>{formNotice}</Notice> : error ? <Failure error={error} /> : notice && <Notice tone="warning">{notice}</Notice>}
        <form className="form-stack" onSubmit={submit} aria-busy={busy}>
          <label className="field">Email
            <input name="email" type="email" autoComplete="username" maxLength={254} required disabled={busy} />
          </label>
          <label className="field">Mật khẩu
            <input name="password" type="password" autoComplete="current-password" minLength={12} maxLength={256} required disabled={busy} />
          </label>
          <button type="submit" className="button primary" disabled={busy}>{busy ? 'Đang đăng nhập…' : 'Đăng nhập'}</button>
        </form>
      </section>
    </main>
  )
}
