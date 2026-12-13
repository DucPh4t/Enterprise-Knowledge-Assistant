# Phân tích disagreements và failure cases — không thay điểm

Đây là phân tích **AI-assisted**, dựa trên câu trả lời, actual supplied context và
native trace đã lưu. Không phải chấm Human Review mới, không sửa nhãn, reference,
prompt, threshold hay điểm TEST. Human evaluation vẫn là primary. Toàn bộ chi
tiết và full context nằm trong [packet](disagreements.md) và [JSON](disagreements.json).

## Kết quả đối chiếu

Correctness khớp chính xác **120/120 điểm human**, MAE0 cho cả hai mode. Actual
judge payload được kiểm tra đúng native prompt từ question/answer/reference/
authorized context; **không đưa điểm human vào model**. Hashing/provenance của
human artifacts không đồng nghĩa dùng các điểm đó làm input cho judge.

Faithfulness có6 exact disagreements trên76 câu comparable:

| ID | Mode | Human raw F → normalized | Judge F | Chẩn đoán cần giữ rõ |
|---|---|---:|---:|---|
| BLIND-ST-055 |R0|2→1.00|0.50|Statement decomposition làm mất điều kiện AND; hai mệnh đề bị chấm sai sau khi tách |
| BLIND-ST-078 |R0|2→1.00|0.50|Judge đọc “bổ sung phê duyệt” quá hẹp, không giữ các cấp phê duyệt nền |
| BLIND-ST-033 |R3|2→1.00|0.714286|Cùng vấn đề GEN-TRV-001;2/7 claims bị bác |
| BLIND-ST-074 |R0|1→0.50|1.00|Có khả năng bỏ lọt khác biệt “lần phát hành thứ hai” với “cổng ngân hàng thứ hai” |
| BLIND-ST-019 |R3|1→0.50|0.75|Cùng phát hiện claim Tier3 vượt phạm vi; khác phép ánh xạ ordinal và tỷ lệ claim |
| BLIND-ST-087 |R3|1→0.50|0.80|Cùng phát hiện claim phê duyệt báo chí chưa có điều khoản trực tiếp trong context; khác trọng số |

R0 F: MAE0.040541, exact/within0.25 agreement34/37=0.918919.
R3 F: MAE0.021429, exact36/39=0.923077, within0.25=37/39=0.948718.
Không dùng các kết quả TEST này để điều chỉnh gate calibration DEV hoặc chọn lại metric.

## 1. BLIND-ST-055 — lỗi phân rã điều kiện kết hợp

Actual S1: `FIN-PRC-002 v1`, effective2026-01-01, page2 §3.1. Điều kiện vốn hóa
kết hợp **chi phí≥1.000 USD AND thời gian sử dụng>12 tháng**. Câu trả lời giữ cả hai.
Statement generator tách thành hai quy tắc độc lập: “khi chi phí≥1.000” và “khi tuổi
thọ>12 tháng”. NLI sau đó bác mỗi quy tắc vì thiếu điều kiện còn lại. Vì vậy native
F=2/4=0.5 phản ánh lỗi representation/decomposition đã thay đổi nghĩa, không chứng
minh câu trả lời gốc hallucinate. Human F2 vẫn giữ nguyên; không tự sửa native score.
Đây là giới hạn quan sát được của native Faithfulness trên điều kiện kết hợp.

## 2. BLIND-ST-078 và BLIND-ST-033 — quan hệ “bổ sung”

Actual `GEN-TRV-001 v1`, page1, S5 ở078 và S3 ở033: dưới15triệu cần Quản lý trực
tiếp + Trưởng bộ phận; từ15triệu hoặc đoàn≥4 cần **bổ sung** VP. Judge coi các cấp
nền không được xác lập cho tier cao, dù câu chữ dùng “bổ sung”. Đây phù hợp với một
semantic false-negative/đọc thiếu quan hệ bổ sung; không phải bằng chứng corpus
vừa đổi quy tắc nghiệp vụ.078 bác3/6 claims;033 bác2/7. Native scores và human F2
đều được bảo toàn, không sửa business policy đã duyệt ở G1.

## 3. BLIND-ST-074 — khả năng bỏ lọt khác biệt ngữ nghĩa

Actual `FIN-AUD-001 v1`, lines54–59 §3.2: CFO `(second bank portal release)`.
Câu trả lời ghi “phát hành lệnh trên cổng ngân hàng thứ hai”. “Thứ hai” có thể bị
chuyển từ lần phê duyệt/phát hành sang một cổng khác. NLI chấp nhận toàn bộ ba
claims nên F1.0; human F1/2. Đây là **nghi vấn semantic over-acceptance**, không tự
kết luận nhãn human sai. Không có xác nhận nghiệp vụ mới về số lượng bank portals.

## 4. BLIND-ST-019 — cùng lỗi, khác cách quy đổi điểm

Actual `FIN-BUD-001 v1`, S1/S3 page3 §4.1: Tier3 chỉ khi không phải Tier4. Tier4
còn có trigger>20% hoặc>25.000 USD, ngoài trigger YTD. Câu trả lời thêm mệnh đề
Tier3 áp dụng bất cứ khi nào vượt10% hoặc5.000 USD. Native NLI bác đúng claim này,
chấp nhận3 claims còn lại ⇒0.75. Human F1⇒0.5 cũng thể hiện partial support.
Disagreement số học không hoàn toàn là bất đồng về lỗi; tỷ lệ claim và ordinal
severity là hai thang khác nhau. Giữ cả hai, không làm tròn native F về human F.

## 5. BLIND-ST-087 — bằng chứng diễn tập và quy tắc bắt buộc

Actual S3 `MGT-BCP-001 v1`, page4 §5.1 chỉ mô tả Q2 exercise kiểm tra workflow
CEO+Legal duyệt báo chí. Nó không tự xác lập quy tắc bắt buộc áp dụng cho mọi phát
ngôn. Native NLI bác claim đó, chấp nhận4/5 claims khác ⇒0.8; human F1⇒0.5.
Cả hai chỉ ra support chưa đầy đủ, nhưng khác trọng số. Correctness vẫn2 vì nội
dung trả lời khớp reference/authorized evaluator evidence; Faithfulness đánh
**actual supplied context**, không lấy gold evidence thay thế. Không sửa các
nguồn hoặc evidence mapping sau khi thấy điểm này.

## Failure cases ngoài judge–human disagreement

Cả12 incorrect refusals đều được Correctness chấm0, khớp human0: R0 có7, R3 có5.
Chúng đều thiếu ít nhất một frozen sufficient evidence unit trong actual context;
không case nào có mechanical AllEvidence=true. CR ở các case này từ0 đến2/3.
Điều đó gợi ý context/evidence coverage gap là nguyên nhân đáng kiểm tra cho task
failure; không kết luận mọi refusal là lỗi riêng của LLM generation, và không đổi
benchmark-positive thành unanswerable. Ở context thiếu dữ kiện, abstention có thể
là hành vi grounded hợp lý nhưng vẫn là thất bại của nhiệm vụ RAG end-to-end.

Hai partial Correctness cases và mọi score<1 được liệt kê trong
[failure-cases.md](failure-cases.md). Mechanical evidence coverage là diagnostic
riêng trong [evidence-diagnostics.json](evidence-diagnostics.json). Ví dụ033 có
coverage1 nhưng CR2/3, trong khi031/080 có mechanical2/3 nhưng native CR1.0.
Hai phép đo có đơn vị/định nghĩa khác nhau; các chênh lệch không được tự diễn giải
thành nhãn human mới hoặc âm thầm sửa sufficient-set mapping.

## Phạm vi kết luận

R3 có point estimates cao hơn R0 ở C/F/CR, nhưng **cả ba paired95% CIs đều chứa0**.
Chưa có bằng chứng thống kê từ supplement này để khẳng định R3 tăng generation
quality một cách chắc chắn. Không chọn lại cấu hình từ TEST. Faithfulness vẫn là
secondary calibrated metric với giới hạn conjunction/Vietnamese implication và
claim weighting đã quan sát. CR chưa có independent human TEST claim-attribution
labels; packet tùy chọn giữ toàn bộ human fields null. Không gọi thêm API để chọn
kết quả đẹp hơn, không tự ghi nhận final human acceptance.
