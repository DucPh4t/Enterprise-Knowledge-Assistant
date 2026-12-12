# B2-CP-036 — đối chiếu chính xác payload và hai verdict

Nhãn human vẫn là1. Audit chỉ đọc dữ liệu cũ, không rerun judge.

| Field | R3:dev-010 | CTRL-023 |
|---|---|---|
| rank | 2 | 4 |
| trace_attempt | 149 | 370 |
| human_label | 1 | 1 |
| judge_verdict | 1 | 0 |
| response_id | resp_04919708511328bd016b1d83d116f887d0a96b3113a5f88242 | resp_0a23bcd451e9f4a2016b1d86bad30087d084aaf68d6178d231 |
| response_created | 1797096401 | 1797097146 |
| response_model | gpt-6-luna | gpt-6-luna |
| request_sha256 | bdc9fb7cda1d4af06cd90eaee591098272fdd6c36cbe4c42a07cb86943a6a1df | bdc9fb7cda1d4af06cd90eaee591098272fdd6c36cbe4c42a07cb86943a6a1df |
| native_prompt_sha256 | 1d879e601fc951a2460ac2b4d4b32b6534166438130b82f9e5e96e325989c48d | 1d879e601fc951a2460ac2b4d4b32b6534166438130b82f9e5e96e325989c48d |

Response timestamps: 2026-12-13T00:26:41+07:00 và 2026-12-13T00:39:06+07:00; cách nhau 745 giây.

## Question và reference

For REST API collection pagination, what are the default and maximum page sizes, and what error is returned if a client sends a limit above the maximum?

The default `limit` is 20 items when omitted and the maximum allowed is 100 items per request. Supplying `limit < 1` or `limit > 100` returns `HTTP 400 Bad Request` with error code `API-400-LIMIT` rather than silently clamping.

## Toàn văn context giống nhau

~~~~text
[S2] title: Internal REST API Design, Versioning and Rate Limiting Standard | fixture_id: ENG-API-001 | version: v1 | effective_from: 2026-01-01 | locator: lines=51-62, section=3.1 Cursor-Based Pagination Standard (`Default 20`, `Max 100`)
3.1 Cursor-Based Pagination Standard (`Default 20`, `Max 100`)
token representing the deterministic sort tuple (e.g., `(created_at, id)`). Clients must treat cursors as opaque strings and never construct or parse them manually. Standard paginated response envelope:
```json
{
"data": [
{"id": "01945a2c-7f31-7a10-9c44-8e21b9d4c102", "title": "Staging Runbook"}
],
"pagination": {
"limit": 20,
"next_cursor": "eyJjcmVhdGVkX2F0IjoiMjAyNi0wMS0xNVQwODozMDowMFoiLCJpZCI6IjAxOTQ1YTJjIn0",
"has_more": true
}
}
```
~~~~

## Request settings

~~~~json
{
  "model": "cx/gpt-6-luna",
  "max_tokens": 2048,
  "response_format": {
    "type": "json_object"
  },
  "seed": 42,
  "temperature": 0,
  "top_p": 0.1
}
~~~~

Hai full request JSON objects bằng nhau; ledger canonical serialization có cùng SHA-256. Toàn bộ system/user message strings và native prompt cũng bằng nhau. Không có conversation history, control tag, human label hoặc thứ hạng trong prompt. Rank2/4 chỉ là vị trí trong ordered list khi tính AP.

Bản ghi không lưu auth headers hoặc toàn bộ wire bytes; kết luận equality giới hạn ở recorded request JSON và prompt, không suy diễn hidden upstream state. `temperature=0`, `seed=42` là tham số đã gửi, không phải cam kết provider thực thi determinism. `top_p=0.1` là default Ragas Instructor đã pin và có trong cả hai payload thực tế.

[Full request JSON, gồm system schema và native prompt](cp-036-exact-request.json). [Hai observations đầy đủ](cp-036-two-observations.json).

## Raw judge reasoning

**Verdict1 — natural:**

The context confirms the default page size of 20 and maximum of 100, but it does not state what error is returned when the limit exceeds the maximum. Therefore, it only partially supports the answer.

**Verdict0 — control:**

The context supports the default page size of 20, but it does not state the maximum of 100 or the HTTP 400 response and error code for exceeding the limit. It therefore only partially supports the answer and does not provide enough information to establish its key claims.

Cả hai cùng thừa nhận context chỉ hỗ trợ một phần. Observation0 còn nói không có maximum100 dù heading chứa`Max100`. Không có parse error hoặc truncation để giải thích khác biệt: response hoàn tất bình thường,53/66 completion tokens dưới2048.

## Kết luận có bằng chứng

Đây là inconsistency quan sát được tại judge/service boundary dưới recorded input/config giống nhau. Không thể quy lỗi cho rank vì rank không được gửi vào native binary prompt. Không có bằng chứng xác định seed bị bỏ qua, hidden routing/cache, model revision hay cơ chế nondeterminism nội bộ nào là nguyên nhân cụ thể.

Giữ cả hai verdict và conflict; không majority vote, không chọn response tốt hơn, không sửa human label. Native AP phải thay đổi theo ordered list, nhưng đó là cơ chế khác với việc binary verdict đổi trên cùng single-context input.
