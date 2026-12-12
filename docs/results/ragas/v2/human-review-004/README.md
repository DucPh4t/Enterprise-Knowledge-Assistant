# Luna DEV v2 — CR/COV human confirmations, snapshot004

Ngày13/12/2026, ghi nhận đúng49 CR labels và22 COV confirmations do người dùng gửi trong chat. Không sửa điểm, không gọi API.140 quyết định trước được bảo toàn nguyên row (grade/reviewer/time/payload/hash); tổng211 mục DEVv2 đã được human xác nhận.37 Relevancy annotations tùy chọn vẫn trống. Đây không phải211 điểm TEST;210 TEST grades cũ không đổi.

- CR: **42 attributed=1**, **7 attributed=0**. Các ID0: B2-CR-009,015,022,028,041,043,045.
- COV: **22/22 complete=true**, xác nhận native statements bao phủ reference theo nội dung đã trình bày.
- Metadata reviewer là người dùng xác nhận trong chat; reviewed_at00:54:00(+07:00) là thời điểm ghi nhận xác nhận, không suy đoán thời điểm bắt đầu đọc.
- [Receipt với từng điểm](receipt.json), [annotation snapshot archive](confirmed-human-review.tar.gz), [manifest](manifest.json).

## Context Recall calibration đối chiếu human

Confusion matrix có hàng=human, cột=judge, thứ tự lớp0/1. Các mean metric không được thay bằng agreement.

| Cohort | Native claims | Confusion matrix | Agreement | Positive-F1 | Macro-F1 |
| --- | --- | --- | --- | --- | --- |
| Natural generation | 40 | [[2,0],[0,38]] | 1.0000 | 1.0000 | 1.0000 |
| Synthetic controls | 9 | [[5,0],[0,4]] | 1.0000 | 1.0000 | 1.0000 |
| Verdict calibration toàn bộ | 49 | [[7,0],[0,42]] | 1.0000 | 1.0000 | 1.0000 |

Đây là mức khớp giữa judge và các nhãn human trên49 claims đã chấm; không có nghĩa mọi câu đều đạt ContextRecall1.0. Native conditional mean của natural vẫn0.9444(18eligible cases), controls0.5000(4context-changing controls).26 metric cases noncomparable được giữ riêng, không đổi thành0. COV complete=true cho đủ22eligible cases.

ContextRecall hiện đủ numerical/annotation/coverage evidence để **human review calibration**, chưa tự ghi acceptance. Sample nhỏ, native extraction được user xác nhận trên các reference DEV cụ thể; không kết luận tổng quát hoá hoặc TEST performance.

## Các gate còn lại

| Metric | Trạng thái sau snapshot004 |
| --- | --- |
| Correctness | Numerical/pairwise evidence sufficient for human calibration review; không đổi từ báo cáo trước |
| Faithfulness | Numerical/pairwise evidence sufficient for human calibration review; không đổi từ báo cáo trước |
| Context Recall | Human claims/coverage đủ và agreement/F1 đạt tiêu chí đề xuất; chưa ghi accept |
| Context Precision | **Chưa đủ**: controls positive-F1=0.75<0.80; duplicate verdict conflict B2-CP-036 còn nguyên |
| Answer Relevancy | Diagnostic,37optional human R labels chưa chấm |

Trạng thái tổng thể: **PENDING_HUMAN_CALIBRATION**, `human_review_confirmed=false`. Xác nhận điểm CR/COV không phải nghiệm thu calibration tổng thể hoặc phê duyệt TEST/merge. CP không được sửa threshold, chọn bỏ occurrence, rerun chọn điểm tốt hoặc regrade human để ép PASS. Quyết định xử lý CP cần một bước riêng, giữ protocol/report hiện tại làm bằng chứng.

## Provenance và preservation

Tính lại offline bằng cùng `compare_dev`, canonical packet/source validation và protocol Luna `979cb26cf9984fe6a57242984bc43c6145b217507eaf5093420ce04c6f00032e`. Chỉ ContextRecall cùng coverage flags thay đổi; các metrics Correctness/Faithfulness/CP/AR được kiểm tra đồng nhất về nội dung với comparison trước. New annotations/source_roles/input_files được hash đầy đủ trong [comparison snapshot004](calibration_comparison.json).

Không overwrite original run comparison, blank post-review packets, raw observations/checkpoint/ledger hoặc bundleLuna đã bàn giao; snapshot004 chứa phiên bản comparison mới.79 historical artifacts, implementation bundle, human snapshots001–003,24DEV grades và210TEST grades đều kiểm tra hash không đổi. API quota vẫn tổng386requests gồm385Luna và1Hydrogen unknown held; không tiêu hao request mới. Không TEST, push hoặc merge.

[Summary machine-readable](summary.json). Đối chiếu tiếp theo tập trung vào CP gate còn mở; human rubric/CR/COV không cần chấm lại vì snapshot này.
