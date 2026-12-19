import { describe, expect, it } from 'vitest'
import type { CitationItem } from '../lib/types'
import { parseAnswerBlocks, tokenizeInline } from './answer-format'

const s1: CitationItem = {
  label: 'S1',
  chunk_id: 'c1',
  document_id: 'd1',
  version_id: 'v1',
  version_number: 1,
  effective_from: '2026-01-01',
  title: 'Chính sách nghỉ phép',
  page: 1,
  section: null,
  line_start: 1,
  line_end: 3,
  paragraph_start: null,
  paragraph_end: null,
  locator: { page: 1, section: null, line_start: 1, line_end: 3, paragraph_start: null, paragraph_end: null },
  snippet: 'Nhân viên được nghỉ phép 15 ngày mỗi năm.',
  is_stale: false,
  source_path: '/api/v1/messages/m1/sources/S1',
}

describe('answer-format', () => {
  it('keeps HTML and script markup as literal inert text tokens', () => {
    const markup = '<script type="application/json" data-eka-security-probe>{}</script><img src="probe.png">'
    const blocks = parseAnswerBlocks(markup, [s1])
    expect(blocks).toEqual([
      { type: 'paragraph', lines: [[{ type: 'text', value: markup }]] },
    ])
  })

  it('tokenizes bold spans and only verified citations', () => {
    const tokens = tokenizeInline('Hạn mức là **15 ngày/năm** [S1] và giữ nguyên [S99].', new Set(['S1']))
    expect(tokens).toEqual([
      { type: 'text', value: 'Hạn mức là ' },
      { type: 'bold', children: [{ type: 'text', value: '15 ngày/năm' }] },
      { type: 'text', value: ' ' },
      { type: 'citation', label: 'S1' },
      { type: 'text', value: ' và giữ nguyên [S99].' },
    ])
  })

  it('parses paragraphs alongside unordered and ordered lists', () => {
    const answer = [
      'Quy định nghỉ phép năm hiện hành:',
      '- Số ngày tiêu chuẩn: **15 ngày/năm** [S1].',
      '- Lưu ý: Tài liệu chưa nêu chi tiết điều kiện chuyển phép.',
      '',
      '1. Nộp đơn qua cổng nhân sự.',
      '2. Quản lý trực tiếp phê duyệt [S1].',
    ].join('\n')
    const blocks = parseAnswerBlocks(answer, [s1])
    expect(blocks.map((block) => block.type)).toEqual(['paragraph', 'ul', 'ol'])
    if (blocks[1].type === 'ul') expect(blocks[1].items).toHaveLength(2)
    if (blocks[2].type === 'ol') expect(blocks[2].items).toHaveLength(2)
  })
})
