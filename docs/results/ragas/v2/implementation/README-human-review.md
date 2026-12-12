# Hướng dẫn Human Review DEV v2

Đây là bản đề xuất có AI hỗ trợ soạn rubric/controls. Chưa có điểm hoặc quyết định human mới. Không mở `review/key.json`, control proposal hoặc điểm judge trước khi chấm. Không sửa các phiếu gốc; ghi vào bản sao hoặc gửi điểm theo ID trong chat sau khi thực sự đọc nội dung.

## Thứ tự và tiêu chí

1. `review/rubric.md`: 4 rubric (dedup từ 48 occurrences). Đọc điều kiện answer/refusal, ánh xạ raw1/3/5 → C0/1/2, tiêu chí calibration. Quyết định approved=true/false; ghi lý do nếu cần revise. Đồng ý rubric không phải duyệt API hoặc nghiệm thu calibration.
2. `review/controls_cf.md`: 24 controls tổng hợp, tách khỏi 24 outputs tự nhiên. Chấm C và F 0/1/2; hiện cả24 controls là câu trả lời nên không dùng N/A. C đánh giá so với reference và nguồn chuẩn; F chỉ so với supplied context. C2/F0 là khả thi nếu câu trả lời đúng nhưng không có bằng chứng trong context được cấp.
3. `review/context_precision.md`: 90 verdicts dedup từ110 occurrences. Chấm useful0/1 cho riêng context đang hiển thị đối với question/reference. Dedup bao gồm principal/as-of; không suy rộng giữa quyền hoặc phiên bản khác nhau.
4. `review/reference_review.md`: 22 mục. Xác nhận reference và evaluator-only evidence, điều kiện/giới hạn và các AI-proposed fact units. Nếu thiếu/sai, ghi reference_confirmed=false, không sửa frozen reference để nâng điểm. Proposal này không thay native claim segmentation.
5. `review/relevance_optional.md`: 37 mục dedup từ41 occurrences. Chấm R0 off-topic / R1 liên quan một phần / R2 trực tiếp liên quan. Đây là annotation diagnostic tùy chọn, độc lập với correctness.

Sau DEV judge được duyệt/chạy, `post-review` sẽ xuất thêm CR (attributed0/1 cho từng native claim, ẩn verdict/reason) và COV (complete=true/false về việc các native claims bao phủ mọi fact/điều kiện trong reference). Không thể chuẩn bị các native claims thật trước khi có kết quả. Chưa có CR/COV được chấm hoặc giả lập cho dataset này. Post-review phải bảo toàn các annotation đã xác nhận trước đó; labels gắn cùng config/source.

## Định dạng lưu

JSONL gốc chứa payload/hash và tất cả grade/reviewer/reviewed_at=null, human_confirmed=false. Tạo bản sao `annotations.jsonl` ngoài thư mục baseline, giữ nguyên item_id/kind/config_hash/payload/item_sha256. Chỉ điền các dòng thực sự đã đọc:

- RUB: grade={"approved": true hoặc false}.
- CF: grade={"C": 0/1/2, "F": 0/1/2}.
- CP: grade={"useful": 0 hoặc 1}.
- REF: grade={"reference_confirmed": true hoặc false}.
- REL: grade={"R": 0/1/2}.
- CR sau judge: grade={"attributed": 0 hoặc 1}.
- COV sau judge: grade={"complete": true hoặc false}.

Mỗi dòng đã xác nhận cần reviewer thật, reviewed_at ISO-8601 (khuyến nghị có +07:00), human_confirmed=true. Không điền tên/thời gian/accept tự động cho dòng chưa chấm. False/reject được lưu để chặn readiness; revise cần vòng protocol mới, không sửa baseline âm thầm.

## Các gate tiếp theo

Implementation/offline đã được duyệt; inference chưa được duyệt. Sau human rubric/control review, chạy lại `prepare --annotations <bản đã chấm>` offline để bind execution hash. File api_approval.proposed.json vẫn approved=false; cần người dùng duyệt riêng quota/config cụ thể trước khi execute. Không dùng scope/run ID mới để reset quota. Đừng sửa config để tiếp tục một run; unresolved in-flight usage phải audit rồi mới có thể quyết định tiếp tục.

Sau DEV, cần CP/REF/CR/COV labels đầy đủ và báo cáo comparison trước human calibration acceptance. TEST, multi-turn Ragas và merge vẫn cần phê duyệt riêng; runner này không có TEST mode. 24 DEV grades cũ và210 TEST grades không được sửa.
