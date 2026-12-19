import { useQuery } from '@tanstack/react-query'
import { Fragment, useEffect, useRef, useState } from 'react'
import { auth } from '../lib/auth'
import { ApiError, type CitationItem, type MessageItem } from '../lib/types'
import { parseAnswerBlocks, type InlineToken } from './answer-format'
import { Dialog } from './Dialog'
import { DownloadButton } from './DownloadButton'
import {
  ArrowUpRightIcon,
  BookOpenIcon,
  BrandLogoIcon,
  CheckIcon,
  CopyIcon,
  FileTextIcon,
  ShieldCheckIcon,
  ThumbsDownIcon,
  ThumbsUpIcon,
} from './Icons'
import { json, useSession } from './requests'
import { Failure, Loading, Notice } from './Status'

type Source = { citation: CitationItem; snippet: string; can_download: boolean }

function sourceLocation(citation: CitationItem) {
  const location = citation.locator
  const page = citation.page ?? location?.page
  const section = citation.section ?? location?.section
  const line = citation.line_start ?? location?.line_start
  const lineEnd = citation.line_end ?? location?.line_end
  const paragraph = citation.paragraph_start ?? location?.paragraph_start
  const paragraphEnd = citation.paragraph_end ?? location?.paragraph_end
  return [
    page != null ? `Trang ${page}` : '',
    section,
    line != null ? `Dòng ${line}${lineEnd != null && lineEnd !== line ? `–${lineEnd}` : ''}` : '',
    paragraph != null ? `Đoạn ${paragraph}${paragraphEnd != null && paragraphEnd !== paragraph ? `–${paragraphEnd}` : ''}` : '',
  ].filter(Boolean).join(' · ')
}

function renderTokens(
  tokens: readonly InlineToken[],
  citationMap: ReadonlyMap<string, CitationItem>,
  onOpenCitation: (citation: CitationItem) => void,
  keyPrefix: string,
) {
  return tokens.map((token, index) => {
    const key = `${keyPrefix}-${index}`
    if (token.type === 'text') return <Fragment key={key}>{token.value}</Fragment>
    if (token.type === 'bold') {
      return <strong key={key}>{renderTokens(token.children, citationMap, onOpenCitation, key)}</strong>
    }
    const citation = citationMap.get(token.label)
    if (!citation) return <Fragment key={key}>[{token.label}]</Fragment>
    return (
      <button
        key={key}
        type="button"
        className="inline-cite"
        aria-label={`Xem trích dẫn ${citation.label}: ${citation.title}`}
        title={`${citation.label} · ${citation.title}`}
        onClick={() => onOpenCitation(citation)}
      >
        {citation.label}
      </button>
    )
  })
}

function AnswerContent({
  answer,
  citations,
  onOpenCitation,
}: {
  answer: string
  citations: readonly CitationItem[]
  onOpenCitation: (citation: CitationItem) => void
}) {
  const citationMap = new Map(citations.map((item) => [item.label, item]))
  const blocks = parseAnswerBlocks(answer, citations)
  if (blocks.length === 0) return null
  return (
    <div className="answer-content assistant-body">
      {blocks.map((block, blockIndex) => {
        if (block.type === 'paragraph') {
          return (
            <p key={`p-${blockIndex}`} className="answer-paragraph">
              {block.lines.map((lineTokens, lineIndex) => (
                <Fragment key={`l-${blockIndex}-${lineIndex}`}>
                  {lineIndex > 0 && <br />}
                  {renderTokens(lineTokens, citationMap, onOpenCitation, `p-${blockIndex}-${lineIndex}`)}
                </Fragment>
              ))}
            </p>
          )
        }
        const ListTag = block.type === 'ul' ? 'ul' : 'ol'
        return (
          <ListTag key={`${block.type}-${blockIndex}`} className="answer-list">
            {block.items.map((itemTokens, itemIndex) => (
              <li key={`li-${blockIndex}-${itemIndex}`}>
                {renderTokens(itemTokens, citationMap, onOpenCitation, `li-${blockIndex}-${itemIndex}`)}
              </li>
            ))}
          </ListTag>
        )
      })}
    </div>
  )
}

function SourceDrawer({
  path, onClose, onUnavailable,
}: {
  path: string
  onClose: () => void
  onUnavailable: () => void
}) {
  const { epoch } = useSession()
  const query = useQuery({
    queryKey: ['source', path, epoch],
    queryFn: ({ signal }) => auth.request<Source>(path, { signal }),
    refetchOnMount: 'always',
    gcTime: 0,
  })
  const [downloadError, setDownloadError] = useState<ApiError | null>(null)
  useEffect(() => {
    if (query.error instanceof ApiError && [403, 404].includes(query.error.status)) onUnavailable()
  }, [query.error, onUnavailable])

  const locationText = query.isSuccess ? sourceLocation(query.data.citation) : ''

  return (
    <Dialog title="Nguồn trích dẫn" drawer onClose={onClose}>
      {query.isFetching && <Loading>Đang kiểm tra quyền truy cập nguồn…</Loading>}
      {query.isError && <Failure error={query.error} retry={() => void query.refetch()} />}
      {downloadError != null && <Failure error={downloadError} />}
      {query.isSuccess && !query.isFetching && (
        <div className="source-details">
          <div className="source-meta-card">
            <div className="source-meta-top">
              <span className="source-label">{query.data.citation.label}</span>
              <span className="verified-pill"><ShieldCheckIcon width={13} height={13} />Đã xác thực ACL</span>
            </div>
            <div className="source-doc-heading">
              <span className="entity-icon" aria-hidden="true"><FileTextIcon width={17} height={17} /></span>
              <div>
                <h3>{query.data.citation.title}</h3>
                <p className="muted source-submeta">
                  Phiên bản {query.data.citation.version_number}
                  {locationText && ` · ${locationText}`}
                </p>
              </div>
            </div>
          </div>

          {query.data.citation.is_stale && <Notice tone="warning">Nguồn sử dụng phiên bản tài liệu cũ.</Notice>}

          <div className="source-excerpt-card">
            <span className="source-section-label"><BookOpenIcon width={13} height={13} />Đoạn trích nguyên văn</span>
            <blockquote className="plain-text">{query.data.snippet}</blockquote>
          </div>

          {query.data.can_download && !downloadError && (
            <div className="source-download-bar">
              <div className="source-download-copy">
                <strong>Tệp tài liệu gốc</strong>
                <small className="muted">Tải bản phát hành đúng phiên bản đã trích dẫn.</small>
              </div>
              <DownloadButton
                documentId={query.data.citation.document_id}
                versionId={query.data.citation.version_id}
                onUnavailable={(failure) => {
                  setDownloadError(failure)
                  onUnavailable()
                  void query.refetch()
                }}
              />
            </div>
          )}
        </div>
      )}
    </Dialog>
  )
}

function MessageFooter({
  messageId, answer, onUnavailable,
}: {
  messageId: string
  answer: string
  onUnavailable: () => void
}) {
  const [rating, setRating] = useState<1 | -1 | null>(null)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<unknown>(null)
  const [copied, setCopied] = useState(false)
  const timerRef = useRef<number | null>(null)

  useEffect(() => () => {
    if (timerRef.current != null) window.clearTimeout(timerRef.current)
  }, [])

  async function copyAnswer() {
    if (!answer) return
    try {
      await navigator.clipboard.writeText(answer)
      setCopied(true)
      if (timerRef.current != null) window.clearTimeout(timerRef.current)
      timerRef.current = window.setTimeout(() => setCopied(false), 1800)
    } catch {
      setCopied(false)
    }
  }

  async function submit(value: 1 | -1) {
    setBusy(true)
    setError(null)
    try {
      await auth.request(`/api/v1/messages/${encodeURIComponent(messageId)}/feedback`, json('POST', { rating: value }))
      setRating(value)
    } catch (failure) {
      setError(failure)
      if (failure instanceof ApiError && [403, 404].includes(failure.status)) onUnavailable()
    } finally {
      setBusy(false)
    }
  }
  return (
    <div className="message-footer">
      <div className="footer-controls">
        <button type="button" className="ghost-action" onClick={() => void copyAnswer()}>
          {copied ? <CheckIcon /> : <CopyIcon />}
          {copied ? 'Đã sao chép' : 'Sao chép'}
        </button>
        <span className="footer-divider" aria-hidden="true" />
        <div className="button-row" aria-label="Phản hồi về câu trả lời" role="group">
          <button type="button" className="ghost-action" aria-pressed={rating === 1} disabled={busy} onClick={() => void submit(1)}>
            <ThumbsUpIcon />Hữu ích
          </button>
          <button type="button" className="ghost-action" aria-pressed={rating === -1} disabled={busy} onClick={() => void submit(-1)}>
            <ThumbsDownIcon />Chưa hữu ích
          </button>
        </div>
        {rating != null && <small className="muted" role="status">Đã gửi phản hồi.</small>}
      </div>
      {error != null && <Failure error={error} />}
    </div>
  )
}

export function ChatMessage({
  message, onUnavailable, retry, checkStatus,
}: {
  message: MessageItem
  onUnavailable: () => void
  retry?: () => void
  checkStatus?: () => void
}) {
  const [sourcePath, setSourcePath] = useState<string | null>(null)
  if (message.role === 'user') {
    return <article className="chat-message user-message"><p className="plain-text">{message.content}</p></article>
  }
  const redacted = message.visibility_status === 'redacted'
  const complete = message.storage_status === 'completed'
  const failed = message.storage_status === 'failed'
  const openCitation = (citation: CitationItem) => {
    setSourcePath(`/api/v1/messages/${encodeURIComponent(message.message_id)}/sources/${encodeURIComponent(citation.label)}`)
  }
  return (
    <article className="chat-message assistant-message">
      <div className="assistant-header">
        <div className="assistant-author">
          <span className="message-mark" aria-hidden="true"><BrandLogoIcon width={24} height={24} /></span>
          <span>Trợ lý tri thức</span>
        </div>
        {complete && !redacted && message.citations.length > 0 && (
          <span className="verified-pill"><ShieldCheckIcon width={13} height={13} />Đã đối chiếu nguồn</span>
        )}
      </div>
      {redacted ? <Notice tone="warning">Nội dung không còn khả dụng.</Notice> :
        complete ? (
          <>
            {message.visibility_status === 'stale' && <Notice tone="warning">Câu trả lời sử dụng phiên bản tài liệu cũ</Notice>}
            <AnswerContent answer={message.answer ?? ''} citations={message.citations} onOpenCitation={openCitation} />
            {message.citations.length > 0 && (
              <div className="citation-block">
                <span className="citation-heading" aria-hidden="true">
                  <BookOpenIcon width={13} height={13} />
                  Nguồn tham chiếu ({message.citations.length})
                </span>
                <ul className="citation-list" aria-label="Nguồn trích dẫn">
                  {message.citations.map((citation) => (
                    <li key={citation.label}>
                      <button className="citation-button" type="button" aria-label={`Mở nguồn ${citation.label} ${citation.title}`}
                        onClick={() => openCitation(citation)}>
                        <strong>{citation.label}</strong>
                        <span>{citation.title}{citation.is_stale && <small> Phiên bản cũ</small>}</span>
                        <ArrowUpRightIcon width={13} height={13} className="citation-arrow" />
                      </button>
                    </li>
                  ))}
                </ul>
              </div>
            )}
            <MessageFooter messageId={message.message_id} answer={message.answer ?? ''} onUnavailable={onUnavailable} />
            {sourcePath && <SourceDrawer path={sourcePath} onClose={() => setSourcePath(null)} onUnavailable={onUnavailable} />}
          </>
        ) : failed ? (
          <>
            <Notice tone="warning">{message.error_code === 'INTERRUPTED' ? 'Yêu cầu đã bị gián đoạn.' : 'Yêu cầu này chưa tạo được câu trả lời.'}</Notice>
            {retry && <button className="button small" type="button" onClick={retry}>Thử lại câu hỏi</button>}
          </>
        ) : (
          <>
            <Loading>Đang chờ phản hồi…</Loading>
            {checkStatus && <button className="button small" type="button" onClick={checkStatus}>Kiểm tra trạng thái</button>}
          </>
        )}
    </article>
  )
}
