import { useState, type FormEvent } from 'react'
import { Navigate } from 'react-router-dom'
import { BookOpenIcon, BrandLogoIcon, ChibiMascotIllustration, LockIcon, MailIcon, ShieldCheckIcon, SparklesIcon } from '../components/Icons'
import { Failure, Notice } from '../components/Status'
import { useSession } from '../components/requests'
import { restoreRoute } from '../components/workspace'
import { auth } from '../lib/auth'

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
    <main className="login-split">
      <aside className="login-showcase" aria-label="Giới thiệu nền tảng">
        <div className="showcase-grid-bg" aria-hidden="true" />
        <div className="showcase-inner">
          <div className="showcase-badge">
            <SparklesIcon width={14} height={14} />
            <span>Enterprise Knowledge OS · v1.0</span>
          </div>
          <h2 className="showcase-title">
            Trí tuệ doanh nghiệp chuẩn kiểm toán &amp; phân quyền tức thời.
          </h2>
          <p className="showcase-lead">
            Truy xuất chính xác kho tài liệu nội bộ bằng Hybrid RAG, bảo đảm mọi câu trả lời đều có nguồn đối chiếu nguyên văn và tuân thủ chặt chẽ ranh giới quyền hạn.
          </p>

          <div className="showcase-preview" aria-hidden="true">
            <div className="preview-window-bar">
              <div className="preview-dots">
                <span /><span /><span />
              </div>
              <span className="preview-window-tag">HYBRID RAG · VERIFIED CITATION</span>
            </div>
            <div className="preview-query">
              Định mức phê duyệt chi phí công tác quốc tế cấp quản lý?
            </div>
            <div className="preview-answer">
              <div className="preview-assistant-head">
                <span className="preview-chibi-badge"><BrandLogoIcon width={20} height={20} /></span>
                <span>Trợ lý tri thức</span>
              </div>
              <p>
                Phụ cấp công tác Bắc Mỹ áp dụng mức <strong>130 USD/ngày</strong> và yêu cầu đặt vé trước tối thiểu <strong>14 ngày làm việc</strong> <span className="preview-cite">S1</span>.
              </p>
              <div className="preview-source-chip">
                <ShieldCheckIcon width={13} height={13} />
                <span>Quy chế Công tác v2.1 · Trang 4 · Đã xác thực ACL</span>
              </div>
            </div>
          </div>

          <div className="showcase-pillars">
            <div className="pillar-card">
              <span className="pillar-icon"><ShieldCheckIcon width={16} height={16} /></span>
              <div>
                <strong>Zero-Trust RBAC &amp; ACL</strong>
                <p>Thu hồi quyền đọc và ẩn trích dẫn lịch sử ngay khi thay đổi nhóm.</p>
              </div>
            </div>
            <div className="pillar-card">
              <span className="pillar-icon"><BookOpenIcon width={16} height={16} /></span>
              <div>
                <strong>Đối chiếu tới từng đoạn</strong>
                <p>Kiểm chứng nguyên văn đoạn trích, số trang và phiên bản hiệu lực.</p>
              </div>
            </div>
          </div>
        </div>
      </aside>

      <div className="login-form-area">
        <section className="login-panel" aria-labelledby="login-title">
          <div className="brand">
            <ChibiMascotIllustration width={50} height={50} className="login-chibi-figure" />
            <div className="brand-copy">
              <span>Trợ lý tri thức</span>
              <small>Enterprise Workspace</small>
            </div>
          </div>
          <div className="login-heading">
            <h1 id="login-title">Đăng nhập</h1>
            <p className="muted login-subtitle">Sử dụng tài khoản nội bộ để truy cập không gian tri thức được phân quyền của bạn.</p>
          </div>
          {formNotice ? <Notice>{formNotice}</Notice> : error ? <Failure error={error} /> : notice && <Notice tone="warning">{notice}</Notice>}
          <form className="form-stack" onSubmit={submit} aria-busy={busy}>
            <label className="field">Email
              <span className="input-icon-wrap">
                <MailIcon className="input-icon" />
                <input name="email" type="email" placeholder="ten.ban@congty.vn" autoComplete="username" maxLength={254} required disabled={busy} />
              </span>
            </label>
            <label className="field">Mật khẩu
              <span className="input-icon-wrap">
                <LockIcon className="input-icon" />
                <input name="password" type="password" placeholder="Nhập mật khẩu (tối thiểu 12 ký tự)" autoComplete="current-password" minLength={12} maxLength={256} required disabled={busy} />
              </span>
            </label>
            <button type="submit" className="button primary login-submit" disabled={busy}>{busy ? 'Đang đăng nhập…' : 'Đăng nhập'}</button>
          </form>
          <p className="login-security-note">
            <ShieldCheckIcon width={14} height={14} />
            <span>Bảo mật phiên Argon2id · JWT · Kiểm soát quyền truy cập theo từng đoạn tài liệu</span>
          </p>
        </section>
      </div>
    </main>
  )
}
