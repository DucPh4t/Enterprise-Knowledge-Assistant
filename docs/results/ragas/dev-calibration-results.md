# Ragas DEV pilot: kết quả và đối chiếu human

**Trạng thái: pilot hoàn tất; calibration chưa được nghiệm thu, TEST vẫn khóa.** Không sửa điểm human, cấu hình retrieval, corpus/benchmark frozen hoặc SPEC.

## Kết quả trên cùng 17 câu trả lời đủ điều kiện

| Metric native Ragas | Số cặp human so sánh | Điểm Ragas trung bình | MAE so với điểm human/2 | Invalid sau retry |
|---|---:|---:|---:|---:|
| faithfulness | 17 | 1.0000 | 0.0000 | 0/17 |
| factual_correctness | 17 | 0.2453 | 0.7547 | 0/17 |

24 output đã được người dùng chấm C/F. Sáu từ chối đúng là N/A cho metric native; một từ chối sai không có câu trả lời nội dung để chấm claim nên được báo riêng, không chuyển thành điểm Ragas0. Mỗi metric vẫn có24 planned items. C human của từ chối sai giữ0.

## Theo mode

| Mode | Planned | Native eligible | Faithfulness | MAE F | FactualCorrectness | MAE C |
|---|---:|---:|---:|---:|---:|---:|
| R0 | 12 | 8 | 1.0000 | 0.0000 | 0.3962 | 0.6038 |
| R3 | 12 | 9 | 1.0000 | 0.0000 | 0.1111 | 0.8889 |

Human C trên toàn12 output/mode: R0=0.9167, R3=1.0000. Human F conditional (loại ba N/A/mode, vẫn giữ F0 của từ chối sai): R0=0.8889 trên9 mục, R3=1.0000 trên9 mục. Không so trực tiếp các mean này với Ragas trên8/9 eligible: MAE phía trên chỉ dùng đúng các cặp matched.

## Diễn giải và bằng chứng

1. FactualCorrectness native dùng reference ngắn làm context để xét entailment claim theo cả hai chiều; nó không được cấp câu hỏi và toàn bộ retrieved evidence như Faithfulness. Câu trả lời có thể đúng theo câu hỏi và nguồn nhưng thêm mã tài liệu hoặc chi tiết nguồn không nằm trong gold. Những claim rộng này bị judge gán0 dù các số liệu cốt lõi khớp. Đây là lệch giữa mục tiêu metric/reference và C human, không phải bằng chứng tự thân rằng corpus hoặc điểm human sai.
2. Ví dụ BLIND-DEV-022 (R0:dev-001), trace4: judge ghi rằng reference không nhắc `ENG-DEP-001`, rồi gán0 cho cả claim nguyên nhân DEP-STG-108 và cách xử lý; chiều ngược lại ở trace6 gán1. Kết quả F1=0 khi TP=0. BLIND-DEV-012 cùng câu hỏi cũng bị vấn đề này ở trace52.
3. BLIND-DEV-003 (R3:dev-026), trace89: tất cả limit/burst/scope/error code khớp, nhưng claim còn nêu hai endpoint ví dụ có trong nguồn và không có trong reference; judge gán cả claim0. Human C/F=2/2. BLIND-DEV-001, trace70: thêm tên error envelope đúng theo nguồn làm precision giảm, FactualCorrectness=0.5 dù human C/F=2/2.
4. Faithfulness1.0/MAE0 chỉ được quan sát trên17 câu eligible có human C/F đều2. Chưa có partial/unsupported answers trong miền so sánh này; chưa chứng minh judge phân biệt được câu sai. Một C0/F0 thuộc từ chối sai và bị báo riêng. Không tự tuyên bố calibration đạt chỉ từ MAE0.
5. SPEC quy định invalid sau retry>10% là unreliable, không quy định ngưỡng MAE nghiệm thu. Invalid cuối0/17 cho từng metric là kết quả kỹ thuật; bất đồng C rất lớn vẫn cần xem xét riêng. Đề nghị chưa dùng FactualCorrectness hiện tại để chấm TEST.

## Kiểm toán quota và hai sửa lỗi offline

- DeepSeek DEV:24 calls, estimated$0.013607/$0.10; dùng `deepseek-chat` như cấu hình, clean code `65d8ba6`. Không phải hóa đơn thực tế.
- Gemini:103 HTTP requests/216;573,620 input reservation units/2,000,000. Gateway báo411,993 prompt tokens;24,978 completion tokens và67,152 reasoning tokens riêng. Output bảo thủ=92,130/442,368; USD/quota credit OAuth thực tế chưa quy đổi được.
- Ledger runtime cũ đếm24,978 completion tokens mà thiếu reasoning báo riêng. Giữ nguyên ledger và tạo `usage_reconciliation.json`; kiểm tra mọi prefix với số reasoning đã báo không vượt trần đã duyệt. Counterfactual check không đồng nghĩa ledger cũ đã thực thi cơ chế mới lúc chạy. Counter mới cộng completion+reasoning, có thể đếm dư nếu upstream vốn gộp reasoning vào completion; malformed usage giữ reservation và chặn request sau.
- Trace86 JSON escape lỗi; trace87 là Instructor correction retry, cả hai được ledger ghi nhận. Không có metric invalid cuối cùng. Instructor1.18 coi max_retries=1 là thêm1 HTTP request; kết hợp vòng metric2 attempts có thể lồng retry. Đã sửa Instructor max_retries=0, giữ SDK0 và tối đa1 retry ở vòng metric. Test malformed JSON chứng minh một inner call chỉ dispatch1 request.
- Native offline replay bằng MockTransport tái tạo đúng103 payload và34 metric scores với semantics v1, không gọi mạng. Không sửa điểm để chúng khớp human.

## Integrity và gate

- V1 judge config: `17d52d8793e6d11975ac9e34ae62b00d64a920cac7f4d9c70decdef3d6c77665`; clean code `d6b19f5`.
- Config sau sửa safety: `3d0c55cd26cd42197d400512d764b66e1803dd23f7bf9f7a0f66203e4c13994c`. V1 comparison giữ hash cũ; không thể dùng nó mở TEST dưới hash mới. Không chạy lại judge dưới code mới ở lượt này.
- Ghi24 điểm do người dùng thực sự gửi vào file scored riêng và event log; original blind packet vẫn null. Tất cả210 điểm TEST cũ và64 artifact entries đã được kiểm hash giữ nguyên.
- `human_review_confirmed=false`; chưa có reviewer/time nghiệm thu calibration. Không tự ghi Human Review accept. Không chạy TEST, multi-turn judge hoặc Phase8.
- Checks sau sửa: make lint PASS;225 backend tests passed,1 opt-in Linux skip;45 frontend tests passed;4 isolated native/mock Ragas tests passed (một deprecation warning upstream). Không chạy lại suite integration vì code app không đổi.

## Đối chiếu đầy đủ từng ID

| Blind ID | Mode:DEV ID | C human/2 | F human/2 | FactualCorrectness | Faithfulness | Eligibility |
|---|---|---:|---:|---:|---:|---|
| BLIND-DEV-001 | R3:dev-010 | 1.00 | 1.00 | 0.50 | 1.00 | eligible |
| BLIND-DEV-002 | R0:dev-020 | 1.00 | 1.00 | 0.00 | 1.00 | eligible |
| BLIND-DEV-003 | R3:dev-026 | 1.00 | 1.00 | 0.00 | 1.00 | eligible |
| BLIND-DEV-004 | R3:dev-047 | 1.00 | N/A | N/A | N/A | correct_abstention_na |
| BLIND-DEV-005 | R3:dev-002 | 1.00 | 1.00 | 0.50 | 1.00 | eligible |
| BLIND-DEV-006 | R0:dev-038 | 1.00 | N/A | N/A | N/A | correct_abstention_na |
| BLIND-DEV-007 | R3:dev-020 | 1.00 | 1.00 | 0.00 | 1.00 | eligible |
| BLIND-DEV-008 | R0:dev-047 | 1.00 | N/A | N/A | N/A | correct_abstention_na |
| BLIND-DEV-009 | R3:dev-009 | 1.00 | 1.00 | 0.00 | 1.00 | eligible |
| BLIND-DEV-010 | R3:dev-019 | 1.00 | 1.00 | 0.00 | 1.00 | eligible |
| BLIND-DEV-011 | R0:dev-002 | 1.00 | 1.00 | 0.50 | 1.00 | eligible |
| BLIND-DEV-012 | R3:dev-001 | 1.00 | 1.00 | 0.00 | 1.00 | eligible |
| BLIND-DEV-013 | R3:dev-037 | 1.00 | N/A | N/A | N/A | correct_abstention_na |
| BLIND-DEV-014 | R0:dev-026 | 1.00 | 1.00 | 1.00 | 1.00 | eligible |
| BLIND-DEV-015 | R0:dev-037 | 1.00 | N/A | N/A | N/A | correct_abstention_na |
| BLIND-DEV-016 | R0:dev-009 | 1.00 | 1.00 | 0.00 | 1.00 | eligible |
| BLIND-DEV-017 | R3:dev-038 | 1.00 | N/A | N/A | N/A | correct_abstention_na |
| BLIND-DEV-018 | R0:dev-019 | 1.00 | 1.00 | 0.67 | 1.00 | eligible |
| BLIND-DEV-019 | R3:dev-027 | 1.00 | 1.00 | 0.00 | 1.00 | eligible |
| BLIND-DEV-020 | R0:dev-027 | 0.00 | 0.00 | N/A | N/A | incorrect_abstention |
| BLIND-DEV-021 | R0:dev-033 | 1.00 | 1.00 | 0.00 | 1.00 | eligible |
| BLIND-DEV-022 | R0:dev-001 | 1.00 | 1.00 | 0.00 | 1.00 | eligible |
| BLIND-DEV-023 | R0:dev-010 | 1.00 | 1.00 | 1.00 | 1.00 | eligible |
| BLIND-DEV-024 | R3:dev-033 | 1.00 | 1.00 | 0.00 | 1.00 | eligible |

`N/A` ở bảng là không có metric native/comparison; riêng dòng incorrect_abstention không phải correct abstention và không bị tính thành thành công.

## Bước tiếp theo đề xuất

Duyệt các bất đồng DEV, sau đó chốt trước một protocol correctness có xét câu hỏi/reference đúng mục tiêu và thêm DEV controls được human chấm cho các câu partial/unsupported. Nếu thay metric hoặc prompt, giữ kết quả v1 như thí nghiệm âm và dùng config hash mới, dự toán quota mới/remaining quota rõ ràng, xin phép trước inference. Chưa sửa frozen gold, câu trả lời hoặc điểm human để tăng agreement. Chỉ xét TEST sau một calibration phù hợp được người dùng xác nhận thực sự.

[JSON kết quả](dev-calibration-results.json) · [Manifest mới](dev-calibration-manifest.json) · [Archive bổ sung](dev-calibration-bundle.tar.gz). Sau khi giải nén, xem `runs/phase7_ragas_dev_judge_v1/calibration_comparison.json`, `usage_reconciliation.json`, `offline_replay_verification.json` và trace theo số thứ tự; full context vẫn có trong packet DEV.
