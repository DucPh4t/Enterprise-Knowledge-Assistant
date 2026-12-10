import { usePagedResource } from './requests'
import type { Group } from '../lib/types'
import { Failure, Loading } from './Status'

export function GroupField({
  ids, onChange, includeAll = true, required = false, disabled = false,
}: {
  ids: string[]
  onChange: (value: string[]) => void
  includeAll?: boolean
  required?: boolean
  disabled?: boolean
}) {
  const query = usePagedResource<Group>(['groups'], '/api/v1/groups', { limit: '100' })
  const groups = query.data?.pages.flatMap((page) => page.items)
    .filter((group) => includeAll || group.slug !== 'all') ?? []

  return (
    <fieldset className="group-field" disabled={disabled}>
      <legend>{includeAll ? 'Nhóm truy cập' : 'Nhóm thành viên'}</legend>
      <details>
        <summary>{ids.length > 0 ? `${ids.length} nhóm đã chọn` : 'Chọn nhóm'}</summary>
        <div className="group-options">
          {query.isPending && <Loading>Đang tải danh sách nhóm…</Loading>}
          {query.isError && <Failure error={query.error} retry={() => void query.refetch()} />}
          {query.isSuccess && groups.length === 0 && <p className="muted">Chưa có nhóm.</p>}
          {!query.isError && groups.map((group) => (
            <label key={group.id} className="check">
              <input
                type="checkbox"
                checked={ids.includes(group.id)}
                onChange={(event) => onChange(event.target.checked
                  ? [...ids, group.id] : ids.filter((id) => id !== group.id))}
              />
              {group.name}
            </label>
          ))}
          {query.hasNextPage && (
            <button className="button small" disabled={query.isFetching} type="button" onClick={() => void query.fetchNextPage()}>
              Xem thêm nhóm
            </button>
          )}
        </div>
      </details>
      {required && <small className="muted">Chọn ít nhất một nhóm.</small>}
    </fieldset>
  )
}
