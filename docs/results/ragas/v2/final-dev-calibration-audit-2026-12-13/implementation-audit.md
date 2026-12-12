# Kiểm tra implementation, native Ragas và aggregation

## 1. Native Context Precision và adapter: PASS về số học

Đọc source cài thực tế của Ragas **0.4.4**, không dựa vào tài liệu `latest`. Namespace đang dùng là `ragas.metrics.collections.ContextPrecision` có reference. Các file, line numbers, package versions và SHA-256 được lưu ở [source-inventory.json](source-inventory.json).

Adapter gọi native với:

- `user_input = question`.
- `reference = frozen reference`, không phải generated answer.
- `retrieved_contexts = ordered actual supplied contexts`, không thêm gold evidence vào context được đánh giá.

Native gửi một prompt cho mỗi context, lấy `verdict ∈ {0,1}` rồi tính:

\[
AP = \frac{\sum_{i=1}^{K} v_i\,(\sum_{j=1}^{i}v_j)/i}{\sum_{i=1}^{K}v_i + 10^{-10}}.
\]

Đây là Average Precision trên các context được judge coi hữu ích; không phải `relevant/K`, cũng không phải Recall@K hay Evidence Coverage. Nếu mọi verdict bằng 0 thì native trả 0; epsilon giải thích những giá trị rất gần nhưng nhỏ hơn 1.

Audit đã:

1. Join đủ **385 raw HTTP responses** với đúng case/metric/event theo thứ tự runner; response JSON bằng native intermediate đã lưu, request hash khớp ledger.
2. Tái tạo chính xác **110 CP prompts** từ question/reference/context và installed prompt source.
3. Replay chỉ các verdict DEV đã lưu qua native `.ascore`, với network bị chặn, và tính AP bằng một công thức độc lập.
4. Tái tạo đúng **22/22 scalar**, sai số dưới `1e-12`. Không gọi API hoặc score TEST trong replay.

[Bảng đầy đủ 22 case](native-replay.md), [dữ liệu replay](native-DEV-replay22.json).

Không phát hiện lỗi arithmetic, dùng nhầm variant WithoutReference, dùng nhầm generated answer, sai thứ tự context, rơi mất Unicode/metadata hoặc binary coercion trong score path này. Validator kiểm tra exact integer 0/1 trước coercion; số intermediate bằng số contexts. Cả run có 0 invalid và 0 retry.

## 2. Vì sao false negative có thể làm AP cao hơn

Ở `R0:dev-001` và `R0:dev-010`:

- Judge: `[1,0,0,0,0]` → AP ≈ **1.0**.
- Human: `[1,0,0,0,1]` → AP ≈ **0.7**.

Judge bỏ sót context hữu ích ở cuối, làm mẫu số số lượng context hữu ích giảm. Điểm tăng theo đúng công thức native, không phải adapter tính sai. Đây là lý do phải calibration **verdicts**; native CP ≈ 1 không chứng minh cả bộ retrieval hoàn hảo.

| Cohort | Cases | Judge AP mean | Human-derived AP mean | AP MAE, descriptive |
|---|---:|---:|---:|---:|
| Natural | 18 | 0.884259259 | 0.846296296 | 0.056481481 |
| Context controls | 4 | 0.141666667 | 0.200694444 | 0.059027778 |

Không có threshold AP-MAE được khóa; không thêm threshold mới cho bảng descriptive này. Điểm chất lượng natural/control không được gộp.

## 3. Duplicate items và weighting

Native AP mean là macro-average theo case: 18 natural cases, 4 context controls, mỗi case một trọng số trong cohort tương ứng. Twenty answer-only controls không chạy lại CP/CR vì context giữ nguyên từ parent; đây là eligibility đã khóa.

Calibration binary verdict dùng `precision_key = hash(question, reference, full context, principal, as_of)`. Full context chứa metadata và `[S#]`; rank/case ID không nằm trong key. Đây là key tương ứng input usefulness, không phải key cho cả ordered list.

| Phạm vi | Occurrences | Unique keys | Conflict keys | Keys trong confusion matrix |
|---|---:|---:|---:|---:|
| Natural | 90 | 80 | 0 | 80 |
| Controls | 20 | 20 | 0 | 20 |
| Pooled | 110 | 90 | 1 | 89 |

Có 10 keys trùng giữa hai cohorts. Trong raw requests có 18 nhóm payload được gọi lặp: 16 nhóm hai lần và 2 nhóm ba lần, tổng 20 calls lặp; 1/18 nhóm có verdict conflict. Đây là duplicate observations có sẵn, không phải một stability experiment được predeclare.

Helper không lấy majority vote hoặc chọn verdict tốt hơn. Nó giữ `unique_context_comparisons=90`, ghi một conflict, bỏ key đó khỏi numeric confusion để không ép nó thành một verdict, và **chặn readiness**. Vì việc bỏ key làm denominator còn 89, audit cũng báo đầy đủ occurrence-weighted statistics trên cả 110 observations. Không trình bày con số 89 như toàn bộ dữ liệu hoặc dùng nó che conflict.

Nếu bỏ `[S#]` sau khi đã thấy kết quả, chỉ còn 75 semantic keys, 2 conflicts; bỏ cả hai conflicts tạo n=73 và F1=0.9375. Con số cao hơn này một phần đến từ loại những trường hợp khó. Nó chỉ là sensitivity diagnostic, **không được chọn làm aggregation chính thức sau kết quả**. Muốn đổi key phải predeclare cho một thí nghiệm mới và vẫn báo conflicts.

## 4. I-01 — cohort gate không được truyền đầy đủ lên top-level

`compare_dev()` tính threshold cho từng cohort của mỗi metric. Tuy nhiên, chỉ Correctness/Faithfulness được AND các cohort gates vào `overall.evidence_sufficient_for_human_review`. CP/CR top-level hiện dùng pooled unique-key statistics.

Vì vậy:

- Controls CP F1=0.75 thật sự FAIL trong cohort summary.
- Nó **không trực tiếp** là nguyên nhân làm top-level CP false trong code hiện tại.
- Nguyên nhân trực tiếp hiện tại là conflict `B2-CP-036` vi phạm yêu cầu không có conflict.

Những báo cáo trước gọi cả hai là global blockers là một diễn giải bảo thủ, chưa mô tả chính xác propagation trong helper. `CRITERIA` ghi các ngưỡng nhưng không mã hóa rõ ngưỡng phải đạt trên từng cohort hay chỉ pooled.

Nếu yêu cầu từng cohort phải PASS là ý định protocol, đây là khoảng trống implementation/gate cần quy định rõ và bổ sung tests. Nếu chỉ pooled là normative, controls vẫn phải được báo là diagnostic FAIL và CP vẫn FAIL vì conflict. **Không cách diễn giải nào làm current CP đạt calibration.** Audit không sửa code hoặc scope của gate sau kết quả.

## 5. I-02 — gate nghiệm thu từng metric chưa được triển khai

Research protocol cho phép kết luận riêng từng metric. Nhưng implementation hiện tại:

- `compare_dev` yêu cầu cả bốn non-Relevancy metrics đủ evidence để đạt global readiness.
- `verify_calibration` yêu cầu global readiness và một quyết định human gắn hash report.
- CLI v2 chưa có TEST mode.

Do đó, không thể chỉ sửa JSON CP thành `UNRELIABLE`, bỏ CP khỏi danh sách, dùng một cờ hoặc dùng legacy v1 runner để mở TEST. Cần **selection addendum được duyệt**, per-metric evidence validator và TEST runner có các tests tương ứng. Đây là prerequisite trong TEST plan, không phải thay đổi đã áp dụng.

## 6. I-03 — provenance của `top_p`

Raw requests ghi `top_p=0.1`, đúng default của `InstructorModelArgs` trong Ragas đã pin. Top-level protocol không liệt kê riêng field này, nhưng actual payload và package/lock provenance có lưu nó. Cả hai CP-036 requests đều có cùng field. Future TEST protocol phải ghi tường minh và kiểm tra equivalence với DEV; audit không đổi giá trị.

## 7. Phân loại nguyên nhân

| Loại | Kết luận có bằng chứng |
|---|---|
| Lỗi implementation số học | Không thấy; 22 native scores tái tạo đúng |
| Khoảng trống acceptance/aggregation contract | I-01 cohort propagation chưa rõ; I-02 partial acceptance chưa hỗ trợ; chặn triển khai TEST thiếu contract |
| Annotation sai chắc chắn | Chưa xác định; không sửa label nào |
| Annotation boundary | CP-035/039 chỉ hỗ trợ mảnh reference về job/time/error mapping, không trực tiếp nêu checksum/triage; cần giữ uncertainty thay vì tự relabel |
| Hạn chế prompt | Native instruction không nói rõ “hữu ích một phần vẫn là 1”; reasoning nhiều lần đòi chứng minh full reference |
| Hạn chế đọc evidence | CP-014 và observation 0 của CP-036 nói Max100 vắng mặt, dù heading có `Max 100` |
| Judge/service inconsistency | Cùng full recorded JSON payload, prompt/config và model identity nhưng CP-036 trả 1 rồi 0; không thể quy lỗi cho rank |
| Upstream chưa biết | Không có bằng chứng để xác định seed bị bỏ qua, hidden routing/cache, model revision hoặc nondeterminism nội bộ là cơ chế cụ thể |

Không thay chunking, ingestion, ranking, labels, reference, prompt hoặc threshold. Những fragments và bảng flatten là actual frozen inputs; chỉ được phân tích ở audit này.
