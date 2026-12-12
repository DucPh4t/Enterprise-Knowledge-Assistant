# DEV v2 — Luna execution complete, calibration pending

Ngày13/12/2026. Judge request `cx/gpt-6-luna`, returned identity `gpt-6-luna`, qua CodexOAuth trong9Router. Người dùng đã duyệt riêng destination này. Luna giữ cùng vai trò secondary judge/rubric; không được ghi thành Gemini hoặc kế thừa calibration v1.

## Execution và quota

- Reuse24 natural DEV outputs và24 synthetic controls riêng, không sinh câu trả lời DeepSeek mới. Năm metric adapters Ragas0.4.4; AnswerAccuracy không chạy.
- **385 requests, toàn bộ HTTP200;240 metric items gồm174 valid và66 noncomparable;0 invalid,0 retry,0 pending operation.** Noncomparable do eligibility, không biến thành quality0.
- Luna: **2,606,753 input units /41,998 conservative reported output units**. Input units là max(payload bytes,reported prompt tokens); output tính cả reasoning được báo riêng. Đây không phải tỷ lệ quota OAuth hoặc hóa đơn USD.
- Cộng cả requestHydrogen cũ còn unknown_usage/reservation: **386/770 requests;2,609,743/6,700,000 input;44,046/1,576,960 output units**. ScopeHydrogen vẫn blocked và hash-identical, không xoá/reset/relabel unknown. Luna dùng phầncap còn lại769/6,697,010/1,574,912.
- Không paidfallback, remote embedding API, TEST scoring, retrieval tuning hoặc merge. Runtime exact route/response-model và local OAuth connection preflight là attestation; không phải bằng chứng độc lập về upstream weights/hành vi gateway vô hình. Không suy ra phần trăm Codex quota từ quan sát6%/105requests trên Antigravity.
- Clean code commit `1eeabd8af2fda27c382dd40293ac9e5ef758bb32`, `git_dirty=false`. Protocol `979cb26cf9984fe6a57242984bc43c6145b217507eaf5093420ce04c6f00032e`. Protocol/results file timestamps tương ứng00:18:36→00:39:51(+07:00), khoảng21phút16giây; đây là timestamp proxies cho thời gian chạy.
- Real cached BGE-M3 offline smoke trước API đã PASS, runtime identity preflight khớp; evaluator dùng existing model-service, không tải/load weights trùng hoặc sửa Milvus/index. [Code review](independent-review.md), [58 offline tests](offline-tests.log), [lint](lint.log).

## Conditional metric means — hai cohorts riêng

Các mean dưới đây chỉ tính valid eligible items; không phải tỷ lệ answer accuracy. Correctness là C/2. Không pool controls vào điểm chất lượng tự nhiên.

| Metric | Natural24: valid / noncomparable; mean | Controls24: valid / noncomparable; mean |
| --- | --- | --- |
| Faithfulness | 17 /7; **0.9916** | 24 /0; **0.6704** |
| Answer Relevancy | 17 /7; **0.8154** | 24 /0; **0.7142** |
| Context Precision | 18 /6; **0.8843** | 4 /20; **0.1417** |
| Context Recall | 18 /6; **0.9444** | 4 /20; **0.5000** |
| Rubric Correctness | 24 /0; **0.9583** | 24 /0; **0.5833** |

Context controls chỉ chạy CP/CR cho4 trường hợp đổi context (reverse order/support removed);20 answer-only controls không tạo context đánh giá trùng parent. Controls thấp không phải kết luận hệ thống kém: cohort này cố ý chứa partial/wrong/hallucinated/off-topic/context-removal.

## Đối chiếu human và calibration gates

Các ngưỡng là protocol đã được duyệt trong rubric, không phải sửa SPEC. Technical validity không đồng nghĩa calibrated. Tất cả human scores/decisions được giữ nguyên.

| Metric | Natural comparison | Control comparison | Kết luận hiện tại |
| --- | --- | --- | --- |
| Correctness | n24; MAE0; exact agreement100% | n24; MAE0.0625; exact agreement87.5%; macro-F1 **0.8677** | Đủ bằng chứng numerical/pairwise để human review theo protocol; chưa ghi accept |
| Faithfulness | n17; MAE **0.0084**; agreement trong0.25=100% | n24; MAE **0.1093**; agreement trong0.25=83.33% | Đủ bằng chứng numerical/pairwise để human review theo protocol; chưa ghi accept |
| Context Precision | n80 unique contexts; agreement93.75%; positive-F1 **0.8837**, macro-F1 **0.9205** | n20; agreement90%; positive-F1 **0.7500**, macro-F1 **0.8438** | **Chưa đạt**: controls positive-F1<0.80 và một duplicate-prediction conflict |
| Context Recall | 18 valid scalar results; chưa có human native-claim labels | 4 valid scalar results; chưa có human native-claim labels | Chờ49 CR verdicts và22 COV confirmations; chưa có calibrated confusion/F1 |
| Answer Relevancy | Không dùng C/F như relevance labels |37 optional REL annotations vẫn trống | Diagnostic; không nâng thành acceptance metric |

Natural correctness không có human classC1, nên macro-F1 tính trên cả3 lớp không dùng để tuyên bố phân biệt đủ ba mức; synthetic controls có đủ0/1/2. Natural faithfulness chỉ có classF2 trong17 answered cases; controls cung cấp thêm lớp sai/partial. Sample nhỏ và verification DEV đã được quan sát từ pilot; không tuyên bố judge tổng quát hoá đã được chứng minh.

Pairwise theo nhãn human thực: Correctness partial omission6/6 strict drops, wrong numeric5/6 strict drops (1tie); Faithfulness hallucinated addition6/6 và support removal2/2 strict drops. Không đổi điểm human để làm đẹp agreement.

**CP conflict:** `B2-CP-036` cùng question/reference/context nhận verdict1 ở `R3:dev-010` và verdict0 ở `CTRL-023`. Dù temperature0/seed42, hai lần quan sát không nhất quán. Giữ nguyên cả hai kết quả, không majority vote, không rerun/chọn lần tốt hơn. Merged context confusion chỉ dùng89 non-conflicting keys trong90 unique keys;110 occurrences đã có human labels. Không dùng merged result để che control-F1 gate fail. [Conflict evidence](context_precision_conflicts.json), [full comparison](calibration_comparison.json).

Trạng thái chính thức vẫn **PENDING_HUMAN_CALIBRATION**, `human_review_confirmed=false`. CR/COV chưa chấm; CP còn gate fail. Không tự động mở TEST ngay cả khi C/F khớp tốt.

## Handoff Human Review

Để chấm blind, chỉ mở Markdown packets; **không mở key.json, traces, results hoặc comparison_rows trước khi chấm**. Các packet có question/reference, actual supplied context và native statements; model verdict/reason bị ẩn.

- [49 native claim verdicts CR](../../../../../runs/phase7_ragas_v2/luna_post_review_001/recall_verdict.md): chấm `B2-CR-xxx: attributed=0/1` — claim có được actual supplied context hỗ trợ hay không.
- [22 native claim-coverage checks COV](../../../../../runs/phase7_ragas_v2/luna_post_review_001/reference_coverage.md): chấm `B2-COV-xxx: complete=true/false` — danh sách native statements có bao phủ mọi fact/điều kiện trọng yếu của reference không. REF confirmation trước đó không thay COV vì native extraction chỉ xuất hiện sau judge.
-37 Relevancy annotations vẫn tùy chọn. Không chạy API để chấm/thay human.

Tất cả71 mục CR/COV mới có grade/reviewer/time=null và human_confirmed=false. Snapshot post-review đã bảo toàn đủ140 human confirmations trước, không ghi accept mới. Corpus/benchmark frozen,24DEV grades,210TEST grades và v1 đều hash-identical. [Execution summary](execution-summary.json), [archive/manifest](artifacts-manifest.json). Chưa push hoặc merge.

Bước tiếp theo: human chấm CR/COV; tổng hợp offline để xem CR calibration. CP conflict/F1 không đạt phải được ghi nhận và quyết định riêng; không tự đổi protocol, threshold, reference hoặc rerun để ép gate PASS. TEST và merge vẫn cần phê duyệt riêng.
