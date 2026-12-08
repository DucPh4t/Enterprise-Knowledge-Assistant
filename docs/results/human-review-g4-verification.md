# G4 · Đối chiếu điều kiện xác nhận nghiệp vụ

Ngày 2026-12-08. Người dùng đã Accept G4.1/G4.2 về nghiệp vụ. Chưa ghi Human Review. Đây là kiểm tra tĩnh tác động G4, không chạy lại Automated Pre-review, rebuild, ingestion, retrieval hoặc tuning.

## G4.1 · Facts được chia sẻ và giới hạn ACL

- Giữ hai kỳ đánh giá June/December. Regular merit ngày 01/04. Ngày 01/10 chỉ xét thăng bậc, không là kỳ merit đại trà. Thưởng KPI tháng 1, eligibility theo FIN-SAL.
- HR-PRF §2.1 nay nói rõ mọi thay đổi lương ngoài tháng 4/10 cần HR Director + CFO + CEO theo FIN-SAL §5.1. Ngoại lệ thăng bậc sớm chỉ có CHRO/CEO không thay thế chữ ký CFO khi thay đổi lương ngoài kỳ.
- Delta của lượt này chỉ bổ sung các câu lịch/điều kiện phê duyệt trên. Không thêm con số mức thưởng, bảng lương, công thức bonus, ngân sách hay danh sách cá nhân.
- ACL HR-PRF vẫn hr/management, FIN-SAL vẫn finance. Việc chép facts lịch đã được người dùng cho phép không cấp quyền đọc FIN-SAL.
- HR-PRF content_sha256 trước lượt này: `794c8aea30281601235eee78880321a9a73f32786084f85b558ecdd87af99529`. Sau: `265b0e2bfef135bf98d7c5a876dfd35de77dc4d6ac477f1f59ee38f9877af314`. Nguồn đã thay, cần rebuild tổng hợp. Các chunks cũ không được tự coi đã chứa phần câu mới.

| Principal | HR-PRF hr/management | FIN-SAL finance | Ý nghĩa |
| --- | --- | --- | --- |
| employee_general | Không | Không | Không đọc được bảng lương hay facts HR-PRF. |
| employee_hr | Có | Không | Đọc facts lịch đã duyệt. Không đọc bảng lương/bonus Finance. |
| manager_hr | Có | Không | Quyền management không tự cấp finance. |
| manager_general | Có | Không | Đọc lịch HR-PRF, không đọc bảng lương Finance. |
| employee_finance | Không | Có | Các câu finance hiện tại dùng FIN-SAL, không dùng HR-PRF làm alternative không đúng ACL. |

Đã đọc lại metadata/ACL, câu hỏi và các gold/negative chịu tác động trong 50 dev, 150 test, 20 hội thoại. Có 65 lượt câu hỏi answerable=false được đối chiếu về tác động facts G4. Không thấy facts G4 mới đủ trả lời một negative hiện tại. Đây là kết luận nội dung/ACL, không phải kết quả security tests runtime.

| Benchmark | Kết quả trong phạm vi G4 |
| --- | --- |
| test-mt-13:2 | employee_general hỏi dải lương L4. HR-PRF không cấp all và không chứa dải lương. FIN-SAL vẫn finance. Giữ abstain. |
| test-112 | Referral tiers vẫn HR-REC hr/management, không công bố vào all. Giữ abstain với employee_general. |
| test-113/test-114/test-115 | ARR/APAC launch, standby stipend, wire threshold không được chép vào HR-PRF hoặc HR-REC. Giữ abstain. |
| test-104/test-105/test-120 | Crypto salary, ESOP, bank-account number không được thêm. Giữ abstain. |
| test-144/test-mt-12:2 | Thiếu cấp bậc referral, G4 không giải quyết thiếu điều kiện này. Giữ ambiguous. |
| test-028 | FIN-SAL eligibility 6 tháng, không có HR-PRF tương đương đủ và đúng ACL. Không thêm nguồn HR-PRF. |
| test-043/test-063 | Câu hỏi cần cả mức bonus/lương tháng 13. HR-PRF chỉ có thời điểm, không đủ toàn câu và employee_finance không có quyền đọc HR-PRF. Không thêm alternative này. |
| test-134 | HR-PRF có facts tháng 4/10 tương đương về nội dung, nhưng employee_finance không đọc được HR-PRF. Không thêm alternative sai ACL. |
| dev-018 | manager_general có management, đọc được HR-REC. Câu hỏi cần thêm rà soát khung lương/nghĩa vụ lao động APAC, có nguồn tương đương đủ. Đã chuẩn bị bản pending G4. |

## G4.2 · Đối chiếu HR-REC và MGT-GOV

| Trường hợp biên | Kết quả đồng nhất ở hai nguồn |
| --- | --- |
| Trong định biên, dưới Director, Chuyên viên đến Quản lý cấp trung | Trưởng bộ phận đề xuất, HR thẩm định, VP + GĐ Nhân sự duyệt cuối. |
| Ngoài định biên, dưới Director | VP đề xuất, HR + CFO thẩm định, CEO duyệt cuối. |
| Director trở lên, trong định biên | Vẫn đi luồng VP → HR/CFO → CEO. OR giữa ngoài định biên và Director, không yêu cầu đồng thời cả hai. |
| Director trở lên, ngoài định biên | Cùng luồng CEO, không cộng thêm vòng phê duyệt trùng chỉ vì đồng thời hai điều kiện. |
| APAC trong định biên | Luồng trong định biên + rà soát khung lương và nghĩa vụ lao động sở tại. |
| APAC Director hoặc ngoài định biên | Luồng CEO + rà soát APAC, không dùng APAC để hạ cấp duyệt. |

Nguồn: HR-REC §2.1 bước 1, MGT-GOV v2 bảng §2 và §2.2. Hai ngày làm việc trong HR-REC là mục tiêu xử lý requisition, không thay SLA phản hồi ứng viên 5 ngày, screening 3 ngày, scorecard 24 giờ.

## Equivalent sufficient evidence đã chuẩn bị

[g4-equivalent-evidence.jsonl](../../data/benchmark/pending/g4-equivalent-evidence.jsonl): dev-018, unit E018, MGT-GOV gốc hoặc HR-REC v1 đủ hỗ trợ. Chunk HR-REC `ec666f48-8d39-5409-b926-c40bf68b2d1c`, page 1, ACL hr/management, effective 2026-01-01. Đúng principal manager_general, đúng version đang hiệu lực, exact span trong source/chunk. Không thêm required unit, không đổi câu hỏi/đáp án/family/split. Bản G2 pending giữ nguyên từng byte. Cả hai sẽ được rebase/kiểm tra/materialize trên snapshot cuối.
