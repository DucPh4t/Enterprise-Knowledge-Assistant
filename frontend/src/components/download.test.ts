import { describe, expect, it } from 'vitest'
import { downloadFilename } from './download'

describe('document downloads', () => {
  it('prefers the RFC 5987 UTF-8 filename for a Vietnamese document', () => {
    expect(downloadFilename("attachment; filename=\"chinh_sach.pdf\"; filename*=UTF-8''Ch%C3%ADnh%20s%C3%A1ch.pdf"))
      .toBe('Chính sách.pdf')
  })

  it('uses a safe ASCII fallback for malformed extended names', () => {
    expect(downloadFilename("attachment; filename=\"../report.pdf\"; filename*=UTF-8''%Q"))
      .toBe('report.pdf')
    expect(downloadFilename(null)).toBe('tai-lieu')
  })
})
