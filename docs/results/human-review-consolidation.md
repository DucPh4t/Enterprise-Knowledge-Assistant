# Xác nhận nghiệp vụ và thay đổi chờ validation tổng hợp

Ngày 2026-12-08. Nguồn trạng thái là lời xác nhận của người dùng trong chat. Đây không phải review_log và không chứng nhận Human Review toàn văn/evidence.

| Nhóm | Xác nhận nghiệp vụ | Human Review chính thức |
| --- | --- | --- |
| G1 | Đã đồng ý phương án, giữ nguyên | Chờ đọc/xác nhận toàn văn cuối cùng |
| G2 | ACL, WFH, đào tạo, thử việc giữ theo phương án. Cho bổ sung equivalent evidence ba câu. VPN/OT chuyển G8. | Chờ đọc/xác nhận toàn văn/evidence cuối cùng |
| G3.1 | Accept nghiệp vụ | Chờ toàn văn |
| G3.2 | Người dùng đã xác nhận >800 đến ≤1.500 USD, giữ cấp duyệt và không bond. Đã sửa một ô HR-TRN. | Chờ toàn văn/hash cuối cùng |
| G3.3 | Accept nghiệp vụ, 10 ngày trong 30 ngày, VP bổ sung | Chờ toàn văn |
| G3.4 | Accept nghiệp vụ, đồng bộ bảng và thân | Chờ toàn văn |
| G4.1/G4.2 | Đã Accept nghiệp vụ theo các điều kiện bảo mật, lịch và ma trận tuyển dụng | Chờ toàn văn/hash cuối cùng |
| G5.1–G5.7 | Đã xác nhận nghiệp vụ, điều kiện 4/6/7 đã diễn đạt trong nguồn | Chờ validation và toàn văn/hash cuối cùng |
| G6.1–G6.6 | Đã xác nhận nghiệp vụ và áp dụng toàn bộ (`FIN-PRC-001`, `FIN-PRC-002`, `FIN-AUD-001`, `MGT-GOV-001_v2`), stage `dev-028` & `test-099`. | Chờ toàn văn/hash cuối cùng |
| G7.1–G7.4 | Đã xác nhận nghiệp vụ và áp dụng điều kiện (`ENG-DEP-002_v2`, `ENG-INC-004_v2`, `ENG-DR-001`, `MGT-BCP-001`). | Chờ toàn văn/hash cuối cùng |
| G8.1 | **BLOCKED / OPEN** (`revise` — đối chiếu mâu thuẫn báo cáo G7.2 ghi 15p vs nguồn `ENG-INC-004_v2` & `GEN-COM-001` ghi 5p). | Chờ quyết định của user (5p hay 15p) |
| G8.2 | Đã xác nhận có điều kiện (`GEN-ETH-001`: 14 ngày làm việc onboarding + trần 30 ngày lịch + định kỳ tháng 1; `SEC-101` 7 ngày; giữ nguyên thử việc). | Chờ toàn văn/hash cuối cùng |
| G8.3–G8.4 | Đã xác nhận và áp dụng vào `GEN-HOL-001.md` (trần 4h vs ngoại lệ P1 8h có VP duyệt; cơ chế xác nhận OT từ xa trên SaaS hợp lệ không bắt buộc VPN). | Chờ toàn văn/hash cuối cùng |

## Bản bổ sung mapping G2 đã chuẩn bị

File: [g2-equivalent-evidence.jsonl](../../data/benchmark/pending/g2-equivalent-evidence.jsonl).

Ba question IDs test-019, test-065, test-138. Tổng cộng bốn required evidence units được thêm lựa chọn HBK, không thêm unit bắt buộc. test-065 giữ evidence thưởng HR-REC riêng. Có primary support, equivalent support, source span, locator, version/document IDs, ACL, date và hashes để kiểm tra lại khi gộp. Kiểm tra trên chunks đã có, không ingest/retrieve.

Đây là annotation bổ sung chờ materialize ở đợt tổng hợp, chưa chỉnh gold_mapping.jsonl hoặc benchmark.lock.json hiện tại. Lý do: schema legacy chỉ lưu một fixture/version cho mỗi unit, evaluator hiện tại chỉ đọc chunk_ids của nguồn chính, chưa sử dụng đủ alternative supporting sets đa nguồn. Không được nhét chunk HBK vào version_id của HR, thêm nguồn phụ thành một unit bắt buộc, hoặc báo rằng evaluator hiện đã hỗ trợ đầy đủ.

Đợt tổng hợp phải gộp dữ liệu annotation và bảo đảm mọi consumer (validator, chunk/source relevance, coverage, freeze/regeneration) cùng hiểu OR giữa các sufficient sets, AND trong mỗi set, AND giữa các required units. Đây là công việc về annotation và đo lường. Không implement lại R0–R5 và không chạy test retrieval. Cho tới khi việc này được kiểm tra, mapping bổ sung chưa phải frozen gold có thể nghiệm thu.

Ví dụ cần bảo toàn khi gộp:

- test-019: HR đoạn gốc hoặc HBK đều đủ câu trả lời.
- test-138: HR đoạn gốc hoặc HBK đều đủ mức 90% cho Kỹ thuật thử việc 60 ngày.
- test-065: chỉ HBK đủ hai facts lương, chưa đủ thưởng. HBK + HR-REC mới đủ toàn câu. Cùng một chunk HBK có thể hỗ trợ hai unit salary, không làm hai unit ấy thành hai nguồn bắt buộc.

## Thay đổi nguồn đã áp dụng và các việc còn chờ

- G3.2 đã áp dụng sau xác nhận: HR-TRN đổi đúng một ô tier thành >800 đến ≤1.500 USD. Cần render/reconcile source, generated MD, chunks/embeddings và lock tại đợt rebuild tổng hợp. Chưa chạy các bước đó trong lượt này.
- G8: xác nhận bằng chứng giờ OT khi SaaS trên mạng nhà tin cậy được phép không VPN. Chưa đổi GEN-HOL.
- G4 đã được xác nhận: dev-018 có bản mapping tương đương [g4-equivalent-evidence.jsonl](../../data/benchmark/pending/g4-equivalent-evidence.jsonl). Chưa materialize vào dev gold.
- HR-PRF đã bổ sung câu làm rõ October promotion-only và phê duyệt ngoài kỳ HR Director + CFO + CEO. Source mới cần rebuild tổng hợp, không mở thêm bảng lương/mức thưởng/ngân sách.
- G5 đã xác nhận: HR-OFF, HR-ONB-002, MGT-IP cập nhật điều kiện SLA/BYOD/nghỉ gấp/TTL. GEN-IT và HR-ONB-001 giữ nguyên. Xem [G5 sau cập nhật](human-review-g5-applied.md).
- Bản [benchmark G5](../../data/benchmark/pending/g5-benchmark-revisions.jsonl) và [equivalent G5](../../data/benchmark/pending/g5-equivalent-evidence.jsonl) chờ gộp. Canonical benchmark vẫn là snapshot cũ, không tự coi gold cũ đã phản ánh G5.
- G6 có các quyết định cần duyệt ở [hồ sơ G6](human-review-g6-business.md), chưa đổi nguồn Finance/MGT-GOV.
- Full-text/hash Human Review của mọi mục còn thiếu. review_log.jsonl vẫn 0 entries.

## Thứ tự validation/rebuild trước freeze

1. Hoàn tất các quyết định nghiệp vụ và chốt nội dung nguồn.
2. Nếu nguồn đổi so với snapshot hiện tại, render/rebuild phần cần thiết và kiểm identity/hashes. Nếu chỉ annotation đổi, dùng lại chunks/embeddings đã xác minh, không chạy ingestion cho từng nhóm.
3. Materialize tất cả mapping bổ sung trên snapshot cuối, kiểm chứng version đang hiệu lực, ACL, locator, exact span và tính đủ của từng sufficient set. Không lựa chọn cấu hình dựa trên test.
4. Trình toàn văn và gold cuối cùng theo ID/hash cho người dùng xác nhận. Mọi thay đổi tiếp theo phải làm lại xác nhận của mục bị ảnh hưởng.
5. Chỉ ghi review_log từ quyết định Human Review thực tế. Kiểm tra đủ phạm vi A01-17 và A02-9, split/family, quotas, generation subset, multi-turn và lock hashes. Không ghi gate đạt khi còn thiếu accept hợp lệ.
6. Freeze khi các điều kiện đầy đủ. Sau dependency gates mới chạy R0–R5 trên cùng frozen dev, tuning dev-only theo A03-12. Test retrieval giữ tới Phase 7.

## Snapshot sau sửa biên HR-TRN

HR-TRN trước: `52a1ffc4f759c50fbc66e14158d8bf5db9d73a340f9d8a4f5c0835a803106bf3`. Sau: `9cfbb53a8eb97dd66e651843c428ab1d26722103ba2ee5be8350ddb7418e175e`. Chỉ một ô bảng thay đổi. Corpus/benchmark lock hiện tại vẫn mô tả snapshot trước sửa biên, cần đối chiếu và cập nhật trong đợt rebuild. Không dùng trạng thái lock cũ để chứng nhận nguồn cuối đã hợp lệ hoặc frozen. Bản mapping G2 giữ guards theo snapshot gốc, phải rebase/validate trên snapshot cuối khi materialize.

## Snapshot sau điều kiện G4

HR-PRF trước: `794c8aea30281601235eee78880321a9a73f32786084f85b558ecdd87af99529`. Sau: `265b0e2bfef135bf98d7c5a876dfd35de77dc4d6ac477f1f59ee38f9877af314`. Bản G2 pending đã được bảo toàn. Đã thêm bản G4 pending cho dev-018, một unit có alternative source. Tổng cộng pending G2/G4 là 4 câu và 5 required units được bổ sung lựa chọn nguồn, không tăng số required units. Không có Human Review accept. Cả HR-TRN và HR-PRF cần được đối chiếu trong lần rebuild cuối.

## Sau xác nhận G5

Đã cập nhật ba nguồn G5, chỉ thuộc corpus giả lập. Không bổ sung tính năng quản lý thiết bị, TTL contractor, IAM hoặc offboarding automation cho EKA. Mã ứng dụng/SPEC và security fixtures giữ nguyên. Staged benchmark G5 gồm hai câu dev và ba turns trong dev-mt-04; hai equivalent units bổ sung deadline16:00 cho dev-022 và dev-mt-04:2. Bản pending G2/G4 giữ nguyên bytes. Tất cả locator/chunk của nguồn đã thay đổi và guards của pending artifacts phải được rebase trên snapshot cuối. Không ghi Human Review hoặc chạy rebuild/ingestion/retrieval trong lượt này.

## Sau xác nhận hoàn tất G6 & G7

- **G6 hoàn tất:** Đã áp dụng G6.5 vào `FIN-PRC-002.md` (chuẩn `$1,000 USD`, quy đổi Treasury rate tại ngày ghi nhận, so sánh giá trị chưa làm tròn bằng decimal arithmetic, `ROUND_HALF_UP` 2 chữ số chỉ để hiển thị; tách rõ tỷ lệ hiển thị `2.78%/2.08%/1.67%` với công thức `cost / useful_life_months`), và stage cả `dev-028` + `test-099` vào `data/benchmark/pending/g6-benchmark-revisions.jsonl`. Toàn văn & SHA-256 lưu tại `docs/results/human-review-g6-applied.md`.
- **G7 đã áp dụng:** Giữ nguyên `ENG-DEP-002_v2.md` & `ENG-INC-004_v2.md`, cập nhật `ENG-DR-001.md` & `MGT-BCP-001.md` (`G7.4`: phân loại độc lập Crisis Tier vs DR Tier, tính deadline tuyệt đối từ start event riêng thay vì `min(RTO_BCP, RTO_DR)`, chỉ lấy deadline sớm hơn khi cùng service/data và recovery outcome; BCP không nới lỏng DR; giữ nguyên ACL `engineering`/`management`). Toàn văn & SHA-256 lưu tại `docs/results/human-review-g7-applied.md`.
- **Bảo toàn pending:** Toàn bộ pending G2, G4, G5 được giữ nguyên bytes; `review_log.jsonl` vẫn 0 entries.
- **Đang chờ quyết định duy nhất ở G8.1:** Sau khi user chốt G8.1 (`5 phút` theo `ENG-INC-004_v2`/`GEN-COM-001` hay `15 phút`), thực hiện đợt consolidation & validation toàn phần (corpus + benchmark + pending G2/G4/G5/G6), rebuild artifacts, trình Human Review chính thức theo batch, ghi `review_log.jsonl`, freeze và chạy Phase 3 **đầy đủ 6 modes `R0–R5`** + paired comparisons + dev-only tuning theo `A03-12`.
