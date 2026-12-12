# Ragas EKA DEV v2 — nghiên cứu và protocol đề xuất

**Trạng thái: RESEARCH_ONLY / CHƯA DUYỆT PROTOCOL HOẶC QUOTA.** Chỉ đọc tài liệu, source đã pin, tạo đề xuất và kiểm thử scripted/mock offline. Không gọi Gemini/DeepSeek, không chạy metric trên TEST, không merge. Đây không phải kết quả calibration v2.

## Kết luận đề xuất

Dùng một bộ metric phân tách mục tiêu, không gộp thành một “Ragas score”:

1. **Faithfulness**: khẳng định trong câu trả lời có được context thực sự cấp cho generator hỗ trợ không?
2. **Answer Relevancy**: câu trả lời có đi đúng trọng tâm câu hỏi không? Diagnostic, không thay correctness.
3. **Context Precision**: context hữu ích được xếp trước context nhiễu không?
4. **Context Recall**: context đã cấp có bao phủ những facts cần thiết trong reference không?
5. **Rubric-based Correctness**: trả lời đúng và đủ các ý được hỏi, theo reference không đổi và evidence chuẩn đã xác minh.

Giữ **Answer Accuracy** như ứng viên so sánh DEV tùy chọn, chưa chọn cho TEST. Giữ nguyên FactualCorrectness v1 như một thí nghiệm cho thấy lệch giữa metric/reference ngắn và mục tiêu C human; không sửa reference hoặc bỏ kết quả xấu. Human rubric vẫn là đánh giá chính, các metric tự động là bằng chứng bổ sung theo SPEC §11 P7.04, §12.2 và A07-9.

## Căn cứ phiên bản và khả năng tái lập

- Ragas **0.4.4**, OpenAI **3.68.0**, Instructor **1.18.0**, environment riêng `evaluation/judge/uv.lock`; không nâng package hoặc sửa backend runtime.
- Đọc source wheel cài trong `.venv/lib/python3.12/site-packages/ragas/`; [source_inventory.json](source_inventory.json) lưu SHA-256 của metric/prompt, constructor/signature và số dòng trong source cài thực tế. Không đồng nhất mã source với tài liệu `latest` có thể đổi.
- Đối chiếu tài liệu chính thức theo đường dẫn `v0.4.4` và source tag công khai khi truy cập được; trang rubric bản stable được dùng cho khái niệm, source wheel 0.4.4 quyết định hành vi thực tế.
- Tất cả metric được đề xuất dùng namespace **`ragas.metrics.collections`**. Không trộn với API legacy `ResponseRelevancy` hoặc wrapper LangChain. Local `BGE-M3` cần adapter kế thừa **`BaseRagasEmbedding`**; legacy embedding wrapper không đáp ứng validation của collections.
- `research_ragas_v2.py` chỉ serialize prompt để kiểm kê chi phí. TEST không đi qua `.ascore`; các test native chỉ dùng dữ liệu minh họa và LLM/vector scripted. Không có client HTTP trong script nghiên cứu.

## Đánh giá từng metric

| Metric/API chính xác | Input cần thiết | Embedding / calls bình thường | Phù hợp EKA và giới hạn |
|---|---|---|---|
| `collections.Faithfulness` | question, answer, **actual supplied context** | Không embedding; 2 logical LLM calls | Hữu ích để phát hiện claim sai hoặc bịa. Không đo đủ ý, không xác nhận fact có đúng ở bản hiệu lực khác. Context có chính sách cũ hoặc bị injection vẫn có thể làm điểm cao; ACL/version/injection gates phải độc lập. |
| `collections.AnswerRelevancy(strictness=3)` | question, answer | 3 logical calls; embed câu hỏi gốc và tối đa3 câu hỏi ngược | Bổ sung khía cạnh đúng trọng tâm. Sai một con số nhưng đúng chủ đề vẫn có thể đạt cao; không dùng làm proxy correctness. Phụ thuộc embedding và ngôn ngữ câu hỏi ngược. |
| `collections.ContextPrecision` (WithReference) | question, reference, ordered actual contexts | Không embedding; **K calls**, K thực tế3–5 | Đánh giá usefulness/rank theo nội dung, bổ sung nDCG theo evidence IDs. Là average precision trên verdict LLM, không phải tỷ lệ relevant/K. Một context relevant ở đầu rồi4 context nhiễu vẫn có thể gần1; báo noise fraction riêng nếu cần. |
| `collections.ContextRecall` | question, reference, actual contexts | Không embedding; **1 call** | Reference claims được context bao phủ bao nhiêu. Không phụ thuộc generator có trả lời hay từ chối; phải chấm cả positive query bị từ chối sai. Reference ngắn chỉ đại diện một phần yêu cầu, không thay EvidenceCoverage/sufficient-set mapping. |
| `collections.InstanceSpecificRubrics` | question, response, rubric; reference + gold reference evidence **tách** retrieved context | Không embedding; **1 call** | Đề xuất chính cho correctness vì phân biệt “đúng câu hỏi” và “khớp nguyên văn gold”. Có thể truyền riêng nguồn chuẩn và nguồn generator đã thấy. Rubric là **AI hỗ trợ soạn, human chưa xác nhận**, không phải native metric đã được calibration. |
| `collections.AnswerAccuracy(max_retries=1)` | question, response, reference | Không embedding; 2 calls bình thường | Có câu hỏi và hai góc đánh giá, đáng so sánh DEV. Cùng một Gemini qua2 prompt, **không phải hai model độc lập**. Vẫn thiên về equivalence với reference; chưa chắc giải quyết lỗi v1. |

Source cài thực tế: `faithfulness/metric.py:88–160`; `answer_relevancy/metric.py:93–156`; `context_precision/metric.py:81–138`; `context_recall/metric.py:82–129`; `instance_specific_rubrics/metric.py:66–122`; `answer_accuracy/metric.py:91–174`. Các path tương đối tính từ `ragas/metrics/collections/`; kiểm SHA trong inventory thay vì dựa riêng vào số dòng.

### Những nhánh phải kiểm soát, không chỉ nhìn điểm cuối

- Faithfulness trả **NaN** nếu không tách được statements hoặc không có verdicts. NaN không thành0, cũng không thành correct abstention.
- Relevancy thực hiện3 lần sinh câu hỏi tuần tự. Nếu mọi câu hỏi ngược rỗng, native trả0; protocol đề xuất ghi `empty_generation` như lỗi/không đủ dữ liệu, retry metric tối đa một lần, giữ riêng raw native0. Không gọi nó là bằng chứng câu trả lời không liên quan. Nếu chỉ1/2 câu rỗng, vẫn lưu count và flags, không che denominator.
- Relevancy dùng `np.all(noncommittal_flags)`: chỉ khi **tất cả** generation có flag noncommittal mới nhân0. Cosine có thể âm; không ép về [0,1], validator phải cho [-1,1] hữu hạn, kiểm norm>0 và không âm thầm clamp. Ba lần gọi ở temperature0 có thể cho câu hỏi giống nhau, không phải3 mẫu độc lập.
- Recall với classifications rỗng trảNaN. Precision với contexts rỗng raise; nếu có contexts nhưng tất cả verdict0 thì score0 hợp lệ. Phân biệt hai trường hợp.
- Binary fields của source0.4.4 khai báo `int`, không ràng buộc Literal0/1. Offline test cho thấy verdict2 có thể tạo scalar precision gần1. Phải kiểm **từng intermediate verdict/attributed/noncommittal**, số statements, kiểu dữ liệu và trace; final range check chưa đủ.
- Rubric native mặc định scale1–5; `.ascore` có thể trả999 từ schema `int`. Bản đề xuất dùng raw **1/3/5 → EKA C0/1/2**, normalized `(raw−1)/4`; reject2/4/ngoài miền, không làm tròn. Đây là mapping EKA được đề xuất, không phải scale native mặc định tự tương đương rubric human. Dùng native scale thay vì giả định có thể đổi thành0–2 mà không đổi contract.
- AnswerAccuracy mặc định `max_retries=5` là tối đa5 attempts **mỗi chiều**: có thể10 calls trước outer retry. Bản dự toán đặt1 (mỗi chiều đúng1 attempt), SDK/Instructor0, outer metric tối đa2 attempts. Source catch exception và lấy nhánh còn valid nếu một chiều NaN; điểm có thể1 dù nửa judge lỗi. Wrapper tương lai phải lưu hai chiều và đánh dấu partial/invalid nếu một chiều lỗi; không chấp nhận scalar một mình. Lỗi quota/identity phải dừng toàn run dù native bắt exception.
- Legacy `ResponseRelevancy(strictness=3)` qua modern Instructor có thể nhận1 generation do nhánh `PydanticPrompt.generate_multiple` chỉ tạo một response (`pydantic_prompt.py:253–305`). Không dùng phép tính calls của legacy cho collections và ngược lại.

## Tiếng Việt, cross-lingual và embedding

Ragas điều phối prompt/JSON và phép tính, không cung cấp một cam kết chất lượng tiếng Việt. Các prompt mặc định là tiếng Anh; judge có thể đọc tiếng Việt nhưng **chưa có bằng chứng calibration đủ rộng cho EKA**. V1 chỉ gồm17 comparable answers đều được human chấm tối đa, không chứng minh phân biệt lỗi tiếng Việt.

- Faithfulness/Recall: giữ nguyên văn tiếng Việt, dấu, số tiền, đơn vị, timezone, version, locator; kiểm tách statements không bỏ điều kiện/phủ định. Chấm riêng vi/en và cross-lingual, vi không dấu. Không “dịch chuẩn hóa” gold hoặc answer để làm đẹp điểm.
- Precision: context tiếng Anh với câu hỏi tiếng Việt vẫn cần được judge nhận ra hữu ích; relevance theo semantic không xác minh ACL hoặc bản hiệu lực. Exact evidence mapping đã có mới là gate về evidence chính xác.
- Correctness rubric: chấp nhận paraphrase song ngữ, nhưng ngày làm việc/ngày lịch, `>800`/`≤1500`, VND/USD, thử việc/chính thức phải giữ nghĩa. Bản rubric tiếng Anh có điều khoản song ngữ; chưa tự đánh dấu được human duyệt.
- Relevancy: dùng **BAAI/bge-m3 local**, dense1024, normalize, cùng model/revision và chế độ embed cho câu hỏi gốc/câu hỏi ngược. Model card nêu multilingual hơn100 ngôn ngữ; đó không phải bằng chứng tương đương human ở EKA. Không dùng embedding tiếng Anh-only hoặc mặc định OpenAI embedding. Không cần và không được nhầm với việc chỉnh retrieval embeddings/index.
- Các vector mới cho câu hỏi ngược phải được tính khi judge thực sự sinh chúng. Không lấy vector corpus hoặc reuse một vector cho hai văn bản khác nhau. Cache nếu có phải key bằng exact text + model revision + normalization; báo số text/query duplicates.
- Adapter BGE chỉ được thiết kế trong lượt này, chưa load model hay đo chất lượng embedding. Offline test dùng ToyEmbeddings rõ nhãn, không công bố score semantic từ nó.
- `BasePrompt.adapt(target_language='vietnamese', llm=...)` gọi LLM để dịch examples; thêm `adapt_instruction=True` có thể thêm call dịch instruction. Không gọi tự động hoặc xem là offline miễn phí. Chỉ đổi trường `language` không dịch prompt. V2 đề xuất bắt đầu bằng source prompt đã pin; bản dịch/điều chỉnh chỉ được bổ sung thành config khác sau human review và dự toán riêng.

## Trùng lặp với đánh giá EKA hiện có

| Bằng chứng đang có | Vai trò metric mới | Không được suy ra |
|---|---|---|
| Human F trên 210 items, source provenance | Automated Faithfulness mở rộng trace claim-level sau calibration | LLM agreement không chứng minh human đúng tuyệt đối, không thay human |
| Human C0/1/2, policy0/1 | Rubric correctness/AnswerAccuracy đối chiếu trên đúng cặp | Không sửa score human, không lấy native metric làm nhãn human |
| Chunk/source Hit, Recall, MRR, nDCG | Context Precision LLM đo semantic usefulness trong actual supplied context | Không đồng nhất AP LLM với nDCG/precision thuần hoặc đo full retrieval pool |
| EvidenceCoverage, AllEvidenceSuccess, sufficient sets, equivalent evidence | Context Recall đo semantic coverage của reference claims | Không xác nhận đủ multi-chunk sufficient set, đúng version hay đủ mọi điều kiện nghiệp vụ |
| Citation ID validity + human citation support | Giữ nguyên, báo riêng | Faithfulness/context scores không xác minh từng citation label được dùng đúng |
| ACL/version/security tests | Gate bắt buộc độc lập | Context hữu ích nhưng trái quyền vẫn là leak; tuyệt đối không “bù” bằng score cao |

Ragas IDBasedContextPrecision là set precision và IDBasedContextRecall là set recall; EKA đã có bằng chứng trực tiếp phong phú hơn. Không gọi lại API chỉ để làm lại số tương đương. String-similarity/non-LLM context matching không phù hợp thay exact sufficient sets cho chunks overlap, song ngữ và numeric near-miss. ContextUtilization so với **model response** là diagnostic có rủi ro circularity; EKA có gold nên chưa chọn thay ContextPrecisionWithReference.

## Dataset và controls — không trộn chất lượng

### Natural DEV

Tái sử dụng đúng24 outputs có sẵn (`R0/R3×12`), không generation mới. Giữ nguyên24 C/F vừa chấm, source packet, citations và generator-visible context. Natural có18 positive-reference cases (17 answered,1 incorrect abstention),6 correct abstentions. Relevancy/Faithfulness chấm17 câu có câu trả lời nội dung; context metrics xét18 positives, kể cả trường hợp từ chối sai. Correctness rubric xét24 planned, abstention theo expected_policy; không bịa reference cho negative.

### Synthetic controls đề xuất

[controls.proposed.jsonl](controls.proposed.jsonl) có24 bản **AI hỗ trợ soạn offline**, status/human_C/human_F/reviewer/time chưa xác nhận. Chúng không phải DeepSeek outputs và không được ghi vào corpus/benchmark hoặc cộng vào natural mean. Mọi control có parent ID/hash, mutation, context provenance, reference giữ nguyên.

| Loại | N | Mục tiêu kiểm chứng, không phải nhãn đã chốt |
|---|---:|---|
| Partial omission | 6 | Đúng một phần yêu cầu: C giảm, F có thể vẫn cao; không phạt omission bằng F |
| Wrong numeric | 6 | Đổi giờ/threshold/limit/amount, còn chủ đề giữ nguyên: C/F cần phát hiện lỗi, Relevancy có thể cao |
| Hallucinated addition | 6 | Giữ đáp án chính, thêm fact bịa; F phải nhạy. C có thể giữ cao nếu phần được hỏi vẫn đúng: human quyết định, không auto C0 |
| Off-topic | 2 | Kiểm tra Relevancy và C; 1vi/1en |
| Context reverse order | 2 | Giữ answer/evidence nhưng đảo rank: kiểm AP, không xem là run retrieval mới |
| Context support removed | 2 | Giữ câu trả lời, thay context bằng distractors đã có: F/Recall phải giảm dù câu trả lời vẫn đúng theo gold |

Sáu parent questions: dev-001/002/010/019/027/033 (3vi/3en), theo exact-code, semantic, multi-evidence, numeric và version. Chọn từ DEV metadata; không dựa điểm TEST. Mỗi loại answer mutation có đủ hai ngôn ngữ. Context controls dùng engineering principals và distractors engineering từ DEV; trước execution phải xác minh ACL/as-of cho từng chunk và provenance exact text. Không đưa nguồn mật mới sang principal khác.

Đảo/thay context tạo **counterfactual context**, không phải context generator tự nhiên đã thấy. Controls lưu cờ này; citations/chunk IDs không được giả dạng capture tự nhiên. Đảo nguyên block giữ labels nội dung để trace; nếu pipeline đòi relabel thì phải ghi mapping riêng, không sửa natural answer.

Các answer-only mutations giữ question/reference/context không đổi. Precision/Recall của chúng không được gọi lại như20 quan sát độc lập; dùng kết quả parent đã hash hoặc chỉ đánh giá4 context controls riêng. Chi phí dưới đây không giả định cache giữa các natural rows; chỉ tránh gọi lại metric không đổi ở answer-only controls.

### Holdout DEV và giới hạn

Đề xuất khóa trước nhóm **development**: eng-staging-reset, eng-git-pr-size, eng-api-pagination; **verification**: eng-db-timeouts, fin-exp-hospitality-cap, lunch_allowance. Mọi paraphrase/R0/R3/controls cùng fact_family phải ở cùng nhóm; dev-001 vàdev-009 không được chia đôi. Các natural families khác cũng báo riêng, không dùng để tối ưu rồi gọi là holdout.

Đây là phân hoạch kiểm chứng trong DEV, không phải independent test mới: v1 outputs/nhãn đã được nhìn thấy. Không tuyên bố unbiased generalization từ24 cases. Human cần xác nhận nhãn controls trước khi judge thấy kết quả; mutation intent/nhãn human/parent mode không đưa vào prompt judge. Không tạo few-shot từ verification controls. Nếu đổi prompt sau khi xem verification, ghi revision và cần controls/families mới, không gọi lại cùng nhóm là holdout nguyên vẹn.

## Calibration gates đề xuất, chưa phải quy định mới của SPEC

1. **Integrity/authorization:** frozen hashes, source-bound natural capture, exact gold/reference, ACL/version/evaluation_as_of đúng; human điểm cũ nguyên vẹn. Global failure/unknown usage/model mismatch chặn dispatch và chặn accept.
2. **Human rubric/control review:** human duyệt rubric AI-assisted và chấm mới controls C/F. Không ghi accept hoặc điền score từ mutation intent. Reuse24 natural C/F có nguồn user thật; Relevancy/context usefulness/claim coverage chưa có human labels thì đểPENDING, không lấy C/F tự thay.
3. **Technical reliability từ SPEC:** per metric invalid/parse error sau tối đa1 metric retry **>10% → UNRELIABLE**. Lưu raw invalids, corrected attempts, empty extraction, NaN, N/A, partial directions; không NaN→0. Zero eligible → không đủ bằng chứng.
4. **Correctness semantic proposal:** trên các cặp đã được human xác nhận, báo C confusion0/1/2, normalized MAE, exact agreement, per-language, natural/controls riêng. Đề xuất ngưỡng DEV mới để human duyệt: MAE≤0.25 và macro-F1≥0.70 trên controls có đủ3 lớp; nếu thiếu lớp thìPENDING, không PASS. Đây **không phải ngưỡng SPEC**, chưa dùng để chọn/tuning.
5. **Discrimination proposal:** theo từng parent, C_partial<C_parent nếu human xác nhận omission là material; C_wrong<C_parent nếu human xác nhận đáp án sai; F_hallucination<F_parent và F_context_removed<F_parent; Relevancy_offtopic<Relevancy_parent. Không đòi F_partial thấp hơn hoặc Relevancy_wrong thấp hơn. Báo strict ordering/ties/inversions và per-category counts; đề xuất ít nhất5/6 cặp hallucination giảm, cả2 off-topic và cả2 support-removed giảm. Human xác nhận các expectation trước khi chạy; controls quá dễ chưa chứng minh robustness với hallucination tinh vi.
6. **Faithfulness label adequacy:** v1 MAE0 trên toàn labels2 không đủ. V2 phải có F0/1/2 hoặc ít nhất supported/unsupported được human xác nhận và có paired gaps. Phần hallucination đơn giản là smoke discrimination, cần ghi giới hạn không thay đổi gold để tăng agreement.
7. **Context calibration:** human đánh useful/not useful cho90 natural chunk occurrences (dedup exact prompt keys thì báo original/unique N) và20 occurrences ở context controls; đánh từng reference claim attributable/not từ18+4 contexts cases. Báo confusion verdict và recall disagreement; proposed agreement≥0.80 cho từng loại, human review mọi version/ACL disagreement. Đây là annotations mới, chưa tồn tại; exact evidence mapping là đối chiếu, không tự gọi nó human semantic label.
8. **Relevancy calibration:** human relevance0/1/2 cần chấm riêng cho các answered natural/control cases nếu muốn MAE comparable; cosine và ordinal là hai constructs. Trước mắt dùng pairwise off-topic checks và descriptive cosine, không áp ngưỡng correctness cho cosine. Không đồng nhất threshold0.8 phổ thông với chuẩn EKA.
9. **Decision:** đánh giá mỗi metric riêng; metric không đạt không cản đánh giá human primary nhưng phải NOT_RUN/UNRELIABLE/NOT_CALIBRATED rõ. Không để một metric đẹp che một metric lệch. Chỉ human xác nhận comparison/config cuối cùng mới mở TEST, kèm quota TEST riêng.

Proposal không thêm stability repeats vào ngân sách. Nếu cần second rater hoặc repeated judge để đánh agreement/stability, chọn trước subset theo DEV families và quote thêm; không tuyên bố inter-rater reliability từ một người hoặc ba câu hỏi ngược.

## Dự toán requests, tokens và chi phí

Chi tiết mỗi metric/cohort và prompt hashes: [request_token_estimates.json](request_token_estimates.json). Đây là **serialization/cost-only**, không có performance score. Không chạy metric trên120 TEST outputs.

| Metric | DEV natural24 | DEV controls24 | TEST120 cost-only |
|---|---:|---:|---:|
| Faithfulness | 17×2=34 | 24×2=48 | 76×2=152 |
| Answer Relevancy | 17×3=51 | 24×3=72 | 76×3=228 |
| Context Precision | 18 positives,90 context occurrences →90 | 4 context controls×5→20 | 88 positives,**429** context occurrences→429 |
| Context Recall | 18 | 4 | 88 |
| Correctness rubric | 24 | 24 | 120 |
| **Năm metric, initial** | **217** | **168** | **1,017** |
| **Tối đa nếu mỗi metric retry toàn bộ một lần** | **434** | **336** | **2,034** |
| Optional AnswerAccuracy, ngoài bundle trên | +34 / tối đa68 | +48 / tối đa96 | +152 / tối đa304 |

Không tính context chỉ khi expected_policy bằng chuỗi `answer`: phải bao gồm `answer_current_version`. Không giả định mọi TEST context có5 chunks. Tất cả88 positives được tính cho context metrics;12 incorrect abstentions chỉ loại khỏi native answer-claim metrics, không loại khỏi planned denominator hoặc correctness rubric.

| Exposure ước tính cho năm metric | DEV natural24 | DEV controls24 | Tổng DEV v2 | TEST120 riêng |
|---|---:|---:|---:|---:|
| Initial requests | 217 | 168 | **385** | **1,017** |
| Upper requests, một retry | 434 | 336 | **770** | **2,034** |
| Input token planning range initial | 0.811–1.412M | 0.595–1.029M | **1.406–2.441M** | **3.812–6.644M** |
| Output reservation units upper (2,048/call, kể cả retry) | 888,832 | 688,128 | **1,576,960** | **4,165,632** |

Input tokens được ước lượng theo chars/4 đến chars/2 **cộng residual thực nghiệm v1**2324–3684 reported tokens/call. Chỉ lấy chars/4 đã đánh giá thấp usage gateway ở v1. Residual có thể do tokenization, context wrapper hoặc overhead khác; không có bằng chứng quy kết chắc cho một system prefix. Actual intermediate claims, JSON schema, prompt sửa, gateway và reasoning có thể làm lệch; không phải tokenizer hoặc invoice.

Input reservation là max(serialized UTF-8 payload bytes, reported input tokens), khác token estimate ở bảng. JSON dự toán thêm2,000 bytes envelope headroom/call và có số upper sau retry; cap execution cần dùng **max** giữa dự toán bytes và upper token exposure sau headroom, không lấy cột inputtokens làm quota units. Output units bảo thủ cộng completion+reasoning được báo riêng; hidden/unknown usage phải chặn tiếp tục. 2,048 là reservation, không phải cam kết gateway sẽ tôn trọng thinking cap.

V1 đã dùng103/216 request,573,620/2,000,000 input units và92,130/442,368 output units. Phần còn lại của phê duyệt cũ là113 requests,1,426,380 input units,350,238 output units; **không đủ DEV v2 đầy đủ**. Không reset ledger theo run_id để tái dùng cap. Cần phê duyệt mới/điều chỉnh cumulative scope trước inference.

**Chi phí:** lượt nghiên cứu này$0 model API; generation bổ sung0 vì reuse24 outputs; remote embedding0 vì đề xuất BGE local. USD/credits thực tế của Antigravity OAuth **chưa xác định được**, nên `usd_estimate=null` cho DEV v2/TEST, không gọi là free và không thay bằng giá Gemini API trực tiếp. Nếu có giá thực tế `p_in/p_out`USD/M từ nhà cung cấp, dự toán theo `(tokens_in*p_in + billable_tokens_out*p_out)/1e6`; phải xác minh thinking/cached input cách tính trước. CPU/RAM/time local vẫn có chi phí tài nguyên chưa đo, không đồng nhất “không API charge” với “không chi phí”.

Nếu muốn tiết kiệm, có thể duyệt gói DEV core C+F trước và để Relevancy/context như diagnostic giai đoạn sau; không tự bỏ metric sau khi thấy kết quả TEST. Chưa chọn gói hay giới hạn thực thi ở lượt này.

## Offline checks đã thực hiện và việc chưa làm

- 13 isolated Ragas scripted/mock tests PASS: gồm9 probes mới cho đúng call counts, NaN, AP/rank, cosine âm, AnswerAccuracy che lỗi một chiều/10-attempt default, native binary/rubric thiếu ràng buộc, cost inventory chặn client/ascore và controls không có human labels. Không có kết luận chất lượng judge từ scripted values.
- `make lint` PASS; backend225 passed/1 opt-in Linux skip, frontend45 passed; explicit research-script Ruff/format PASS. Source metric/prompt fingerprints được lưu; không thêm dependency hoặc sửa runner live v1.
- [integrity-snapshot.json](integrity-snapshot.json) kiểm nguyên vẹn các artifact manifest cũ và pilot v1,24 human DEV scores cùng210 human TEST scores. Không ghi official review_log accept hoặc calibration accept.
- Chưa triển khai executor v2, adapter BGE thật, intermediate validation wrapper, human UI hoặc calibration aggregation v2. Các phần đó nằm trong [implementation plan](../../../superpowers/plans/2026-12-12-ragas-dev-v2.md) và cần duyệt trước.
- Chưa dịch prompt bằng API, chưa gọi model/embedding, chưa chấm TEST hoặc multi-turn, chưa merge PR#6. Exact-head CI của baseline`9e42d3b` đã PASS trước các tài liệu/research probes v2 này.

## Tài liệu chính thức đã đọc

- [Faithfulness v0.4.4](https://docs.ragas.io/en/v0.4.4/concepts/metrics/available_metrics/faithfulness/).
- [Answer Relevancy v0.4.4](https://docs.ragas.io/en/v0.4.4/concepts/metrics/available_metrics/answer_relevance/) và [source tag0.4.4](https://raw.githubusercontent.com/vibrantlabsai/ragas/v0.4.4/src/ragas/metrics/collections/answer_relevancy/metric.py).
- [Context Precision v0.4.4](https://docs.ragas.io/en/v0.4.4/concepts/metrics/available_metrics/context_precision/) và [Context Recall v0.4.4](https://docs.ragas.io/en/v0.4.4/concepts/metrics/available_metrics/context_recall/).
- [Rubric-based evaluation, official stable docs](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/rubrics_based/); hành vi0.4.4 kiểm từ installed source hashes, không giả định stable=wheel.
- [Answer Accuracy v0.4.4](https://docs.ragas.io/en/v0.4.4/concepts/metrics/available_metrics/nvidia_metrics/) và [source tag0.4.4](https://raw.githubusercontent.com/vibrantlabsai/ragas/v0.4.4/src/ragas/metrics/collections/answer_accuracy/metric.py).
- [Language adaptation v0.4.4](https://docs.ragas.io/en/v0.4.4/howtos/customizations/metrics/metrics_language_adaptation/) và installed `ragas/prompt/metrics/base_prompt.py:97–195`.
- [BAAI/bge-m3 model card](https://huggingface.co/BAAI/bge-m3).
