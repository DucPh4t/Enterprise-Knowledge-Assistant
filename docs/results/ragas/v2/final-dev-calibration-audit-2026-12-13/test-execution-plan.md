# TEST execution plan — đề xuất, chưa được duyệt chạy

Judge chính thức duy nhất: **`cx/gpt-6-luna`**, qua **Codex OAuth trong 9Router**. Response identity allowlist giữ `cx/gpt-6-luna` / `gpt-6-luna`; không fallback Gemini, DeepSeek hoặc provider trả phí. Không gọi API hoặc chạy TEST trong việc chuẩn bị kế hoạch này.

## 1. Danh sách metrics đề xuất

| Metric | Vai trò đề xuất | Căn cứ DEV | TEST execution |
|---|---|---|---|
| Rubric Correctness | Official secondary metric | Numerical/class/pairwise gates PASS | Chỉ chạy sau human acceptance + selection addendum + quota riêng |
| Faithfulness | Official secondary metric | MAE/agreement/class/pairwise gates PASS | Như trên |
| Context Recall | Official secondary metric | Human verdict F1/agreement/macro-F1=1; COV22/22 | Như trên |
| Context Precision | UNRELIABLE về calibration, loại khỏi official TEST | Controls F1=0.75 và exact-payload conflict | **NOT_RUN**, giữ đầy đủ lý do; không chấm TEST để chọn lại |
| Answer Relevancy | Diagnostic, chưa calibrated | Không có human R labels; không dùng C/F thay R | Mặc định không chạy; chỉ thêm diagnostic bằng phê duyệt riêng |
| Answer Accuracy / FactualCorrectness v1 | Ngoài experiment này | Không thuộc ba metrics được đề xuất | Không chạy |

Human rubric cũ vẫn là primary evaluation. Các chỉ số retrieval/Evidence Coverage theo SPEC đã có không bị thay bằng Ragas. Ragas multi-turn không nằm trong plan ST này;90 human multi-turn grades cũ không đổi.

## 2. Contract/protocol phải hoàn thiện trước API

SPEC không bắt buộc một bundle năm Ragas metrics. P7.04, A07-9 và §12.2 cho phép secondary calibrated hoặc NOT_RUN/UNRELIABLE có lý do; research protocol §Decision cũng cho phép đánh giá từng metric. Không cần sửa SPEC để loại một optional metric không calibrated.

Tuy nhiên **code hiện tại không hỗ trợ nghiệm thu subset**: global validator đòi cả bốn non-AR metrics ready; runner không có TEST mode. Không được bypass bằng cách sửa source report, bỏ CP từ JSON hoặc dùng legacy v1 runner.

Sau khi người dùng review audit, cần một **selection addendum mới, được ký xác nhận**, không overwrite protocol DEV v2:

1. Gắn hash Final Audit, snapshot004, raw DEV results/traces, annotations và metric configuration đã chạy.
2. Xác nhận từng metric C/F/CR; CP bị loại vì calibration/stability, technical invalid rate vẫn0. AR chỉ diagnostic.
3. Giữ nguyên ngưỡng, prompt/rubric native, model và settings. Khóa rõ gate scope: từng cohort phải đạt hay pooled; báo cả hai và không được làm current CP PASS bằng scope mới.
4. Khóa chính xác official TEST whitelist `{faithfulness, context_recall, correctness}` và các lý do NOT_RUN cho CP/AR.
5. Ghi tường minh `temperature=0`, `top_p=0.1`, `seed=42`, `max_tokens=2048`, Ragas0.4.4/OpenAI3.68.0/Instructor1.18.0 và native/prompt/factory hashes.

Không thay metric prompts sau DEV. Nếu selection/validator code làm global code hash khác, tạo TEST protocol hash mới liên kết đến DEV evidence; cần kiểm tra **metric-level equivalence** thay vì sửa `code_commit`/hash cũ hoặc giả vờ DEV đã chạy bằng code mới. Dự kiến chỉ selection/acceptance layer khác; đầu vào và request template của từng metric đã calibrated phải giống DEV. Nếu actual metric semantics/settings đổi, cần DEV calibration mới trước TEST.

Phần implementation này là **prerequisite được đề xuất**, chưa triển khai trong audit. [Decision draft](calibration-decision.proposed.json) có `approved=false`, reviewer/time null; không phải API approval.

## 3. Frozen scope và eligibility

Tái sử dụng **120 single-turn outputs đã có:60R0 +60R3**, từ cùng60-query frozen generation subset. Không sinh output mới, không thay reference, context order, retrieval configuration hoặc old human grades.

| Eligibility | R0 | R3 | Tổng |
|---|---:|---:|---:|
| Planned outputs | 60 | 60 | 120 |
| Answered positives | 37 | 39 | 76 |
| Correct abstentions | 16 | 16 | 32 |
| Incorrect abstentions | 7 | 5 | 12 |
| Infrastructure failures trong captures hiện có | 0 | 0 | 0 |
| Positive questions cho Context Recall, kể cả incorrect abstention | 44 | 44 | 88 |

| Official metric | Planned mỗi mode | Eligible R0/R3 | Noncomparable tổng | Initial calls |
|---|---:|---:|---:|---:|
| Faithfulness | 60 | 37 /39 | 44 | 76×2=**152** |
| Context Recall | 60 | 44 /44 | 32 | **88** |
| Correctness | 60 | 60 /60 | 0 | **120** |

Faithfulness chỉ đánh factual claims của answered positive cases. Correct abstentions là noncomparable, không phải1; incorrect abstentions cũng không có answer claims để chấm F native nhưng vẫn giữ trong planned denominator và Correctness phải0. CR chấm tất cả positives88, gồm12 incorrect abstentions. Correctness xử lý đúng abstention policy cho cả120; không gửi reference/evidence mật cho một principal không được phép.

Ba official metrics tạo360planned metric items,284eligible và76noncomparable;360provider calls ban đầu là số tình cờ bằng planned items, vì mỗi Faithfulness case cần hai calls. TEST expected-policy variants vẫn là bốn variants đã có trong DEV rubrics: answer,answer_current_version,abstain,abstain_ambiguous; không có variant rubric mới phải tự suy rộng.

Loader TEST phải validate capture/frozen locks, current authorized version/as-of và principal cho actual context lẫn evaluator-only reference evidence; hydrate title/effective date/source hash giống DEV. Không dùng full document nếu không phải captured input. Integrity/ACL/version mismatch phải dừng toàn run, không loại query để làm đẹp điểm.

Nếu có infrastructure failure khi nạp/capture thì báo riêng, không đổi thành correct abstention; không âm thầm giảm plannedN. Trong captures đang quote chưa có ca như vậy.

## 4. Requests, quota và chi phí đề xuất

Đây là **cost-only serialization**, không chạy `.ascore` trên TEST. Request envelopes dùng schema và params đã ghi thực tế ở Luna DEV; evaluator reference evidence được hydrate metadata như DEV. Human TEST grades không được dùng chọn metric/config hoặc sửa rubric.

### Gói khuyến nghị: chỉ ba official metrics

| Metric | Initial requests | Maximum với một whole-metric retry | Serialized input units, initial estimate | Output reservation upper |
|---|---:|---:|---:|---:|
| Faithfulness | 152 | 304 | 1,070,592 | 622,592 |
| Context Recall | 88 | 176 | 1,207,915 | 360,448 |
| Correctness | 120 | 240 | 1,576,762 | 491,520 |
| **Tổng** | **360** | **720** | **3,855,269** | **1,474,560** |

**Đề xuất cap TEST riêng:** **720 requests /8,900,000 input-reservation units /1,474,560 output units**. Input cap = estimated serialized input ×2attempts ×1.15, làm tròn lên100.000. Đây là cap đề xuất mới, chưa được phê duyệt, không dùng phần quota DEV còn thừa để chạy TEST.

Khoảng heuristic native prompt tokens ban đầu khoảng **0.767–1.533M**, chưa coi là tokenizer hay usage dự đoán chính xác. Input units đo max(serialized payload UTF-8 bytes, reported prompt tokens), nên không đồng nhất cột này với tokens hoặc OAuth credits.

Faithfulness NLI estimation dùng captured answer như placeholder cho decomposition; claims thực có thể dài/ngắn khác. Schema/envelope đã tính theo actual Luna template; upstream reasoning/tokenization/usage vẫn có thể khác. Nếu actual payload/reservation chạm cap thì dừng, không tự tăng cap. Nếu reported usage vượt reservation thì ghi đủ và chặn dispatch tiếp theo; không cam kết third-party billing cứng bằng local reservation.

### Nếu người dùng muốn thêm AR diagnostic riêng

AR có76eligible outputs,228initial calls /456maximum,304local embedding texts ban đầu. Gói ba official +AR diagnostic: **588initial /1,176maximum requests**, cap đề xuất **10,600,000input units /2,408,448output units**. AR vẫn không phải calibrated official metric; C/F không được dùng thay human R labels.

CP không chạy trong cả hai gói. Cost inventory CP nếu chạy đủ sẽ có429calls ban đầu/858maximum; số này được lưu chỉ để reconciliation với quote năm metrics trước đây, không phải đề xuất chạy CP trên TEST.

Không có generation DeepSeek mới hoặc remote embedding API. AR nếu được duyệt sẽ dùng BGE-M3/model-service hiện có, không tải model trùng hoặc sửa index. Không có quy đổi đáng tin từ Codex OAuth quota sang USD/credits; `usd_cost=null`, không mua thêm credits, không paid fallback.

DEV rollup vẫn386requests/2,609,743input/44,046output, gồm Hydrogen unknown hold. TEST cần scope/approval riêng và một project-level accounting rollup giữ toàn bộ các ledger cũ. Không reset, xoá hoặc relabel unknown usage.

[Dự toán machine-readable, per-mode eligibility và source hashes](test-quota.proposed.json).

## 5. Checkpoint/resume và budget contract cần kiểm thử

- Test approval phải có kind=`test`, model/route và whitelist đúng, source/config hashes, caps, reviewer/time, explicit egress consent. Approval DEV hoặc proposed decision không được mở TEST.
- Persist scope ledger và request reservation **trước dispatch**; SDK/Instructor retries0; tối đa một retry toàn metric cho lỗi parse/schema/NaN khi usage đã biết. Không để native internal retry vượt guard.
- Atomic checkpoint theo `(sample_id,metric,source/config hash)` và journal theo subcall/attempt. Completed valid/invalid/noncomparable results không gọi lại; successful prefix trong cùng attempt không bị dispatch trùng sau resume.
- Persist failed-attempt count, pending-call marker, quota kể cả exception/cancel. Unknown usage, identity mismatch, redirect, route/quota error phải dừng; không resume trước audit/reconciliation có bằng chứng.
- Exclusive locks scope/run; không song song hai process làm nhân đôi quota. New run ID không reset authorization; đổi metric/config/prompt/model hash phải bị reject như changed experiment.
- Input/output/request caps và accounting original unknown reservation luôn giữ nguyên trong lineage. Không giả response thiếu usage bằng0.
- TEST runner chỉ accept frozen120outputs và đúng whitelist; CP bất ngờ xuất hiện trong plan hoặc request phải bị chặn trước provider client. Model khác `cx/gpt-6-luna` không được dùng như official judge.

Các unit/mock tests này là yêu cầu trước API, không phải implementation đã xong trong audit. Không dùng mocked scores như bằng chứng TEST performance.

## 6. Acceptance gates và thứ tự thực hiện

| Gate | Điều kiện | Trạng thái hiện tại |
|---|---|---|
| T0 | Human review Final Audit và quyết định riêng C/F/CR, CP/AR exclusions | PENDING |
| T1 | Selection addendum được xác nhận; thresholds không đổi; metric-level fingerprints/equivalence khóa | PENDING |
| T2 | Per-metric acceptance validator + TEST-only runner, mock/regression tests và independent review | CHƯA TRIỂN KHAI trong audit |
| T3 | Locks120outputs, corpus/benchmark, source/version/ACL, raw capture/human grades xác minh hash | Có cost-only inventory; phải revalidate trước chạy |
| T4 | Explicit Codex OAuth TEST API/quota approval riêng | CHƯA ĐƯỢC DUYỆT |
| T5 | Actual run đúng judge/whitelist, cap, checkpoint, provenance; tối đa một retry | NOT_RUN |
| T6 | Mỗi metric report planned/eligible/completed/valid/invalid/noncomparable; invalid>10% sau retry →UNRELIABLE, không NaN→0 | Chưa có TEST results |
| T7 | Report C/F disagreement với human TEST cũ nơi comparable; CR không giả có human claim labels từ F/C | Chưa chạy |
| T8 | Export immutable raw artifacts, human review báo cáo; không tuning/đổi metric sau khi thấy TEST | Chưa chạy |

Sau TEST, kết quả xấu phải được báo nguyên trạng. Không dùng TEST để đổi prompt, threshold, reference, chọn bỏ câu hỏi hoặc đổi judge. Nếu muốn nghiên cứu cải tiến, tạo experiment mới và calibration DEV phù hợp; không retroactively thay kết quả TEST đã khóa. Primary210human grades và main release gates không bị tự động nghiệm thu lại hoặc thay thế.

Nếu báo so sánh R0/R3, giữ planned denominator60mỗi mode và báo riêng paired-eligible/paired-validN. Paired percentile bootstrap theo fact_family clusters,1000resamples/seed42/95%CI theo SPEC; khi mẫu cluster nhỏ chỉ diễn giải descriptive. Không dùng giao các câu có điểm đẹp làm paired subset, và không coi context occurrences/claims cùng query là các mẫu độc lập.

Không có API command để copy-paste chạy ngay trong kế hoạch này. Hiện giữ nguyên **no API /no TEST /no merge /no cleanup**.
