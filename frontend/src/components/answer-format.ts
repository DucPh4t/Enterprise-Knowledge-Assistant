import type { CitationItem } from '../lib/types'

export type InlineToken =
  | { type: 'text'; value: string }
  | { type: 'bold'; children: InlineToken[] }
  | { type: 'citation'; label: string }

export type AnswerBlock =
  | { type: 'paragraph'; lines: InlineToken[][] }
  | { type: 'ul'; items: InlineToken[][] }
  | { type: 'ol'; items: InlineToken[][] }

const bulletPattern = /^(?:[-*•])\s+(.+)$/
const orderedPattern = /^\d+[.)]\s+(.+)$/
const citePattern = /\[(S\d+)\]/g
const boldPattern = /\*\*([^*\n]+?)\*\*/g

function tokenizeCitations(text: string, validLabels: ReadonlySet<string>): InlineToken[] {
  if (!text) return []
  if (validLabels.size === 0) return [{ type: 'text', value: text }]
  const tokens: InlineToken[] = []
  let lastIndex = 0
  for (const match of text.matchAll(citePattern)) {
    const start = match.index ?? 0
    const label = match[1]
    if (!validLabels.has(label)) continue
    if (start > lastIndex) tokens.push({ type: 'text', value: text.slice(lastIndex, start) })
    tokens.push({ type: 'citation', label })
    lastIndex = start + match[0].length
  }
  if (lastIndex < text.length) tokens.push({ type: 'text', value: text.slice(lastIndex) })
  return tokens.length > 0 ? tokens : [{ type: 'text', value: text }]
}

/** Tokenizes safe inline formatting (**bold**) and verified [S#] citations without HTML parsing. */
export function tokenizeInline(text: string, validLabels: ReadonlySet<string>): InlineToken[] {
  if (!text) return []
  const tokens: InlineToken[] = []
  let lastIndex = 0
  for (const match of text.matchAll(boldPattern)) {
    const start = match.index ?? 0
    const inner = match[1]
    if (!inner.trim()) continue
    if (start > lastIndex) tokens.push(...tokenizeCitations(text.slice(lastIndex, start), validLabels))
    tokens.push({ type: 'bold', children: tokenizeCitations(inner, validLabels) })
    lastIndex = start + match[0].length
  }
  if (lastIndex < text.length) tokens.push(...tokenizeCitations(text.slice(lastIndex), validLabels))
  return tokens.length > 0 ? tokens : [{ type: 'text', value: text }]
}

/** Parses structured blocks (paragraphs, unordered lists, ordered lists) as pure inert text tokens. */
export function parseAnswerBlocks(answer: string, citations: readonly CitationItem[]): AnswerBlock[] {
  const validLabels = new Set(citations.map((item) => item.label))
  const normalized = answer.replace(/\r\n?/g, '\n')
  const rawLines = normalized.split('\n')
  const blocks: AnswerBlock[] = []

  let paragraphLines: InlineToken[][] = []
  let listType: 'ul' | 'ol' | null = null
  let listItems: InlineToken[][] = []

  const flushParagraph = () => {
    if (paragraphLines.length > 0) {
      blocks.push({ type: 'paragraph', lines: paragraphLines })
      paragraphLines = []
    }
  }
  const flushList = () => {
    if (listType && listItems.length > 0) {
      blocks.push({ type: listType, items: listItems })
      listType = null
      listItems = []
    }
  }

  for (const rawLine of rawLines) {
    const trimmed = rawLine.trim()
    if (!trimmed) {
      flushParagraph()
      flushList()
      continue
    }
    const bulletMatch = bulletPattern.exec(trimmed)
    if (bulletMatch) {
      flushParagraph()
      if (listType === 'ol') flushList()
      listType = 'ul'
      listItems.push(tokenizeInline(bulletMatch[1], validLabels))
      continue
    }
    const orderedMatch = orderedPattern.exec(trimmed)
    if (orderedMatch) {
      flushParagraph()
      if (listType === 'ul') flushList()
      listType = 'ol'
      listItems.push(tokenizeInline(orderedMatch[1], validLabels))
      continue
    }
    flushList()
    paragraphLines.push(tokenizeInline(rawLine, validLabels))
  }

  flushParagraph()
  flushList()
  return blocks
}
