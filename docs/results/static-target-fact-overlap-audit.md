# Static Target-Fact Overlap Audit (DEV vs TEST)

**Ngày thực hiện:** 2026-12-08 · **Phương pháp:** Đối chiếu tĩnh (deterministic text normalization, exact/substring evidence span comparison, và đối chiếu cặp DEV–TEST cùng `(fixture_id, version)` + số liệu/thuộc tính mục tiêu trên toàn bộ 50 DEV single-turn, 150 TEST single-turn, 5 DEV multi-turn, 15 TEST multi-turn, và 7 equivalent evidence units). Không chạy retrieval, reranker, embedding similarity search hay LLM trên TEST.

## Kết luận tổng quát

- **Phát hiện overlap thực sự:** **1 trường hợp** (`dev-024` vs `test-085` cũ trên `GEN-HOL-001_v1`, cùng hỏi hệ số làm thêm giờ ban đêm ngày lễ `390%` dù dùng hai `fact_family` khác nhau `holiday_overtime` và `test-holiday-night-ot-table`).
- **Các cặp cùng nguồn / cùng con số nhưng KHÔNG phải overlap target fact (đã kiểm tra thủ công):**
  - `dev-030` (`leave-tenure-bonus`: phép thâm niên tối đa +6 ngày) vs `test-001` (12 ngày phép năm cơ bản), `test-012`/`test-059` (trần 6 ngày nghỉ ốm tự khai), `test-mt-04` (phép năm/nghỉ ốm): khác thuộc tính và điều kiện áp dụng.
  - `dev-024` (390% OT đêm ngày lễ) vs `test-035` (ngày thành lập công ty 15/10): khác thuộc tính được hỏi.
  - `dev-026` (Document Ingestion `10 req/min`, burst `20`, `429`) vs `test-078` (RAG Query `30 req/min`, burst `60`, `429`): khác hàng/endpoint trong `ENG-API-001_v1`.
  - `dev-028` (`>$6,000–$10,000/yr`) vs `test-093` (`>$10,000–$25,000/yr`): khác tier trong `FIN-PRC-001_v1`.
  - `dev-036` (`MGT-STR-001` OKR) vs `test-075` (APAC launch): chỉ trùng mã số tài liệu.
- **Xử lý `test-085`:** Đã thay target fact của `test-085` sang bảng quyền lợi bảo hiểm `EKA-PVI-2026` (`Điều trị ngoại trú` và `Nha khoa cơ bản`) trong `GEN-BEN-001_v1` §3.1 (`fact_family: test-health-insurance-outpatient-dental-table`), bảo toàn `id`, `split`, `language`, `category`, `evaluation_group`, `principal_fixture`, `strata`, tổng 150 câu TEST và `generation_subset`.
- **Giới hạn công bố:** Audit tĩnh không phát hiện thêm exact/numeric target-fact overlap nào khác ngoài `test-085` trong phạm vi đối chiếu nêu trên; điều này không cấu thành tuyên bố tuyệt đối không tồn tại mọi dạng tương đồng ngữ nghĩa tinh vi khác.
