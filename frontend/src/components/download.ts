import { auth } from '../lib/auth'

export function downloadFilename(disposition: string | null) {
  const extended = disposition?.match(/(?:^|;)\s*filename\*=UTF-8'[^']*'([^;]+)/i)?.[1]
  const regular = disposition?.match(/(?:^|;)\s*filename="([^"]+)"/i)?.[1]
  let name = regular
  if (extended) {
    try {
      name = decodeURIComponent(extended.trim())
    } catch {
      // Use the legacy filename when the extended value is malformed.
    }
  }
  return name?.split(/[\\/]/).at(-1)?.replace(/[\u0000-\u001f\u007f]/g, '').trim() || 'tai-lieu'
}

export async function downloadDocument(documentId: string, versionId: string, signal: AbortSignal) {
  const epoch = auth.getSnapshot().epoch
  const response = await auth.fetch(
    `/api/v1/documents/${encodeURIComponent(documentId)}/download?version_id=${encodeURIComponent(versionId)}`,
    { signal },
  )
  const blob = await response.blob()
  signal.throwIfAborted()
  if (auth.getSnapshot().epoch !== epoch) return
  const url = URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = downloadFilename(response.headers.get('Content-Disposition'))
  document.body.append(link)
  link.click()
  link.remove()
  window.setTimeout(() => URL.revokeObjectURL(url), 10_000)
}
