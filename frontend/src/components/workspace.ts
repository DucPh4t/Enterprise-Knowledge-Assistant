const storageKey = 'eka.workspace'

type PendingTurn = { question: string; requestId: string }

type Workspace = {
  owner: string
  route: string
  draft?: { route: string; question: string }
  pending?: Record<string, PendingTurn>
}

let fallback: Workspace | undefined

function chatRoute(path: string) {
  return /^\/chat(?:\/[a-zA-Z0-9-]+)?$/.test(path)
}

function protectedRoute(path: string) {
  return chatRoute(path) || path === '/documents' || path === '/admin/users'
}

function readWorkspace(): Workspace | undefined {
  try {
    const raw = sessionStorage.getItem(storageKey)
    return raw === null ? undefined : JSON.parse(raw)
  } catch {
    return fallback
  }
}

function writeWorkspace(workspace: Workspace) {
  fallback = workspace
  try {
    sessionStorage.setItem(storageKey, JSON.stringify(workspace))
  } catch {
    // Keep the current draft in this tab if storage is unavailable.
  }
}

export function readDraft(owner: string, route: string) {
  const workspace = readWorkspace()
  if (workspace?.owner !== owner) return ''
  return workspace.draft?.route === route ? workspace.draft.question : workspace.pending?.[route]?.question ?? ''
}

export function pendingTurn(owner: string, route: string) {
  const workspace = readWorkspace()
  return workspace?.owner === owner ? workspace.pending?.[route] : undefined
}

export function rememberTurn(owner: string, route: string, turn: PendingTurn) {
  if (!chatRoute(route)) return
  const stored = readWorkspace()
  const workspace = stored?.owner === owner ? stored : { owner, route }
  workspace.route = route
  workspace.pending = { ...workspace.pending, [route]: turn }
  if (workspace.draft?.route === route) delete workspace.draft
  writeWorkspace(workspace)
}

export function settleTurn(owner: string, route: string, requestId: string) {
  const workspace = readWorkspace()
  if (workspace?.owner !== owner || workspace.pending?.[route]?.requestId !== requestId) return
  delete workspace.pending[route]
  if (!Object.keys(workspace.pending).length) delete workspace.pending
  writeWorkspace(workspace)
}

export function reconcileWorkspace(userId: string | null, notice: string | null) {
  const workspace = readWorkspace()
  if (workspace && (userId ? userId !== workspace.owner : notice === null)) discardWorkspace()
}

export function restoreRoute(owner: string) {
  const workspace = readWorkspace()
  return workspace?.owner === owner && protectedRoute(workspace.route) ? workspace.route : '/chat'
}

export function saveDraft(owner: string, route: string, question: string) {
  if (!chatRoute(route)) return
  const stored = readWorkspace()
  const workspace = stored?.owner === owner ? stored : { owner, route }
  if (question || workspace.pending?.[route]) {
    workspace.draft = { route, question }
  } else if (workspace.draft?.route === route) {
    delete workspace.draft
  }
  writeWorkspace(workspace)
}

export function saveRoute(owner: string, route: string) {
  if (!protectedRoute(route)) return
  const stored = readWorkspace()
  writeWorkspace(stored?.owner === owner ? { ...stored, route } : { owner, route })
}

export function discardWorkspace() {
  fallback = undefined
  try {
    sessionStorage.removeItem(storageKey)
  } catch {
    // Storage can be unavailable in private browsing.
  }
}
