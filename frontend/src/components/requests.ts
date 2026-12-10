import { useInfiniteQuery } from '@tanstack/react-query'
import { useSyncExternalStore } from 'react'
import { auth } from '../lib/auth'

type Page<T> = { items: T[]; next_cursor: string | null; total?: number }

export function useSession() {
  return useSyncExternalStore(auth.subscribe, auth.getSnapshot)
}

export function pagedResource<T>(
  epoch: number,
  queryKey: readonly unknown[],
  path: string,
  parameters: Record<string, string> = {},
  enabled = true,
) {
  return {
    queryKey: [...queryKey, epoch],
    enabled,
    initialPageParam: '',
    getNextPageParam: (page: Page<T>) => page.next_cursor || undefined,
    queryFn: ({ pageParam, signal }: { pageParam: string; signal: AbortSignal }) => {
      const search = new URLSearchParams(parameters)
      if (pageParam) search.set('cursor', pageParam)
      return auth.request<Page<T>>(`${path}?${search}`, { signal })
    },
  }
}

export function usePagedResource<T>(
  queryKey: readonly unknown[],
  path: string,
  parameters: Record<string, string> = {},
  enabled = true,
) {
  const { epoch } = useSession()
  return useInfiniteQuery(pagedResource<T>(epoch, queryKey, path, parameters, enabled))
}

export function json(method: string, body: unknown): RequestInit {
  return {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  }
}
