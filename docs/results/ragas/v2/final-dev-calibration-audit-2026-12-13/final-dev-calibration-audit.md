# Final DEV Calibration Audit — Luna, 13/12/2026

**Kết luận đề xuất:** Correctness, Faithfulness và Context Recall đạt các điều kiện numerical/annotation của DEV để người dùng nghiệm thu từng metric. **Context Precision FAIL calibration/stability**; nên đánh dấu `UNRELIABLE_FOR_OFFICIAL_TEST` và `NOT_RUN` trên TEST. Answer Relevancy giữ diagnostic. **Chưa nghiệm thu metric hoặc mở TEST trong audit này.**

Không hạ ngưỡng0.80, không rerun judge, không sửa benchmark/reference/generation/annotations/traces. Judge chính thức duy nhất là **`cx/gpt-6-luna`**. Không API, TEST evaluation, merge hoặc cleanup.

## 1. Scope, nguồn và bằng chứng audit

- Natural DEV:24 outputs từ12 frozen queries ×R0/R3; controls:24 synthetic cases riêng. Không gộp controls vào điểm chất lượng natural.
- Live run đã hoàn tất trước audit:385requests HTTP200,240 metric items =174valid +66noncomparable,0invalid/0retry. Captured model `cx/gpt-6-luna` → returned `gpt-6-luna`; clean execution commit `1eeabd8`, `git_dirty=false`.
- Protocol hash: `979cb26cf9984fe6a57242984bc43c6145b217507eaf5093420ce04c6f00032e`.
- Actual config: temperature0, top_p0.1, seed42, max_tokens2048; SDK/Instructor retries0, tối đa1whole-metric retry. Ragas0.4.4/OpenAI3.68.0/Instructor1.18.0. `top_p` hiện nằm trong raw payload và pinned dependency default, chưa là field riêng ở top-level protocol.
- Required human confirmations:211 =4rubric +24control C/F +90CP +22REF +49CR +22COV.37optional R annotations không được tự điền từ câu “annotations đã hoàn thành”; chúng vẫn diagnostic/ungraded theo scope đã thống nhất.
- Annotation source có AI hỗ trợ soạn rubric/controls; điểm và xác nhận thực sự do người dùng gửi. Một human rater; không có inter-rater reliability claim.
- Source comparison snapshot004 được tính lại và khớp toàn bộ metrics/cohorts/pairs/strata/coverage flags.385responses bind đủ với native events và ledger;110CPprompts tái tạo chính xác;22CPscalars replay native và công thức độc lập đều khớp trong1e-12.
- Snapshot human, frozen files, raw DEV run, quota/unknown hold và các bundle lịch sử được hash bảo vệ. [Protected inputs](protected-inputs.json), [audit checks](audit-checks.json), [source inventory](source-inventory.json). Source code/runtime pipeline không sửa.

Audit chỉ dùng installed pinned source và repository SPEC/protocol, không tra mạng. TEST outputs chỉ được serialize để **đếm workload/độ dài prompt**, không `.ascore`, không lấy TEST scores chọn config.

## 2. Toàn bộ kết quả và numerical gates

**PASS dưới đây là numerical evidence, không thay cho human acceptance.** Mọi ngưỡng giữ nguyên từ criteria đã có trong rubric; native means và calibration statistics là hai đại lượng khác nhau. [Tất cả67gate checks](calibration-gates.md), [CSV](gates.csv), [machine-readable gates](gates.json), [comparison snapshot](calibration-source-snapshot.json).

### 2.1 Eligibility, validity và conditional mean

Mỗi metric có48planned cases. Không NaN→0, không coi wrong refusal là correct abstention. Natural có17answered positives,1incorrect abstention và6correct abstentions; controls24 đều là synthetic answered cases.

| Metric | Natural valid /noncomparable; mean | Controls valid /noncomparable; mean | Invalid /eligible | Technical gate≤10% |
|---|---|---|---|---|
| Correctness (C/2) | 24/0;0.958333333 | 24/0;0.583333333 | 0/48=0% | PASS |
| Faithfulness | 17/7;0.991596639 | 24/0;0.670436508 | 0/41=0% | PASS |
| Context Recall | 18/6;0.944444444 | 4/20;0.500000000 | 0/22=0% | PASS |
| Context Precision | 18/6;0.884259259 | 4/20;0.141666667 | 0/22=0% | PASS |
| Answer Relevancy | 17/7;0.815423522 | 24/0;0.714223667 | 0/41=0% | PASS |

CP/CR chỉ chạy4context-changing controls;20answer-only controls không tạo thêm các đánh giá context trùng parent. Bảy natural F/AR noncomparables gồm6correct abstentions và1incorrect abstention; incorrect abstention vẫn được giữ C0 và có CP/CR nếu reference positive. Reliability toàn bộ về transport/schema: **TECHNICALLY_VALID**, không có metric lỗi parse hoặc invalid để áp dụng technical>10% rule.

### 2.2 Correctness: PASS numerical/class/discrimination gates

Confusion matrix có hàng human, cột judge, lớp0/1/2. Normalized MAE so sánh C/2.

| Scope | n | MAE, yêu cầu≤0.25 | Exact agreement | Macro-F1 | Gate |
|---|---:|---:|---:|---:|---|
| Natural | 24 | **0.000000000 PASS** | 1.000000000 | 0.666666667* | PASS các gate áp dụng |
| Controls | 24 | **0.062500000 PASS** | 0.875000000 | **0.867724868≥0.70 PASS** | PASS |
| Pooled calibration, không phải pooled quality | 48 | **0.031250000 PASS** | 0.937500000 | 0.914814815 | Diagnostic tổng hợp |

Natural matrix `[[1,0,0],[0,0,0],[0,0,23]]`; controls `[[3,1,0],[0,12,1],[0,1,6]]`; pooled `[[4,1,0],[0,12,1],[0,1,29]]`.

\* Natural chỉ có human C0/C2 nên macro-F1 ba lớp bị ảnh hưởng lớpC1 vắng mặt; không dùng nó làm FAIL hoặc claim phân biệt đủ ba mức. Controls có đủ0/1/2, phân bố4/13/7: **PASS class coverage**. Control per-class F1 = `[0.857142857,0.888888889,0.857142857]`.

Paired gates dựa trên human-label strict drops: partial omission **6/6≥5 PASS**; wrong numeric **5/6≥5 PASS** (1tie,0inversions). Off-topic2/2 và human-confirmed hallucinated-addition3/3 giảm là diagnostics thêm, không đổi expected labels hoặc đòi giảm ở cặp human không xác nhận.

### 2.3 Faithfulness: PASS MAE/agreement/class/discrimination gates

| Scope | n | MAE≤0.25 | Agreement trong sai số0.25, yêu cầu≥0.80 | Gate |
|---|---:|---:|---:|---|
| Natural | 17 | **0.008403361 PASS** | **1.000000000 PASS** | PASS |
| Controls | 24 | **0.109325397 PASS** | **0.833333333 PASS** | PASS |
| Pooled calibration | 41 | 0.067479675 | 0.902439024 | Diagnostic tổng hợp |

Controls có F0/F1/F2, bao gồm0và2: **PASS**. Natural answered cases đều humanF2; controls là bằng chứng bổ sung phân biệt partial/unsupported, không được gọi natural-only MAE thấp là đủ calibration.

Exact numeric agreement, **không phải frozen acceptance gate**, là16/17=0.941176471natural,12/24=0.500000000controls,28/41=0.682926829pooled. Native F là tỷ lệ claims được hỗ trợ, còn humanF1 được map thành0.5, nên không thể gọi hai thước đo tương đương từng giá trị. Control judge mean0.670436508 cao hơn human normalized mean0.583333333; đây là giới hạn cần nêu khi nghiệm thu, dù MAE và agreement trong0.25 đã đạt ngưỡng khóa. [Diagnostic chi tiết](faithfulness-exact-agreement.diagnostic.json).

Paired gates: hallucinated addition **6/6≥5 PASS**; context support removed **2/2=2 PASS**. Additional checks: off-topic2/2, wrong-numeric6/6 strict drops, không inversions. Supported omissions không bắt buộc F giảm nếu còn grounded.

### 2.4 Context Recall: PASS verdict/coverage gates

| Scope | Claims | Human0 /1 | TN /FP /FN /TP | Agreement≥0.80 | Positive-F1≥0.80 | Macro-F1≥0.80 |
|---|---:|---|---|---:|---:|---:|
| Natural | 40 | 2/38 | 2/0/0/38 | 1.000000000 PASS | 1.000000000 PASS | 1.000000000 PASS |
| Controls | 9 | 5/4 | 5/0/0/4 | 1.000000000 PASS | 1.000000000 PASS | 1.000000000 PASS |
| Pooled verdicts | 49 | 7/42 | 7/0/0/42 | 1.000000000 PASS | 1.000000000 PASS | 1.000000000 PASS |

Precision/recall cũng1.0 ở cả ba scopes.49/49claims annotated, đủ hai lớp ở mỗi cohort: **PASS**.22/22COV complete=true và22/22REF đã xác nhận: **PASS**. Không có duplicate verdict conflict. F1=1 là khớp với human trên49claims; không có nghĩa native Recall của mọi query đều1 hoặc là một bảo đảm generalization.

### 2.5 Context Precision: FAIL calibration/stability

Technical/schema gate PASS như bảng2.1. Tất cả110occurrences có human labels từ90keys; đủ0/1. Các stats chính theo frozen-key aggregation:

| Scope | n được score | TN | FP | FN | TP | Agreement | Precision | Recall | F1 | Macro-F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Natural unique keys | 80 | 56 | 0 | 5 | 19 | 0.937500000 | 1.000000000 | 0.791666667 | 0.883720930 | 0.920492944 |
| Controls unique keys | 20 | 15 | 0 | 2 | 3 | 0.900000000 | 1.000000000 | 0.600000000 | **0.750000000** | 0.843750000 |
| Pooled resolved keys | 89 | 66 | 0 | 5 | 18 | 0.943820225 | 1.000000000 | 0.782608696 | 0.878048780 | 0.920776215 |

Thresholds đã có: agreement≥0.80, positive-F1≥0.80, macro-F1≥0.80; không có standalone precision hoặc recall cutoff.

- Natural: cả3numerical thresholds **PASS**. Recall0.7917 không bị tự thêm threshold0.80 để gọi FAIL.
- Controls: agreement/macro-F1 **PASS**, positive-F1 **FAIL** (0.75<0.80).
- Pooled resolved-key numeric thresholds **PASS** nhưng chỉ là89/90keys vì một key conflict.
- **Duplicate consistency gate FAIL:** yêu cầu0conflicts, thực tế1 (`B2-CP-036`); top-level CP **FAIL**. Không dùng pooled con số đẹp để che controls hoặc conflict.

**Sửa lại mô tả cơ chế gate:** code hiện tại chỉ propagate cohort gates C/F, không propagate CP/CR. Vì vậy control-F1 fail được helper báo trong controls, còn blocker trực tiếp ở top-level CP là conflict. Đây là khoảng trống về gate scope cần ghi rõ, không được sửa ngầm sau kết quả. Dù áp dụng pooled-only hay per-cohort interpretation, CP hiện tại vẫn FAIL vì conflict. [Chi tiết implementation audit](implementation-audit.md).

### 2.6 Answer Relevancy: DIAGNOSTIC, không official calibration PASS

41eligible/41valid, invalid0%, native mean0.815423522natural và0.714223667controls. Human relevance labels=0;37optional packets chưa chấm, không được lấy C/F hoặc mutation intent thay humanR. Không có frozen quality cutoff cho cosine; không áp threshold0.80 của context lên AR. **Technical PASS; official calibration NOT_CALIBRATED; giữ diagnostic/không thuộc official TEST đề xuất.**

## 3. CP weighting và pooled reconciliation

Theo **mọi occurrence thực sự được judge**, không loại duplicate hoặc conflict:

| Scope | n | TN | FP | FN | TP | Agreement | Precision | Recall | F1 | Macro-F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Natural occurrences | 90 | 57 | 0 | 5 | 28 | 0.944444444 | 1.000000000 | 0.848484848 | 0.918032787 | 0.938007990 |
| Controls occurrences | 20 | 15 | 0 | 2 | 3 | 0.900000000 | 1.000000000 | 0.600000000 | 0.750000000 | 0.843750000 |
| Pooled occurrences | 110 | 72 | 0 | 7 | 31 | 0.936363636 | 1.000000000 | 0.815789474 | 0.898550725 | 0.926096554 |

Natural duplicate occurrences lặp nhiều positives dễ, nên occurrence-weighted F1 cao hơn unique-key F1. Không chọn cách tính cho điểm cao nhất. Báo cả hai, giữ frozen aggregation chính và flag conflict riêng.

Raw confusion matrices tương ứng `[[57,0],[5,28]]`, `[[15,0],[2,3]]`, `[[72,0],[7,31]]`. Unique matrices: `[[56,0],[5,19]]`, `[[15,0],[2,3]]`, `[[66,0],[5,18]]`.18payload groups lặp chứa20extra calls;1group đổi verdict. Đổi semantic key sau kết quả làm n/F1 thay đổi và loại thêm hard cases; chỉ báo sensitivity, không áp dụng.

## 4. Toàn bộ disagreements và root causes

**7occurrences,6blindIDs; toàn bộ là FN, không có FP.** Question/reference/**toàn văn context**/human label/judge verdict/**nguyên văn reasoning** của từng occurrence nằm ở [cp-disagreements.md](cp-disagreements.md), kèm request/prompt hashes và trace sequence.

| Blind ID | Case/rank | Human/Judge | Phân tích |
|---|---|---|---|
| CP-039 | R0:dev-001/r5 | 1/0 | Reset matrix hỗ trợ job/time/error mapping; thiếu checksum/triage. Annotation boundary dưới định nghĩa partial-reference utility |
| CP-014 | R0:dev-010/r5 | 1/0 | Heading Default20/Max100 và example20; judge đòi full error và bỏ qua Max100 |
| CP-058 | R0:dev-019/r4 | 1/0 | Explicit5s/55P03 hỗ trợ vế1; judge coi thiếu vế staging là không useful |
| CP-035 | R3:dev-001/r2 | 1/0 | Cùng reset-matrix boundary; giữ human1 |
| CP-079 | R3:dev-019/r2 | 1/0 | Explicitlock_timeout5s hỗ trợ vế1; judge đòi đầy đủ cả vế2 |
| CP-035 | CTRL-021/r4 | 1/0 | Duplicate occurrence cùng reset matrix, không loại khỏi disagreement list |
| CP-036 | CTRL-023/r4 | 1/0 | Cùng payload với natural verdict1; partial/full mismatch và Max100 bị bỏ qua |

### 4.1 B2-CP-036: cùng input, verdict khác

R3:dev-010 rank2, trace149 trả1; CTRL-023 rank4, trace370 trả0. Human cả hai dùng cùng label1. Full recorded request JSON, system schema/user message, question, reference, context và native prompt đều bằng nhau.

- Request canonical SHA-256: `bdc9fb7cda1d4af06cd90eaee591098272fdd6c36cbe4c42a07cb86943a6a1df`.
- Native prompt SHA-256: `1d879e601fc951a2460ac2b4d4b32b6534166438130b82f9e5e96e325989c48d`.
- Model/temperature/top_p/seed/token cap bằng nhau; hai responses bình thường, model `gpt-6-luna`, cùng1403prompt tokens,53/66completion tokens.
- Rank/full context list không được gửi vào binary prompt. Không có case/control tag hoặc human score trong prompt; SDK không gửi history từ request trước.

Hai reasons cùng thừa nhận “only partially supports” nhưng một lần chấp nhận1, một lần không. Reason0 còn nói maximum100 không có, dù heading ghi rõ. Không có parse error/truncation hoặc AP arithmetic thay đổi để giải thích.

**Chứng minh được:** inconsistency tại API judge/service boundary dưới recorded JSON/config giống nhau. **Chưa chứng minh được:** cơ chế nội bộ là seed ignored, numerical nondeterminism, cache/routing/model-revision hay yếu tố upstream nào. Headers và opaque upstream state không được lưu; không khẳng định mọi wire byte/backend state giống nhau.

[Toàn bộ payload và hai observations](cp-036-exact-payload.md). Không rerun hoặc majority vote để chọn kết quả1.

### 4.2 Phân biệt implementation, annotation, prompt và judge

| Loại | Kết luận |
|---|---|
| Native/adapter arithmetic | **PASS**:22/22scalars đúng. Không có lỗi công thức hoặc dùng nhầm reference |
| Gate implementation/contract | Cohort propagation chưa rõ; current all-metrics acceptance không hỗ trợ subset. Cần addendum/validator rõ trước TEST |
| Annotation sai chắc chắn | **Chưa có bằng chứng** để tự sửa nhãn |
| Annotation boundary | CP035/039 hỗ trợ mảnh reference nhưng không trực tiếp nêu root cause/triage. Ghi uncertainty, giữ human1 |
| Prompt limitation | Native instruction không khóa rõ partial utility; model nhiều lần dùng full-reference entailment. Trong multi-evidence question, từng chunk có thể hữu ích dù không tự đủ tất cả ý |
| Evidence-reading limitation | Bỏ qua Max100 có sẵn trong heading ở pagination fragment |
| Judge consistency | CP036 có verdict flip trên identical recorded payload; một lỗi quan sát thực sự, không thể quy cho rank |

Audit semantic90CPitems:88phù hợp partial-utility rubric;2reset-matrix items có boundary uncertainty. Structural/source/provenance checks cho211required confirmations PASS. [Audit theo từng ID](annotation-audit.md), [full90context catalogue](human-context-catalogue.txt). Đây là assistant-assisted audit, **không phải lượt human adjudication mới**; các nhãn giữ nguyên.

## 5. Quyết định đề xuất và kiểm tra SPEC/protocol

### 5.1 Đề xuất cho current experiment

1. Nghiệm thu riêng **Correctness, Faithfulness, Context Recall** nếu người dùng đồng ý các bằng chứng và giới hạn sample/rater ở đây.
2. CP: giữ technical status `TECHNICALLY_VALID` (invalid0), nhưng đề xuất semantic/stability status **UNRELIABLE_FOR_OFFICIAL_TEST**; TEST execution **NOT_RUN** với lý do đầy đủ. Không gán technical invalid>10% giả hoặc xóa các số liệu CP.
3. AR: diagnostic, không tự nâng thành official calibrated metric. Không dùng thêm judge khác; chỉ Luna cho mọi official secondary scoring.

Không hạ0.80, không đổi human labels, không bỏ FN/control, không rerun chọn response đẹp. Primary human evaluation không bị metric optional fail này thay thế.

### 5.2 SPEC có cho phép không?

SPEC P7.04 (line818) yêu cầu judge khác family generator và DEV calibrated; A07-9 (line824) cho phép calibrated **hoặc NOT_RUN/UNRELIABLE với lý do**; §12.2 (line901) ghi invalid **per metric** và secondary optional không chặn primary human eval. SPEC không bắt phải giữ đủ năm Ragas metrics.

Research protocol, mục **Calibration gates → Decision9**, nói rõ đánh giá từng metric riêng và metric fail không cản primary human eval. Vì vậy loại current CP trước TEST là hợp lý về khoa học và tương thích SPEC; **không đề nghị sửa SPEC**.

[SPEC đang dùng](../../../../../ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md), [research protocol lịch sử](../research-and-protocol.md). Header research ghi RESEARCH_ONLY là trạng thái lịch sử; actual thresholds/model/run/human approvals được audit từ frozen run protocol và các review snapshots, không suy luận acceptance từ header đó.

Nhưng frozen runtime gate hiện tại vẫn AND cả bốn non-AR metrics; source comparison chưa ready. Muốn thực thi subset cần **selection addendum minh bạch**, signed per-metric decision và implementation/test cho gate subset. Không sửa historical protocol/header/status để giả nó vốn đã hỗ trợ subset. Threshold scope trên natural/controls cũng phải được addendum ghi rõ, không dùng ambiguity cứu current CP. [Implementation audit](implementation-audit.md), [decision draft chưa duyệt](calibration-decision.proposed.json).

### 5.3 Nếu muốn cải tiến CP prompt sau này

Có nguyên nhân kỹ thuật rõ để thử: native prompt cho model full reference nhưng không khóa partial utility; reasoning đã chứng minh model dùng full-reference support. Một candidate tương lai có thể quy định1khi context chứa ít nhất một **material requested fact**, không yêu cầu một chunk trả lời hết; headings/metadata có explicit facts được tính, title topical đơn thuần không; phân biệt đơn vị20items với20req/min. Rule cho reset matrix phải được human làm rõ trước.

Đây chỉ là đề xuất **DEV v3 độc lập**, không sửa current prompt hoặc TEST protocol:

- Freeze một candidate prompt và source hash sau audit; không chọn candidate bằng TEST.
- Chọn DEV families/contexts mới chưa dùng trong v2 verification khi khả thi; mọi case cùng family cùng partition. V2 đã exposed, không gọi lại nó là untouched holdout.
- Tạo actual-context cases và synthetic minimal pairs riêng: full support/partial support/heading facts/noise/wrong units; human label blind trước judge, giữ annotation uncertainty và nguồn AI-assisted rõ.
- Predeclare development/verification partitions và stability subset, shuffle thứ tự; giữ mọi repeat, không best-of hoặc majority-vote như cách che failure.
- Ví dụ workload cần duyệt riêng:24unique contexts×3repeats=72initial calls, maximum144nếu một retry, output reservation upper294,912units. Input quota chỉ chốt sau khi candidate prompt/case manifest đã khóa. Đây không phải API approval.
- Ngưỡng0.80 và technical10% giữ nguyên; phải báo F1/agreement/classes/duplicate consistency ở cả cohorts và các partitions. Verification đã xem rồi thì revision tiếp theo cần evidence mới hoặc công khai reuse.
- Nếu v3 thực sự calibrated thì lưu như experiment mới, không thay v2 scores, không claim TEST cũ đã được chấm bằng v3.

Không cần chờ CP v3 để người dùng quyết định nghiệm thu ba metrics khác; current TEST plan vẫn loại CP.

## 6. TEST plan khuyến nghị và gates còn thiếu

Official secondary metrics đề xuất: **Faithfulness +Context Recall +Rubric Correctness** trên **120 frozen ST outputs**,60R0/60R3. Không generation, ingestion, retrieval/index hoặc multi-turn run mới.

| Metric | Eligible R0/R3 | Initial requests | Maximum một retry |
|---|---|---:|---:|
| Faithfulness | 37/39 | 152 | 304 |
| Context Recall | 44/44 | 88 | 176 |
| Correctness | 60/60 | 120 | 240 |
| **Tổng** |  | **360** | **720** |

Quote đề xuất riêng cho TEST: **720requests /8,900,000input units /1,474,560output units**. Input initial estimate3,855,269serialized units; two attempts+15% headroom, round-up100k. Claim decomposition/provider usage chưa thể biết chính xác; cap exhaustion/unknown usage phải dừng, không tự tăng. OAuth USD/credits conversion chưa xác định. Không lấy quota DEV còn dư làm TEST authorization.

Nếu user muốn AR diagnostic riêng:588initial/1,176maximum calls cho gói thêm AR, cap10,600,000input/2,408,448output; không nâng AR thành official hoặc đưa CP vào để “xem thử” trên TEST.

Trước API còn cần: **human review Final Audit →signed subset selection addendum →per-metric validator/TEST runner +mock/regression/independent review →freeze TEST config/manifests →explicit TEST API/quota approval**. Current v2 runner không có TEST mode; đây không phải ready-to-run command.

[TEST execution plan đầy đủ](test-execution-plan.md) có eligibility, source/ACL/version checks, checkpoint/resume, persistent cumulative budget, fail-closed conditions, planned denominators và từng acceptance gate. [Cost-only quote](test-quota.proposed.json). Không chạy TEST trong audit.

## 7. Trạng thái bàn giao

- Numerical verdict: C/F/CR **PASS**; CP **FAIL**; AR **DIAGNOSTIC/NOT_CALIBRATED**.
- Current original global report vẫn **PENDING_HUMAN_CALIBRATION** và `human_review_confirmed=false`.
- Decision/addendum/API TEST **chưa được duyệt**. [Proposed decision](calibration-decision.proposed.json) giữ approved=false, reviewer/time null.
- Không chỉnh raw traces/annotations/thresholds hoặc overwrite reports cũ. Không API mới, TEST scoring, merge hoặc cleanup. Bằng chứng bảo toàn và audit bundle có SHA trong [manifest](artifacts-manifest.json).

Đây là hồ sơ để người dùng review và quyết định nghiệm thu, không phải một accept entry do agent tự tạo.
