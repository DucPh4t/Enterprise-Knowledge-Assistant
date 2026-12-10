export function recoveryAction(
  code: string,
  persisted: { storage_status: string; error_code?: string | null } | undefined,
): 'same-id' | 'new-id' | 'history' {
  if (persisted?.storage_status === 'completed') return 'history'
  if (persisted?.storage_status === 'failed' || code === 'INTERRUPTED') return 'new-id'
  return 'same-id'
}
