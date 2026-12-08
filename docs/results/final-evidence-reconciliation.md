# Final Evidence Representation Reconciliation (`test-085`, `dev-mt-04`, `test-mt-06`)

- **Date:** 2026-12-08
- **Status:** **PENDING USER CONFIRMATION** (`276/279` effective `ACCEPT` preserved; `0` fabricated `ACCEPT` entries written for the 3 updated hashes)
- **Scope:** Minimal verbatim diff, locator, mapped `chunk_id`, mapped chunk text, and sufficiency check for the 3 items invalidated by chunk-alignment edits.

---

## 1. Root Cause of Invalidation (All 3 Items)

Đối với cả 3 items (`test-085`, `dev-mt-04`, `test-mt-06`):
- **Không đổi:** `question`, `gold_answer`, `expected_policy`, `split`, `principal_fixture` (ACL), `fact_family`, `evaluation_group` / `strata`, `generation_subset` membership (`test-085`: `False`), và canonical corpus sources (`GEN-BEN-001_v1`, `HR-OFF-001_v1`, `HR-ONB-002_v1`, `GEN-TRV-001_v1`, `GEN-TRV-002_v1`).
- **Chỉ thay đổi:** `evidence_text` (và `locator` trong `test-mt-06`).
- **Vì sao phải đổi canonical `evidence_text` thay vì chỉ cập nhật `gold_mapping.jsonl`:** `scripts/freeze_benchmark.py` ánh xạ trực tiếp `evidence_text` (sau chuẩn hóa khoảng trắng) như một substring trong `.local/ingest_bge_full/chunks.jsonl` (sinh từ PDF/DOCX parser thực tế). Vì `evidence_text` nằm trong `data/benchmark/test/questions.jsonl` và `data/benchmark/multi_turn/*/conversations.jsonl`, mọi chỉnh sửa trên `evidence_text` đều làm thay đổi canonical `content_sha256` của item và làm mất hiệu lực `accept` cũ trong `data/benchmark/review_log.jsonl`. SPEC và hash contract được giữ nguyên, không bỏ qua invalidation.

---

## 2. Verbatim Diff & Sufficiency Verification

### 2.1 `test-085` (`test/questions.jsonl`)

- **Old SHA-256 (`review_log.jsonl`):** `2f50ac2f2590dd6ec285946ae0d64867744aea489564524707d85fc6c2335eb0`
- **New SHA-256:** `9c04ce8d8f100c1dd4a5a771f4db3239d8db78499b024039f715018050a0186f`
- **Source / Version:** `GEN-BEN-001_v1` (PDF, ACL `['all']`)

#### `E-T085-1`
- **Locator (không đổi):** `{"section": "3.1 Hạn mức quyền lợi bảo hiểm", "line_start": 47, "line_end": 47}`
- **Evidence trước:**
  ```text
  | Điều trị ngoại trú | 15.000.000 VND/năm | Tối đa 2.500.000 VND/lần khám | Đồng chi trả 20% ngoài danh sách bảo lãnh |
  ```
- **Evidence sau:**
  ```text
  15.000.000 VND/năm
  Tối đa 2.500.000 VND/lần
  khám
  Đồng chi trả 20% ngoài
  danh sách bảo lãnh
  ```
- **Mapped Chunk ID:** `ff610578-c325-512b-93c7-13f0c0e3d7fb` (`ord=9`, `page=1`)
- **Mapped Chunk Text:**
  ```text
  15.000.000 VND/năm
  Tối đa 2.500.000 VND/lần
  khám
  Đồng chi trả 20% ngoài
  danh sách bảo lãnh
  Nha khoa cơ bản
  ```

#### `E-T085-2`
- **Locator (không đổi):** `{"section": "3.1 Hạn mức quyền lợi bảo hiểm", "line_start": 48, "line_end": 48}`
- **Evidence trước:**
  ```text
  | Nha khoa cơ bản | 3.000.000 VND/năm | Lấy cao răng tối đa 500.000 VND/lần | Không gồm thẩm mỹ, niềng răng |
  ```
- **Evidence sau:**
  ```text
  3.000.000 VND/năm
  Lấy cao răng tối đa 500.000
  VND/lần
  Không gồm thẩm mỹ, niềng
  răng
  ```
- **Mapped Chunk ID:** `be322e8e-65e7-5ac1-91c4-1b729ceae028` (`ord=10`, `page=1`)
- **Mapped Chunk Text:**
  ```text
  3.000.000 VND/năm
  Lấy cao răng tối đa 500.000
  VND/lần
  Không gồm thẩm mỹ, niềng
  răng
  Tai nạn cá nhân 24/7
  ```

- **Kiểm tra ngữ nghĩa & cấu trúc bảng:**
  - Các giá trị số và đơn vị (`15.000.000 VND/năm`, `2.500.000 VND/lần khám`, `Đồng chi trả 20% ngoài danh sách bảo lãnh`, `3.000.000 VND/năm`, `Lấy cao răng tối đa 500.000 VND/lần`, `Không gồm thẩm mỹ, niềng răng`) **còn đủ**.
  - **Cảnh báo mất row identity & column headers:** Do `pypdf` tách bảng PDF theo ranh giới ô, nhãn `"Điều trị ngoại trú"` nằm ở cuối chunk trước (`bce2fbb3-49d7-5652-9a49-628d82ebf1ba`, `ord=8`), nhãn `"Nha khoa cơ bản"` nằm ở cuối chunk `ff610578-...` (`ord=9`), còn header các cột nằm ở chunk trước đó nữa. Bản thân `E-T085-1` và `E-T085-2` mới **không còn** tên hạng mục (`Điều trị ngoại trú` / `Nha khoa cơ bản`) và **không còn** column headers.

---

### 2.2 `dev-mt-04` (`multi_turn/dev/conversations.jsonl`, Turn 2)

- **Old SHA-256 (`review_log.jsonl`):** `106e2a884f9d3ad911c30cbd8352674b95955515e0a89d7457d6928579438cbe`
- **New SHA-256:** `e38aaaac81c226969e2e661b39ee6d1ed195859cf735afd622d953bd61461ffe`
- **Source / Version:** `HR-OFF-001_v1` (DOCX, ACL `['hr']`)

#### `MT-D04-2a`
- **Locator (không đổi):** `{"section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ", "line_start": 84, "line_end": 86}`
- **Evidence trước:**
  ```text
  HRBP phối hợp trực tiếp với IT Security thực hiện **thu hồi quyền truy cập khẩn cấp ngay lập tức trong vòng 30 phút** ngay trước hoặc đồng thời với thời điểm công bố quyết định chấm dứt hợp đồng. Mốc bắt đầu cửa sổ 30 phút là thời điểm HRBP kích hoạt yêu cầu thu hồi khẩn cấp hợp lệ tới IT Security theo quyết định chấm dứt đã được xác nhận, được ghi trong log. IT Security phải hoàn tất không muộn hơn cả hai mốc: 30 phút sau thời điểm kích hoạt và thời điểm công bố quyết định. Không được hiểu là được chờ thêm 30 phút sau công bố; yêu cầu gửi chậm không làm dời hạn thu hồi.
  ```
- **Evidence sau:**
  ```text
  HRBP phối hợp trực tiếp với IT Security thực hiện **thu hồi quyền truy cập khẩn cấp ngay lập tức trong vòng 30 phút** ngay trước hoặc đồng thời với thời điểm công bố quyết định chấm dứt hợp đồng. Phòng IT lưu trữ nhật ký thu hồi (revocation audit log) gắn với mã hồ sơ nhân sự để phục vụ kiểm toán bảo mật định kỳ.

  Mốc bắt đầu cửa sổ 30 phút là thời điểm HRBP kích hoạt yêu cầu thu hồi khẩn cấp hợp lệ tới IT Security theo quyết định chấm dứt đã được xác nhận, được ghi trong log. IT Security phải hoàn tất không muộn hơn cả hai mốc: 30 phút sau thời điểm kích hoạt và thời điểm công bố quyết định.
  ```
- **Mapped Chunk ID:** `bdae71a3-d196-5780-b18c-29c5103abb79` (`ord=15`, `page=2`)
- **Mapped Chunk Text:**
  ```text
  4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ
  phạm bảo mật hoặc chấm dứt do rủi ro xung đột lợi ích), HRBP phối hợp trực tiếp với IT Security thực hiện **thu hồi quyền truy cập khẩn cấp ngay lập tức trong vòng 30 phút** ngay trước hoặc đồng thời với thời điểm công bố quyết định chấm dứt hợp đồng.
  Phòng IT lưu trữ nhật ký thu hồi (revocation audit log) gắn với mã hồ sơ nhân sự để phục vụ
  kiểm toán bảo mật định kỳ. Mốc bắt đầu cửa sổ 30 phút là thời điểm HRBP kích hoạt yêu cầu thu hồi khẩn cấp hợp lệ tới IT Security theo
  quyết định chấm dứt đã được xác nhận, được ghi trong log. IT Security phải hoàn tất không muộn hơn cả
  hai mốc: 30 phút sau thời điểm kích hoạt và thời điểm công bố quyết định. Không được hiểu là được chờ
  ```
- **Kiểm tra ngữ nghĩa:**
  - Giữ đủ: mốc HRBP kích hoạt yêu cầu hợp lệ, SLA 30 phút, hard deadline tại thời điểm công bố quyết định, revocation audit log; các unit khác (`MT-D04-3a`, `MT-D04-3b`) giữ nguyên quy tắc expiry sớm hơn.
  - **Lưu ý:** Câu cuối `"Không được hiểu là được chờ thêm 30 phút sau công bố; yêu cầu gửi chậm không làm dời hạn thu hồi."` bị cắt tại ranh giới chunk (`"Không được hiểu là được chờ"`) nên đã bị lược khỏi `MT-D04-2a` (và lưu ý phân biệt audit 4 giờ với operational SLA không nằm trong đoạn 84–86 này).

---

### 2.3 `test-mt-06` (`multi_turn/test/conversations.jsonl`, Turns 2–3)

- **Old SHA-256 (`review_log.jsonl`):** `4328a57c496405a1590d2432b6de41bc51810dc5dc7e29d8c45ee8f976abaae6`
- **New SHA-256:** `722a57155addd857bd9c20e21a22a8f5a7a57e4b34bbe70f3e09945610fd59d7`
- **Source / Version:** `GEN-TRV-002_v1` (PDF, ACL `['all']`)

#### `MT-T06-2` (Turn 2)
- **Locator trước:** `{"page": 1, "section": "2.2 Đặt vé máy bay quốc tế và thị thực (Visa)"}`
- **Locator sau:** `{"section": "2.2 Đặt vé máy bay quốc tế và thị thực (Visa)", "line_start": 37, "line_end": 37}`
- **Evidence trước:**
  ```text
  Trình duyệt và đặt vé máy bay công tác nước ngoài **trước tối thiểu
  14 ngày làm việc** so với ngày xuất cảnh. Trường hợp đặt gấp dưới 14 ngày làm việc bắt buộc có duyệt
  ngoại lệ bằng văn bản của Giám đốc khối (VP).
  ```
- **Evidence sau:**
  ```text
  14 ngày làm việc** so với ngày xuất cảnh. Trường hợp đặt gấp dưới 14 ngày làm việc bắt buộc có duyệt
  ngoại lệ bằng văn bản của Giám đốc khối (VP).
  ```
- **Mapped Chunk ID:** `2ccbd978-2c6c-59bc-9595-67ca93b4ceb2` (`ord=7`, `page=1`)
- **Mapped Chunk Text:**
  ```text
  14 ngày làm việc** so với ngày xuất cảnh. Trường hợp đặt gấp dưới 14 ngày làm việc bắt buộc có duyệt
  ngoại lệ bằng văn bản của Giám đốc khối (VP). - **Hạng vé tiêu chuẩn**: Áp dụng hạng **Phổ thông
  (Economy)** cho chặng bay dưới 10 giờ. Với chuyến bay thẳng liên lục địa từ **10 giờ trở lên**, có thể xét
  nâng lên **Phổ thông Đặc biệt (Premium Economy)** nếu chênh lệch giá không vượt 35% và có duyệt VP. -
  **Visa và hộ chiếu**: Công ty thanh toán 100% lệ phí visa công tác, dịch thuật công chứng và sinh trắc học
  theo biên lai; nhân viên tự lo hộ chiếu cá nhân còn hạn tối thiểu 06 tháng.
  ```

#### `MT-T06-2b` (Turn 2) & `MT-T06-3b` (Turn 3)
- **Locator trước:** `{"section": "3.2 Bảng hạn mức khách sạn và phụ cấp công tác phí quốc tế (USD)", "line_start": 59, "line_end": 59}` (giống nhau, không đổi)
- **Evidence trước:**
  ```text
  | US & Bắc Mỹ (Hoa Kỳ & Canada) | 130 USD/ngày | 280 USD/đêm | 360 USD/đêm | 75 USD/ngày |
  ```
- **Evidence sau:**
  ```text
  130 USD/ngày
  ```
- **Mapped Chunk ID:** `cda23e4e-ad0d-578f-b5e9-d13636ee6c5a` (`ord=20`, `page=2`)
- **Mapped Chunk Text:**
  ```text
  130 USD/ngày
  ```

- **Kiểm tra điều kiện sufficiency:**
  - **KHÔNG ĐẠT điều kiện sufficiency!** Substring `"130 USD/ngày"` (cả `evidence_text` lẫn toàn bộ nội dung chunk `cda23e4e-...`) **không chứa thông tin khu vực** (`US & Bắc Mỹ`) và **không chứa loại phụ cấp** (`Phụ cấp ăn uống & công tác phí (USD/ngày)`), do bảng PDF bị `pypdf` tách thành từng chunk rời (`ord=12` chứa header cột, `ord=19` chứa `"60 USD/ngày\nUS & Bắc Mỹ (Hoa Kỳ\n& Canada)"`, `ord=20` chỉ chứa `"130 USD/ngày"`).
  - Ngoài ra, `MT-T06-2` mới chỉ bắt đầu từ `"14 ngày làm việc**..."`, mất vế đầu `"Trình duyệt và đặt vé máy bay công tác nước ngoài **trước tối thiểu"` (nằm ở chunk `ecb98765-511f-5174-aa23-1fa1d4402960`, `ord=6`).
  - **Gợi ý khắc phục (nếu muốn đạt sufficiency đầy đủ trước khi ACCEPT):** Trong `GEN-TRV-002_v1`, chunk `2f07e049-4531-5567-81a1-143919d8800a` (`ord=24`) có sẵn ví dụ minh họa chứa đầy đủ `"San Francisco (khu vực US & Bắc Mỹ) ... phụ cấp cơ bản 5 × 130 = 650 USD"`, hoặc có thể bổ sung evidence unit cho chunk `ord=6` (`MT-T06-2`) và `ord=19` / `ord=12` (hoặc `ord=24`).
