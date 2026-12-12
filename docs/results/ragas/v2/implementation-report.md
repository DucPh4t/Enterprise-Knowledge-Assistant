# Ragas DEV v2 — implementation và kiểm thử offline

Ngày 2026-12-12, nhánh `codex/phase7-ragas`. Implementation commit: `e2b9a17` (input contract trước đó: `c5cd21e`). Phạm vi offline Task1–6 đã hoàn tất; DEV inference, nghiệm thu calibration, TEST scoring và merge vẫn chưa được duyệt/thực hiện. Không thay đổi SPEC hoặc primary Phase7 acceptance.

## Implementation

| Task | Đã triển khai | Bằng chứng |
| --- | --- | --- |
| 1 | Loader read-only cho24 natural outputs và24 controls riêng; hash, frozen ACL/principal/as-of/active version; supplied context tách evaluator reference evidence | `evaluation/ragas_v2/inputs.py`, input regressions |
| 2 | Năm native Ragas0.4.4 adapters; binary verdicts kiểm tra trước coercion; duplicate/missing claims bị reject; raw rubric1/3/5→C0/1/2→/2; tối đa1 whole-metric retry | `metrics.py`, native scoring + HTTP MockTransport tests |
| 3 | Adapter tới model-service BGE-M3 hiện có, fingerprint model/revision/dimension/device/dtype; không load weights trong evaluator | `embeddings.py`, [real smoke](implementation/bge-offline-smoke.json) |
| 4 | Blind Markdown/JSONL packets, dedup theo payload/principal/as-of, keys riêng, immutable baseline; human metadata/labels kiểm tra nghiêm ngặt | `packets.py`, [hướng dẫn](implementation/README-human-review.md) |
| 5 | Native aggregation, per-metric calibration, nguồn human thực, tách cohorts, strata và paired-control diagnostics; comparison recomputation và source-bound confirmation gate | `calibration.py`, calibration regressions |
| 6 offline | CLI prepare/smoke/execute/compare/post-review, cumulative quota, checkpoint/resume, review bundle và independent review | `run_ragas_v2.py`, `state.py`, `budget.py`, `runner.py` |

Answer Accuracy không được triển khai/register trong DEV v2. Tên metric còn xuất hiện trong nghiên cứu/lịch sử v1 và cost helper tùy chọn, nhưng quota/executor v2 chỉ có năm metrics được duyệt. Không tạo TEST executor trong phạm vi này. Native wrappers gộp validation vào `metrics.py` thay vì tạo một module validation riêng; không thay đổi hành vi đã duyệt.

## Năm metrics và điều kiện calibration

Các ngưỡng dưới đây là protocol đề xuất cần human xác nhận, không phải ngưỡng tự thêm vào SPEC. Mỗi metric báo planned/eligible/noncomparable/valid/invalid và invalid rate; >10% invalid sau tối đa một retry là UNRELIABLE. Thiếu kết quả/annotation không được coi đã calibrate.

| Metric | So sánh với human / điều kiện bằng chứng |
| --- | --- |
| Faithfulness | Human F/2, MAE≤0.25, agreement trong sai số0.25≥0.80. Natural/control riêng; controls cần cả supported/unsupported, phân biệt ít nhất5 hallucination và2 support-removal pairs theo điểm human thực. Không đưa evaluator-only evidence vào metric này. |
| Answer Relevancy | Ba generated questions, cosine qua local BGE, giữ negative cosine hợp lệ. All-empty thành invalid `empty_generation`, giữ raw native0 và diagnostics; partial-empty giữ số câu/flags. Luôn diagnostic, không tự nâng thành calibration gate từ các điểm tốt. Optional R labels/pairs báo riêng. |
| Context Precision | Human useful0/1 từng context. Confusion matrix (hàng human/cột judge), agreement≥0.80, positive F1 và macro-F1≥0.80, đủ cả hai lớp và labels cho toàn bộ valid occurrences. Ordered native precision là metric scalar; verdict calibration riêng. |
| Context Recall | Human attributed0/1 từng native reference claim; confusion matrix/agreement/F1 như CP. Thêm human COV xác nhận claim extraction bao phủ đầy đủ reference. COV chỉ yêu cầu cho valid results; invalid vẫn nằm trong reliability denominator. REF review dùng nguồn gốc toàn bộ reference đủ điều kiện. |
| Rubric Correctness | Human C0/1/2, normalized MAE≤0.25, controls macro-F1≥0.70, đủ ba lớp; ít nhất5 partial và5 wrong-numeric pairs được human xác nhận phân biệt. Rubric AI-assisted cần human duyệt trước API. |

Natural means, control means và paired discriminative results báo riêng; không gộp controls thành chất lượng hệ thống. Phân nhóm language/fact family/DEV partition có sẵn; ghi rõ các câu verification đã được quan sát từ pilot trước, không tuyên bố held-out sạch. Sufficient-set evidence diagnostics chỉ đánh giá supplied context, không thay full retrieval evaluation. Không tạo performance result từ mocks.

## BGE smoke thật và regression tests

- Dùng cached `BAAI/bge-m3` revision `5617a9f61b028005a4858fdac845db406aefb181` qua model-service loopback8001, CPU float32, normalized1024 dimensions. Process được khởi động với `HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`, `HF_DATASETS_OFFLINE=1`, `ALLOW_EXTERNAL_LLM=false`.
- Bốn embeddings thật (VI có dấu, EN, VI không dấu, EN lặp), finite/unit norms PASS; repeated-text cosine≈1 (float32). Đây là geometry/identity smoke, không phải semantic calibration. Không download model, không thêm instance weights trong evaluator, không thay retrieval/Milvus/index.
- Isolated suite: **54 PASS**, gồm50 v2 tests và4 tests cũ. Native năm metrics đi qua OpenAI/Instructor/HTTP MockTransport; resume lần hai không dispatch lại. Một upstream LangChain deprecation warning, không phải lỗi/test inference.
- `make lint`: PASS (Ruff130 files, mypy80 source files, frontend typecheck). Eval Ruff/format riêng: PASS19 files.
- `ALLOW_EXTERNAL_LLM=false ALLOW_EXTERNAL_JUDGE=false make test`: **225 backend PASS,1 opt-in Linux probe skipped;45 frontend PASS**.
- Make chạy với `UV_NO_SYNC=1 UV_OFFLINE=1 UV_CACHE_DIR=.local/ragas_v2/uv-cache` để dùng dependencies sẵn có và tránh cache ngoài sandbox. Không cài/download mới trong các checks này.
- Không chạy lại infrastructure integration/E2E vì app/retrieval/index không đổi. [Logs](implementation/repository-tests.log), [isolated tests](implementation/isolated-tests.log), [lint](implementation/repository-lint.log), [eval lint](implementation/evaluation-lint.log).

[Independent code review](implementation/independent-code-review.md) đã đóng toàn bộ findings: report provenance, factory hash, annotation completeness, pooled means, blank relevance, packet/source binding và COV invalid-result edge. Reviewer tự chạy50 v2 tests PASS; không còn confirmed significant blocker trong scope offline. Giới hạn kiểm thử ghi rõ: chưa có fixture thành công end-to-end cho final `verify_calibration`; có negative-source regression và review đường acceptance bằng inspection. Calibration thực tế vẫn chờ DEV/human.

## Resume và quota

Completed metrics (kể cả kết quả invalid cuối cùng/noncomparable) được skip. Successful subcalls journal riêng, failed-attempt count vẫn tồn tại sau crash; SDK/Instructor retries=0. Atomic checkpoint + exclusive run/scope lock; pending/unknown in-flight usage chặn resume để tránh gọi trùng và bỏ sót quota.

Protocol hash gắn code/factory/native prompts/packages/lock, dataset/controls/rubric và BGE fingerprint. Execution hash gắn thêm snapshot annotations thật. Config khác bị reject trước provider dispatch. Scope quota cumulative không reset khi đổi run ID; authorization gắn run gốc, cap và approval hash. Input/output/requests được reserve trước dispatch, separate reasoning tokens được tính bảo thủ, unknown usage giữ reservation và dừng. Không tự xoá checkpoint hoặc ledger để chạy tiếp.

## Blind review và quota DEV v2 cuối cùng

[Hướng dẫn đầy đủ](implementation/README-human-review.md). Các Markdown/JSONL gốc ở `runs/phase7_ragas_v2/prepared_v2_final/`; trong archive bên dưới có cùng các paths. Không mở key trước khi chấm. Tất cả grades/reviewer/time vẫn null, human_confirmed=false.

| Packet | Unique / occurrences | Cần human |
| --- | --- | --- |
| rubric | 4 /48 | Duyệt rubric và calibration criteria |
| controls_cf | 24 /24 | Chấm C/F thật cho24 controls AI-assisted |
| context_precision | 90 /110 | Chấm useful0/1 |
| reference_review | 22 /22 | Xác nhận reference/evidence/conditions |
| relevance_optional | 37 /41 | Chấm R tùy chọn, diagnostic |

CR/COV cần native extraction thực nên chỉ xuất được sau DEV judge được duyệt/chạy; code đã kiểm thử offline. Chưa tạo/chấm claims giả cho DEV để thay human.

| Quota | Đề xuất, chưa được cấp |
| --- | --- |
| Natural24 outputs | 217 requests ban đầu |
| Synthetic24 controls | 168 requests ban đầu |
| Tổng ban đầu / tối đa khi metric retry | **385 /770 requests** |
| Input reservation cap (có15% headroom) | **6,700,000 units** |
| Output reported/reserved cap | **1,576,960 units** |
| DeepSeek generation mới / remote embeddings | **0 /0** |
| Gemini/DeepSeek calls phát sinh lượt triển khai | **0** |
| USD qua Antigravity OAuth | **Không quy đổi được từ thông tin quota hiện có** |

[Quota machine-readable](implementation/quota.proposed.json) và [approval template](implementation/api_approval.proposed.json) đều chưa duyệt. Đây là hard dispatch reservation proposal; prompt/claim length, reasoning và upstream OAuth credit/billing không dự đoán chính xác từ token. Nếu chạm cap phải dừng, không tự tăng. Không dùng lại/reset cap v1 đã tiêu hao.

## Preservation và handoff

[Integrity verification](implementation/integrity-verification.json): **79/79 unique artifacts**,98 manifest entries không đổi, bao gồm pilot v1,24 DEV grades và210 TEST grades. Frozen corpus/benchmark không sửa; không ghi review_log accept mới. [Protocol](implementation/protocol.json) hash `417544d689a51155d30ceb2f5eb02efd832562e872745cf39b25ada5afa4b374`.

Bundle: [ragas-dev-v2-offline-review.tar.gz](implementation/ragas-dev-v2-offline-review.tar.gz), [manifest và SHA-256](implementation/artifacts-manifest.json). Bundle gồm các baseline phiếu trống, key tách riêng, protocol/quota, BGE smoke, logs và independent review; không chứa credentials/weights/cache hoặc sửa archive lịch sử.

Bước tiếp theo là human review rubric/controls và các annotations, sau đó duyệt riêng quota DEV/config. Sau DEV cần chấm CR/COV, đối chiếu calibration và nghiệm thu bằng xác nhận gắn report hash. TEST quota/execution và merge vẫn cần quyết định riêng. Chưa có DEV v2 performance score, calibration acceptance hoặc Ragas TEST score mới.
