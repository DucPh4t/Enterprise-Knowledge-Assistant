import { useEffect, useId, useRef, type ReactNode } from 'react'

export function Dialog({
  title, children, onClose, drawer = false, busy = false,
}: {
  title: string
  children: ReactNode
  onClose: () => void
  drawer?: boolean
  busy?: boolean
}) {
  const ref = useRef<HTMLDialogElement>(null)
  const titleId = useId()
  useEffect(() => {
    const dialog = ref.current
    const opener = document.activeElement
    dialog?.showModal()
    return () => {
      dialog?.close()
      if (opener instanceof HTMLElement && opener.isConnected) opener.focus()
    }
  }, [])

  return (
    <dialog
      ref={ref}
      className={drawer ? 'dialog drawer' : 'dialog'}
      aria-labelledby={titleId}
      onCancel={(event) => {
        event.preventDefault()
        if (!busy) onClose()
      }}
    >
      <header className="dialog-header">
        <h2 id={titleId}>{title}</h2>
        <button className="button small" type="button" onClick={onClose} disabled={busy}>Đóng</button>
      </header>
      <div className="dialog-content">{children}</div>
    </dialog>
  )
}
