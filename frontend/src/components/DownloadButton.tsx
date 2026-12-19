import { useEffect, useRef, useState } from 'react'
import { ApiError } from '../lib/types'
import { auth } from '../lib/auth'
import { downloadDocument } from './download'
import { DownloadIcon } from './Icons'
import { Failure } from './Status'

export function DownloadButton({
  documentId, versionId, onUnavailable,
}: {
  documentId: string
  versionId: string
  onUnavailable?: (failure: ApiError) => void
}) {
  const controller = useRef<AbortController | null>(null)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<unknown>(null)
  useEffect(() => {
    const abort = () => controller.current?.abort()
    const unsubscribe = auth.onClear(abort)
    return () => {
      abort()
      unsubscribe()
    }
  }, [])

  async function download() {
    if (controller.current) return
    const request = new AbortController()
    controller.current = request
    setBusy(true)
    setError(null)
    try {
      await downloadDocument(documentId, versionId, request.signal)
    } catch (failure) {
      if (!request.signal.aborted) {
        setError(failure)
        if (failure instanceof ApiError && ([403, 404].includes(failure.status)
          || failure.code === 'ACCESS_REVOKED' || (failure.status === 409 && failure.code === 'SOURCE_VERSION_CHANGED'))) {
          onUnavailable?.(failure)
        }
      }
    } finally {
      controller.current = null
      if (!request.signal.aborted) setBusy(false)
    }
  }

  return (
    <div>
      <button className="button small" type="button" onClick={() => void download()} disabled={busy}>
        <DownloadIcon width={14} height={14} />
        {busy ? 'Đang tải xuống…' : 'Tải xuống'}
      </button>
      {error != null && <Failure error={error} />}
    </div>
  )
}
