import { useInfiniteQuery, useQuery, useQueryClient } from '@tanstack/react-query'
import { useCallback, useEffect, useLayoutEffect, useRef, useState, type FormEvent } from 'react'
import { useNavigate, useParams } from 'react-router-dom'
import { ChatMessage } from '../components/ChatMessage'
import {
  ActivityIcon,
  ArrowUpRightIcon,
  BrandLogoIcon,
  BriefcaseIcon,
  ChibiMascotIllustration,
  SendIcon,
  ShieldCheckIcon,
  UsersIcon,
} from '../components/Icons'
import { Failure, Loading, Notice } from '../components/Status'
import { json, pagedResource, useSession } from '../components/requests'
import { pendingTurn, readDraft, rememberTurn, saveDraft, settleTurn } from '../components/workspace'
import { auth } from '../lib/auth'
import { readValidatedStream } from '../lib/sse'
import { ApiError, type Conversation, type MessageItem, type User } from '../lib/types'
import { recoveryAction } from './chat-delivery'

type TurnRequest = {
  conversationId: string
  question: string
  requestId: string
  messageId?: string
}

type Delivery = {
  turn: TurnRequest
  controller: AbortController
}

type Recovery = {
  turn: TurnRequest
  error: unknown
  action: ReturnType<typeof recoveryAction>
}

function conversationUrl(id: string) {
  return `/api/v1/conversations/${encodeURIComponent(id)}`
}

function chatPath(id: string) {
  return id ? `/chat/${encodeURIComponent(id)}` : '/chat'
}

function messageQuery(epoch: number, id: string) {
  return pagedResource<MessageItem>(epoch, ['messages', id], `${conversationUrl(id)}/messages`, { limit: '20' }, Boolean(id))
}

export function ChatPage({ user }: { user: User }) {
  const { conversationId = '' } = useParams()
  const { epoch } = useSession()
  const path = chatPath(conversationId)
  const queryClient = useQueryClient()
  const navigate = useNavigate()
  const conversation = useQuery({
    queryKey: ['conversation', conversationId, epoch],
    queryFn: ({ signal }) => auth.request<Conversation>(conversationUrl(conversationId), { signal }),
    enabled: Boolean(conversationId),
  })
  const history = useInfiniteQuery(messageQuery(epoch, conversationId))
  const [draft, setDraft] = useState(() => ({ path, question: readDraft(user.id, path) }))
  const question = draft.path === path ? draft.question : readDraft(user.id, path)
  const [live, setLive] = useState({ question: '', text: '', stage: '', requestId: '' })
  const [recovery, setRecovery] = useState<Recovery | null>(null)
  const [checking, setChecking] = useState(false)
  const active = useRef<Delivery | null>(null)
  const transcript = useRef<HTMLDivElement>(null)
  const composerInput = useRef<HTMLTextAreaElement>(null)
  const lastConversation = useRef<string | null>(null)
  const stayAtBottom = useRef(true)
  const olderHeight = useRef<number | null>(null)

  useEffect(() => {
    const stop = () => {
      active.current?.controller.abort()
      active.current = null
    }
    const unsubscribe = auth.onClear(stop)
    return () => {
      stop()
      unsubscribe()
    }
  }, [])

  useLayoutEffect(() => {
    if (active.current && active.current.turn.conversationId !== conversationId) {
      active.current.controller.abort()
      active.current = null
      setLive({ question: '', text: '', stage: '', requestId: '' })
      setChecking(false)
    }
  }, [conversationId])

  const refreshHistory = useCallback(async () => {
    if (!conversationId || active.current) return
    await queryClient.invalidateQueries({ queryKey: ['messages', conversationId] })
  }, [conversationId, queryClient])

  useLayoutEffect(() => {
    const panel = transcript.current
    if (!panel) return
    if (lastConversation.current !== conversationId) {
      lastConversation.current = conversationId
      olderHeight.current = null
      stayAtBottom.current = true
    }
    if (olderHeight.current != null && !history.isFetchingNextPage) {
      panel.scrollTop += panel.scrollHeight - olderHeight.current
      olderHeight.current = null
    } else if (stayAtBottom.current) {
      const hasMessages = (history.data?.pages[0]?.items.length ?? 0) > 0 || Boolean(live.question)
      panel.scrollTop = hasMessages ? panel.scrollHeight : 0
    }
  }, [conversationId, history.data, history.isFetchingNextPage, live])

  function changeDraft(value: string) {
    setDraft({ path, question: value })
    saveDraft(user.id, path, value)
  }

  async function fetchPersisted(turn: TurnRequest) {
    if (!turn.conversationId || auth.getSnapshot().epoch !== epoch) return
    const options = messageQuery(epoch, turn.conversationId)
    await queryClient.invalidateQueries({ queryKey: options.queryKey, refetchType: 'none' })
    const data = await queryClient.fetchInfiniteQuery(options)
    return data.pages.flatMap((page) => page.items).find((message) =>
      message.role === 'assistant'
      && (message.message_id === turn.messageId || message.client_request_id === turn.requestId))
  }

  async function send(value: string) {
    const trimmed = value.trim()
    if (!trimmed || Array.from(trimmed).length > 2000 || active.current) return
    const previous = pendingTurn(user.id, path)
    const turn: TurnRequest = {
      conversationId, question: trimmed,
      requestId: previous?.question === trimmed ? previous.requestId : crypto.randomUUID(),
    }
    const controller = new AbortController()
    const delivery = { turn, controller }
    active.current = delivery
    stayAtBottom.current = true
    setRecovery(null)
    setLive({ question: trimmed, text: '', stage: 'Đang gửi câu hỏi…', requestId: turn.requestId })
    const current = () => active.current === delivery && auth.getSnapshot().epoch === epoch
    const signal = controller.signal
    let streamCompleted = false
    let failure: unknown = null

    try {
      if (!turn.conversationId) {
        const created = await auth.request<Conversation>(
          '/api/v1/conversations', { ...json('POST', { title: Array.from(trimmed).slice(0, 90).join('') }), signal },
        )
        if (!current()) return
        turn.conversationId = created.id
        const nextPath = chatPath(created.id)
        saveDraft(user.id, '/chat', '')
        setDraft({ path: nextPath, question: trimmed })
        void queryClient.invalidateQueries({ queryKey: ['conversations'] })
        navigate(nextPath, { replace: true })
      }
      rememberTurn(user.id, chatPath(turn.conversationId), { question: trimmed, requestId: turn.requestId })
      const response = await auth.fetch(`${conversationUrl(turn.conversationId)}/messages/stream`, {
        ...json('POST', { question: trimmed, client_request_id: turn.requestId }),
        signal,
      })
      await readValidatedStream(response, (event) => {
        if (!current() || signal.aborted) return
        switch (event.event) {
          case 'meta':
            turn.messageId = event.data.message_id
            break
          case 'progress':
            setLive((view) => ({
              ...view,
              stage: event.data.stage === 'retrieving' ? 'Đang tìm tài liệu…' : 'Đang chuẩn bị câu trả lời…',
            }))
            break
          case 'delta':
            setLive((view) => ({ ...view, text: view.text + event.data.text, stage: 'Đang nhận câu trả lời…' }))
            break
        }
      }, signal)
      streamCompleted = true
    } catch (error) {
      if (!current()) return
      failure = signal.aborted
        ? new ApiError(0, 'STREAM_INCOMPLETE', 'Đã dừng nhận phản hồi.')
        : error
      if (failure instanceof ApiError && failure.code === 'AUTH_REQUIRED') {
        void auth.request('/api/v1/auth/me').catch(() => undefined)
      }
    }

    if (!current()) return
    if (failure) setLive({ question: '', text: '', stage: '', requestId: '' })
    setChecking(Boolean(turn.conversationId))
    let persisted: MessageItem | undefined
    try {
      persisted = await fetchPersisted(turn)
    } catch (error) {
      failure ??= error
    }
    if (!current()) return

    const code = failure instanceof ApiError ? failure.code : ''
    const action = streamCompleted ? 'history' : recoveryAction(code, persisted)
    const recoveryPath = chatPath(turn.conversationId)
    if (action !== 'same-id') settleTurn(user.id, recoveryPath, turn.requestId)
    if (action === 'new-id' || !turn.conversationId) saveDraft(user.id, recoveryPath, trimmed)
    setDraft({ path: recoveryPath, question: readDraft(user.id, recoveryPath) })
    if (failure) setRecovery({ turn, error: failure, action })
    active.current = null
    setChecking(false)
    setLive({ question: '', text: '', stage: '', requestId: '' })
  }

  function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    void send(question)
  }

  const busy = Boolean(live.requestId) || checking
  const problem = conversation.error ?? history.error
  const items = history.data?.pages.slice().reverse().flatMap((page) => page.items) ?? []
  const userQuestions = new Map(items.filter((message) => message.role === 'user')
    .map((message) => [message.client_request_id, message.content]))
  const visibleMessages = items.filter((message) => !live.requestId || message.client_request_id !== live.requestId)
  const loaded = !conversationId || (conversation.isSuccess && history.isSuccess && !(
    (conversation.isFetching && !conversation.isFetchedAfterMount) || (history.isFetching && !history.isFetchedAfterMount)
  ))
  const currentRecovery = recovery?.turn.conversationId === conversationId ? recovery : null

  useLayoutEffect(() => {
    if (active.current || !loaded || problem) return
    const pending = pendingTurn(user.id, path)
    if (!pending) return
    const persisted = history.data?.pages.flatMap((page) => page.items).find((message) =>
      message.role === 'assistant' && message.client_request_id === pending.requestId)
    const action = recoveryAction('', persisted)
    if (action === 'same-id') return
    const unsentQuestion = readDraft(user.id, path)
    settleTurn(user.id, path, pending.requestId)
    if (action === 'new-id') saveDraft(user.id, path, unsentQuestion)
    setDraft({ path, question: readDraft(user.id, path) })
    setRecovery(null)
  }, [history.data, loaded, path, problem, user.id])

  const starterPrompts = [
    {
      tag: 'Nhân sự & Phúc lợi',
      tone: 'tone-terracotta',
      icon: <UsersIcon width={13} height={13} />,
      prompt: 'Chính sách nghỉ phép năm và làm việc từ xa (WFH) hiện hành quy định thế nào?',
    },
    {
      tag: 'Kỹ thuật & Vận hành',
      tone: 'tone-indigo',
      icon: <ActivityIcon width={13} height={13} />,
      prompt: 'Quy trình phản ứng sự cố SEV-1 và thời hạn gửi báo cáo postmortem là bao lâu?',
    },
    {
      tag: 'Tài chính & Công tác',
      tone: 'tone-amber',
      icon: <BriefcaseIcon width={13} height={13} />,
      prompt: 'Định mức phụ cấp công tác phí và quy định đặt vé máy bay quốc tế ra sao?',
    },
    {
      tag: 'Bảo mật & Tuân thủ AI',
      tone: 'tone-plum',
      icon: <ShieldCheckIcon width={13} height={13} />,
      prompt: 'Quy định bảo vệ dữ liệu nội bộ khi sử dụng mô hình AI trong phát triển phần mềm?',
    },
  ]

  const headerTitle = loaded && !problem ? conversation.data?.title ?? 'Cuộc trò chuyện mới' : 'Cuộc trò chuyện'
  const isEmptyHero = !problem && loaded && !busy && items.length === 0

  return (
    <section className="chat-page" aria-labelledby="chat-title">
      <header className="chat-header">
        <div className="chat-column chat-header-row">
          <div className="chat-title-wrap">
            <span className="header-eyebrow">{conversationId ? 'Phiên truy vấn tri thức' : 'Không gian trợ lý AI'}</span>
            <h1 id="chat-title" title={headerTitle}>{headerTitle}</h1>
          </div>
          <span className="clearance-pill"><ShieldCheckIcon width={14} height={14} />Phân quyền RBAC · Nguồn xác thực</span>
        </div>
      </header>
      <div className="chat-scroll" ref={transcript} onScroll={(event) => {
        const panel = event.currentTarget
        stayAtBottom.current = panel.scrollHeight - panel.clientHeight - panel.scrollTop < 48
      }}>
        <div className={`chat-column transcript${isEmptyHero ? ' transcript-empty' : ''}`}>
          {problem && <Failure error={problem} retry={() => { void conversation.refetch(); void history.refetch() }} />}
          {!problem && !loaded && !busy && <Loading>Đang tải cuộc trò chuyện…</Loading>}
          {!problem && loaded && !busy && items.length === 0 && (
            <div className="chat-hero">
              <div className="hero-mascot" aria-hidden="true">
                <ChibiMascotIllustration width={88} height={88} />
              </div>
              <div className="hero-copy">
                <strong>Bạn muốn tìm thông tin gì?</strong>
                <p>Đặt câu hỏi về các tài liệu nội bộ bạn có quyền truy cập. Hệ thống tự động đối chiếu phiên bản hiệu lực và đính kèm trích dẫn gốc.</p>
              </div>
              <div className="prompt-grid" role="group" aria-label="Gợi ý câu hỏi nhanh">
                {starterPrompts.map((item) => (
                  <button
                    key={item.tag}
                    type="button"
                    className="prompt-card"
                    onClick={() => {
                      changeDraft(item.prompt)
                      composerInput.current?.focus()
                    }}
                  >
                    <span className="prompt-card-top">
                      <span className={`prompt-tag ${item.tone}`}>{item.icon}{item.tag}</span>
                      <span className="prompt-arrow" aria-hidden="true"><ArrowUpRightIcon width={14} height={14} /></span>
                    </span>
                    <span className="prompt-text">{item.prompt}</span>
                  </button>
                ))}
              </div>
            </div>
          )}
          {!problem && loaded && !checking && history.hasNextPage && (
            <button className="button small load-history" type="button" disabled={history.isFetching} onClick={() => {
              olderHeight.current = transcript.current?.scrollHeight ?? null
              void history.fetchNextPage()
            }}>{history.isFetchingNextPage ? 'Đang tải…' : 'Xem tin nhắn cũ hơn'}</button>
          )}
          {!problem && loaded && !checking && visibleMessages.map((message) => {
            const original = userQuestions.get(message.client_request_id)
            return <ChatMessage key={message.message_id} message={message} onUnavailable={refreshHistory}
              retry={!busy && original ? () => void send(original) : undefined}
              checkStatus={!busy ? () => void refreshHistory() : undefined} />
          })}
          {!problem && live.question && (
            <>
              <article className="chat-message user-message"><p className="plain-text">{live.question}</p></article>
              <article className="chat-message assistant-message">
                <div className="assistant-header">
                  <div className="assistant-author">
                    <span className="message-mark" aria-hidden="true"><BrandLogoIcon width={24} height={24} /></span>
                    <span>Trợ lý tri thức</span>
                  </div>
                </div>
                {live.text && <p className="plain-text assistant-body" data-streaming="true">{live.text}</p>}
                {live.stage && <Loading>{live.stage}</Loading>}
              </article>
            </>
          )}
          {checking && <Loading>Đang kiểm tra lịch sử đã lưu…</Loading>}
        </div>
      </div>
      {!problem && (loaded || busy) && (
        <footer className="composer-area">
          <div className="chat-column">
            {currentRecovery && <Failure error={currentRecovery.error} />}
            {currentRecovery?.action === 'same-id' && currentRecovery.turn.question === question.trim() && (
              <Notice tone="info">Bạn có thể gửi lại câu hỏi để kiểm tra yêu cầu trước đó.</Notice>
            )}
            <form className="composer" onSubmit={submit} aria-busy={busy}>
              <label htmlFor="question" className="sr-only">Câu hỏi</label>
              <textarea
                ref={composerInput}
                id="question"
                placeholder="Nhập câu hỏi về quy trình, chính sách hoặc tài liệu nội bộ…"
                maxLength={4000}
                rows={2}
                value={question}
                onChange={(event) => changeDraft(event.target.value)}
                disabled={busy}
                onKeyDown={(event) => {
                  if (event.key === 'Enter' && (event.ctrlKey || event.metaKey) && !event.nativeEvent.isComposing) {
                    event.preventDefault()
                    event.currentTarget.form?.requestSubmit()
                  }
                }}
              />
              <div className="composer-actions">
                <div className="composer-meta">
                  <span className="composer-acl-badge"><ShieldCheckIcon width={13} height={13} />Chỉ truy xuất nguồn trong ACL</span>
                  <small className="muted char-count">{Array.from(question).length.toLocaleString('vi-VN')} / 2.000</small>
                </div>
                <div className="composer-submit">
                  <kbd className="keycap" aria-hidden="true">Ctrl + Enter</kbd>
                  {busy && !checking ? (
                    <button className="button" type="button" onClick={() => active.current?.controller.abort()}>Dừng chờ</button>
                  ) : <button className="button primary composer-send" type="submit" disabled={busy || !question.trim() || Array.from(question.trim()).length > 2000}>
                    <SendIcon width={15} height={15} />
                    {currentRecovery?.action === 'new-id' && currentRecovery.turn.question === question.trim()
                      ? 'Gửi lại câu hỏi' : 'Gửi câu hỏi'}
                  </button>}
                </div>
              </div>
            </form>
          </div>
        </footer>
      )}
    </section>
  )
}
