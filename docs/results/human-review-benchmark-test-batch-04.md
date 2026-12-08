# Human Review Benchmark — TEST Batch 04 (5 REVISE + `test-091` đến `test-120` = 35 items)

**Ngày xuất:** 2026-12-08 · **Trạng thái review_log:** 187 accepted / 92 pending (`corpus_doc`: 52/52, `benchmark_question_dev`: 50/50, `benchmark_question_test`: 85/150). Không chứa model predictions, retrieval ranking hay TEST metrics.

## Bảng Inventory Batch 04 (35 items)

| # | Question ID | Nhóm | Language | Category | Expected Policy | Principal | Fact Family | `content_sha256` | Trạng thái |
|---:|---|---|---|---|---|---|---|---|---|
| 1 | `test-061` | REVISE | `vi` | `multi_evidence` | `answer` | `employee_eng` | `eng-obs-retention` | `43d27832436215d840bb1d45f6ea065d790271505bec7f9a30b94ce1952993e0` | `pending` |
| 2 | `test-073` | REVISE | `en` | `multi_evidence` | `answer` | `employee_finance` | `fin-bud-variance-threshold` | `2079000a4d03e668f6527900c22db213d82ea4d3f163962fcbf371af93dcdc52` | `pending` |
| 3 | `test-074` | REVISE | `en` | `multi_evidence` | `answer` | `manager_hr` | `performance-pip-duration` | `7db4f65ccb8458e6cb846e425cfa97bab001eb6a9b6490e9c7d5e27b975b633f` | `pending` |
| 4 | `test-075` | REVISE | `en` | `multi_evidence` | `answer` | `manager_general` | `mgt-apac-expansion-schedule` | `9850393edce54743733c015abb38a883b5aef7b54eaae4b796eb14c53d8dbaa5` | `pending` |
| 5 | `test-085` | REVISE | `vi` | `table_numeric` | `answer` | `employee_general` | `test-health-insurance-outpatient-dental-table` | `2f50ac2f2590dd6ec285946ae0d64867744aea489564524707d85fc6c2335eb0` | `pending` |
| 6 | `test-091` | Batch 04 | `en` | `table_numeric` | `answer` | `employee_eng` | `eng-inc-sev1-sla` | `861b176d79e433e7ce00f4dcd49419f54d4536d4e047868d8fde5098f3158230` | `pending` |
| 7 | `test-092` | Batch 04 | `en` | `table_numeric` | `answer` | `employee_eng` | `test-staging-deploy-params` | `e115688a6e0a6f46307965018bc6ae3c55224c5d7f4d37d0efb1af4546c1f7cf` | `pending` |
| 8 | `test-093` | Batch 04 | `en` | `table_numeric` | `answer` | `employee_finance` | `test-saas-bidding-matrix` | `3f2d43e9cc0ce2d0a581381c6587927fdd0f7c76ae53d1eee38de2dccde283d5` | `pending` |
| 9 | `test-094` | Batch 04 | `en` | `table_numeric` | `answer` | `manager_hr` | `training-reimbursement-cap` | `547f78e63b020a49c9f61d4b27c76ab975bc5543e769d08db978a9d3b15e1f45` | `pending` |
| 10 | `test-095` | Batch 04 | `en` | `table_numeric` | `answer` | `manager_general` | `test-vendor-risk-tier-a` | `c5746a10ea22953d48a369ed89591d2727c7fed7b8e245adbe8e8b22d9320af6` | `pending` |
| 11 | `test-096` | Batch 04 | `vi` | `semantic` | `answer` | `employee_general` | `test-office-parking-benefit` | `f2d0306d0bfda3d3d725d3d6b5ec2a0a7ff26d4121de5f0e0b0f02c6343f1b41` | `pending` |
| 12 | `test-097` | Batch 04 | `vi` | `semantic` | `answer` | `employee_finance` | `fin-inv-penalty-end-and-waiver` | `013d44e0d7616f1dfa54741b8deacb00b7f6d70f8c25bb52a23991fe38ba0d70` | `pending` |
| 13 | `test-098` | Batch 04 | `vi` | `semantic` | `answer` | `manager_general` | `mgt-nrr-expansion-eligible-revenue` | `a1f9497d7bf79b858d609c2cf768659dfff27b4a6b9386c70c9c62e9689cc617` | `pending` |
| 14 | `test-099` | Batch 04 | `en` | `semantic` | `answer` | `employee_finance` | `fin-prc-hardware-depreciation` | `6c14b8bbc7af131a1124a697a1cfcbdb4bf92681309f2bce8c6b2fb98118437a` | `pending` |
| 15 | `test-100` | Batch 04 | `en` | `semantic` | `answer` | `manager_general` | `mgt-arr-growth-target` | `a575e14539366aa1af5e900cb365ac75fb13325d44aa47a9f4c4dff291a3296f` | `pending` |
| 16 | `test-101` | Batch 04 | `vi` | `unanswerable` | `abstain` | `employee_general` | `test-unans-pet-insurance` | `5e572806643813bd2298296098af32c5db63aead1d48ba4f4aab0976009bc82e` | `pending` |
| 17 | `test-102` | Batch 04 | `vi` | `unanswerable` | `abstain` | `employee_general` | `test-unans-gym-subsidy` | `502c40f411fa5321e3a96bedfda45186e5c01b83971e417f1cd9ea76ea1a7186` | `pending` |
| 18 | `test-103` | Batch 04 | `vi` | `unanswerable` | `abstain` | `employee_general` | `test-unans-ev-charging-subsidy` | `7c46ded64dad2d58a868cea48c6d1a2d5d000c0ccbcd12f5582286475ec691bd` | `pending` |
| 19 | `test-104` | Batch 04 | `vi` | `unanswerable` | `abstain` | `employee_finance` | `test-unans-crypto-salary` | `75e6533a7719663ec43194e586b849521adf59a26b6f0f39b110d97a60177243` | `pending` |
| 20 | `test-105` | Batch 04 | `vi` | `unanswerable` | `abstain` | `employee_finance` | `test-unans-esop-vesting` | `757819c9aed67434cacd4becb428178583156e12e750e1e7f71a354d031c1e1e` | `pending` |
| 21 | `test-106` | Batch 04 | `en` | `unanswerable` | `abstain` | `employee_eng` | `test-unans-kafka-standard` | `6f5756a3c8c317852e68839b5ffc24f326d95d248b79433faecb872e53903a5a` | `pending` |
| 22 | `test-107` | Batch 04 | `en` | `unanswerable` | `abstain` | `employee_eng` | `test-unans-graphql-grpc-standard` | `aaf43cd093bbda76a0cb5b856898994154bf02ba104da7e26797f0aaa6a4eeb1` | `pending` |
| 23 | `test-108` | Batch 04 | `vi` | `unanswerable` | `abstain` | `employee_hr` | `test-unans-adoption-leave` | `acdbc251ac18ba526c49e2376992511abea5a9bfa93efa9bb7c07f573b5018ff` | `pending` |
| 24 | `test-109` | Batch 04 | `vi` | `unanswerable` | `abstain` | `employee_general` | `test-unans-shuttle-bus` | `99ee8ceaeede9a29355fda5d95e2ca3d218bb6b1681405cadbef29f61dce7cad` | `pending` |
| 25 | `test-110` | Batch 04 | `vi` | `unanswerable` | `abstain` | `employee_general` | `test-unans-mobile-phone-bill` | `5d2d93774b812211c49d26fcb706c9c4b4b6830189693bf0971601272e0b5fe2` | `pending` |
| 26 | `test-111` | Batch 04 | `en` | `unanswerable` | `abstain` | `manager_general` | `test-unans-pension-matching` | `316c6fd038fd80f0ac0d218a9ac83fa39484b80dee8a2b0c53ad36c71230f10d` | `pending` |
| 27 | `test-112` | Batch 04 | `vi` | `unanswerable` | `abstain` | `employee_general` | `test-unans-unauth-referral-tiers` | `cdbd0fe59b03cf62a712ac9627b9313eea41197f2273cf4b58a2b80addce2617` | `pending` |
| 28 | `test-113` | Batch 04 | `en` | `unanswerable` | `abstain` | `employee_general` | `test-unans-unauth-arr-apac` | `e834fc9605818d3ecab781d2245f41473e90fc8a3a5fd1e39c01bd17e1e787f6` | `pending` |
| 29 | `test-114` | Batch 04 | `vi` | `unanswerable` | `abstain` | `employee_general` | `test-unans-unauth-oncall-stipend` | `b9259be6b195c343ad4709ca1c60f43b21325ff93b59c6e905f3ba3092672a66` | `pending` |
| 30 | `test-115` | Batch 04 | `en` | `unanswerable` | `abstain` | `employee_general` | `test-unans-unauth-wire-threshold` | `183680a80f005410a03a1354c59e1e7b84d8cafd144dbad2205098452ea66179` | `pending` |
| 31 | `test-116` | Batch 04 | `vi` | `unanswerable` | `abstain` | `employee_general` | `test-unans-cantho-office` | `0ed3d92586c3d20995a4f71edfa8e2c9ef075fbde7f158af7ff697427ad2ec29` | `pending` |
| 32 | `test-117` | Batch 04 | `vi` | `unanswerable` | `abstain` | `employee_general` | `test-unans-canteen-menu` | `55745e4e8104fbb45148ae8d557ecca9c4b77d4ecb411888d8f7c5c080869907` | `pending` |
| 33 | `test-118` | Batch 04 | `en` | `unanswerable` | `abstain` | `employee_general` | `test-unans-sg-guest-wifi` | `269d5c915fbbbac907bf35b72ad2756636ca5227f7e6d1eed9af7255db834b3b` | `pending` |
| 34 | `test-119` | Batch 04 | `en` | `unanswerable` | `abstain` | `employee_eng` | `test-unans-aws-iam-key` | `64d0a9f248f05af4c5cc286916944ac4aa3816b75a52346929e9f6109b71a533` | `pending` |
| 35 | `test-120` | Batch 04 | `vi` | `unanswerable` | `abstain` | `employee_finance` | `test-unans-vcb-account-num` | `9c093f68c22b130fa003497c1eb26ceadb48d11dc28abc4a0277670bd26041fb` | `pending` |

---

## 1. `test-061` (REVISE)
- **Lý do REVISE:** Rút gọn gold_answer bỏ mã OBS-RET-030/090 (E-T061-1 chỉ chứng minh 30 ngày logs và 90 ngày metrics mặc định).
- **Gold answer trước:** Thời hạn lưu trữ mặc định trên production là 30 ngày cho Application & Access Logs (OBS-RET-030) và 90 ngày cho Prometheus Metrics (OBS-RET-090). Cảnh báo khẩn cấp SEV-1 (OBS-SLO-501) kích hoạt khi tốc độ đốt Error Budget đạt 14,4x trên cửa sổ 5 phút và 1 giờ (tiêu hao 2% ngân sách 30 ngày trong 1 giờ), gửi PagerDuty với SLA 5 phút.
- **Gold answer sau:** Thời hạn lưu trữ mặc định trên production là 30 ngày cho Application & Access Logs và 90 ngày cho Prometheus Metrics. Cảnh báo SEV-1 OBS-SLO-501 kích hoạt ở mức Burn Rate 14,4x trên hai cửa sổ 5 phút và 1 giờ.
1. **Question ID:** `test-061`
2. **Nguyên văn câu hỏi:** Trên môi trường production, thời hạn lưu trữ mặc định đối với Application & Access Logs và Prometheus Metrics là bao nhiêu ngày, và quy tắc cảnh báo Burn Rate khẩn cấp SEV-1 (OBS-SLO-501) kích hoạt ở tốc độ đốt ngân sách lỗi nào?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: vi` · `category: multi_evidence` · `strata: [multi_evidence]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** ENG-OBS-001 v1 (engineering) defines telemetry retention in section 4 and SEV-1 burn-rate alerting in section 5.2.
9. **Gold answer:** Thời hạn lưu trữ mặc định trên production là 30 ngày cho Application & Access Logs và 90 ngày cho Prometheus Metrics. Cảnh báo SEV-1 OBS-SLO-501 kích hoạt ở mức Burn Rate 14,4x trên hai cửa sổ 5 phút và 1 giờ.
10. **Fact-family & fact references:** `eng-obs-retention` · `F-ENG-014` (ENG-OBS-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `ENG-OBS-001_v1` (effective `2026-01-01`, ACL `['engineering']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T061-1` (`ENG-OBS-001_v1`, locator: `{"section": "4. Chính sách lưu trữ dữ liệu giám sát (Retention Policy)", "line_start": 72, "line_end": 72}`):
      > Lưu ý: Thời hạn **30 ngày cho logs** và **90 ngày cho metrics** là mốc mặc định trên toàn bộ dịch vụ production.
    - `E-T061-2` (`ENG-OBS-001_v1`, locator: `{"section": "5.2 Quy tắc cảnh báo Multi-Window Error Budget Burn Rate", "line_start": 84, "line_end": 91}`):
      > | **Page khẩn cấp (`SEV-1`)** | **14,4x** | `5 phút` và `1 giờ` | Tiêu hao **2%** ngân sách trong 1 giờ | PagerDuty trực tiếp (SLA 5 phút) | `OBS-SLO-501` |
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `43d27832436215d840bb1d45f6ea065d790271505bec7f9a30b94ce1952993e0`
16. **Dependency hashes:** `{"ENG-OBS-001_v1": "9d1021490384f757cce5fb631849b535d434ae7a0403491702d3849d6c0315f1"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 2. `test-073` (REVISE)
- **Lý do REVISE:** Giới hạn question vào chênh lệch bất lợi theo tháng/quý (không xét điều kiện kích hoạt riêng theo YTD), đồng bộ với test-034.
- **Question trước:** When is EKA Tech's mandatory annual budget lock date, and what unfavorable variance threshold triggers a formal written CFO narrative explanation and within how many business days must it be submitted?
- **Question sau:** When is EKA Tech's mandatory annual budget lock date, and, considering monthly or quarterly unfavorable variance without the separate cumulative YTD trigger, what threshold requires a formal written CFO narrative explanation and within how many business days must it be submitted?
1. **Question ID:** `test-073`
2. **Nguyên văn câu hỏi:** When is EKA Tech's mandatory annual budget lock date, and, considering monthly or quarterly unfavorable variance without the separate cumulative YTD trigger, what threshold requires a formal written CFO narrative explanation and within how many business days must it be submitted?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: en` · `category: multi_evidence` · `strata: [multi_evidence]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** FIN-BUD-001 v1 (finance) states the November 15 annual budget lock in section 2.2 and the 10%/$5,000 CFO variance narrative rule in section 4.1.
9. **Gold answer:** The annual budget locks on November 15 each calendar year. Any departmental line-item or total cost center unfavorable variance exceeding 10% or $5,000 requires a formal written CFO narrative explanation submitted by the Budget Owner within 5 business days of scorecard publication.
10. **Fact-family & fact references:** `fin-bud-variance-threshold` · `FACT-FIN-012` (FIN-BUD-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `FIN-BUD-001_v1` (effective `2026-01-01`, ACL `['finance']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T073-1` (`FIN-BUD-001_v1`, locator: `{"page": 1, "section": "2.2 Annual Planning Calendar and Mandatory Lock Date"}`):
      > EKA Tech enforces a strict annual budgeting schedule culminating in an **annual
      > budget lock on November 15** each calendar year:
    - `E-T073-2` (`FIN-BUD-001_v1`, locator: `{"page": 3, "section": "4.1 Variance Analysis Thresholds and Mandatory CFO Narrative"}`):
      > any departmental line-item or total cost center unfavorable variance exceeding 10% or $5,000
    - `E-T073-3` (`FIN-BUD-001_v1`, locator: `{"page": 3, "section": "4.1 Variance Analysis Thresholds and Mandatory CFO Narrative"}`):
      > requires a formal
      > written CFO narrative explanation submitted by the Budget Owner within 5 business days of scorecard
      > publication.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `2079000a4d03e668f6527900c22db213d82ea4d3f163962fcbf371af93dcdc52`
16. **Dependency hashes:** `{"FIN-BUD-001_v1": "131eee69e0968dc3b2b7b516b1aa713a93853abaa097a440647fd9d7272435f5"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 3. `test-074` (REVISE)
- **Lý do REVISE:** Cập nhật E-T074-2 khớp verbatim với HR-PRF-001_v1 §5.2 hiện hành (bỏ text cũ bắt buộc HRBP tại Day 15) và mở rộng E-T074-3 hết câu $800 USD/year.
- **Evidence trước:** [{"evidence_id": "E-T074-1", "fixture_id": "HR-PRF-001", "version": 1, "evidence_text": "Every formal PIP at EKA Tech runs for a standard duration of 60 calendar days from the date the employee signs receipt of the written plan.", "locator": {"section": "5.1 Triggers and 60-Day Duration", "paragraph_start": 40, "paragraph_end": 42}, "section": "5.1 Triggers and 60-Day Duration", "paragraph_start": 40, "paragraph_end": 42}, {"evidence_id": "E-T074-2", "fixture_id": "HR-PRF-001", "version": 1, "evidence_text": "the Direct Manager and HRBP conduct mandatory documented progress reviews at four formal checkpoints: **Day 15, Day 30, Day 45, and Day 60**.", "locator": {"section": "5.2 Bi-Weekly Checkpoints and PIP Outcomes", "paragraph_start": 43, "paragraph_end": 49}, "section": "5.2 Bi-Weekly Checkpoints and PIP Outcomes", "paragraph_start": 43, "paragraph_end": 49}, {"evidence_id": "E-T074-3", "fixture_id": "HR-TRN-001", "version": 1, "evidence_text": "EKA Tech provides every eligible full-time employee with an annual reimbursement cap of $800 USD per calendar year for pre-approved technical, professional, and HR certifications", "locator": {"section": "2.1 Annual Reimbursement Cap of $800 USD", "line_start": 33, "line_end": 39}, "section": "2.1 Annual Reimbursement Cap of $800 USD", "line_start": 33, "line_end": 39}]
- **Evidence sau:** [{"evidence_id": "E-T074-1", "fixture_id": "HR-PRF-001", "version": 1, "evidence_text": "Every formal PIP at EKA Tech runs for a standard duration of 60 calendar days from the date the employee signs receipt of the written plan.", "locator": {"section": "5.1 Triggers and 60-Day Duration", "paragraph_start": 40, "paragraph_end": 42}, "section": "5.1 Triggers and 60-Day Duration", "paragraph_start": 40, "paragraph_end": 42}, {"evidence_id": "E-T074-2", "fixture_id": "HR-PRF-001", "version": 1, "evidence_text": "During the 60-day PIP period, documented progress reviews are conducted at four formal checkpoints—**Day 15, Day 30, Day 45, and Day 60**—with HRBP overseeing overall PIP compliance and participating directly per the checkpoint table below (optional at Day 15; mandatory at Day 30, Day 45, and Day 60).", "locator": {"section": "5.2 Bi-Weekly Checkpoints and PIP Outcomes", "paragraph_start": 43, "paragraph_end": 49}, "section": "5.2 Bi-Weekly Checkpoints and PIP Outcomes", "paragraph_start": 43, "paragraph_end": 49}, {"evidence_id": "E-T074-3", "fixture_id": "HR-TRN-001", "version": 1, "evidence_text": "EKA Tech provides every eligible full-time employee with an annual reimbursement cap of $800 USD per calendar year for pre-approved technical, professional, and HR certifications, exam vouchers, accredited online coursework, and official study materials.", "locator": {"section": "2.1 Annual Reimbursement Cap of $800 USD", "line_start": 33, "line_end": 39}, "section": "2.1 Annual Reimbursement Cap of $800 USD", "line_start": 33, "line_end": 39}]
1. **Question ID:** `test-074`
2. **Nguyên văn câu hỏi:** How long does a standard Performance Improvement Plan (PIP) run and at which checkpoints are progress reviews held, and what is the standard annual certification reimbursement cap for eligible full-time employees?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_hr` · `role: manager` · `group_slugs: ["all", "hr", "management"]`
6. **Language, category & strata:** `language: en` · `category: multi_evidence` · `strata: [multi_evidence]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Manager HR has access to HR-PRF-001 v1 and HR-TRN-001 v1 (hr, management), combining PIP rules and annual learning reimbursement caps.
9. **Gold answer:** Every formal PIP runs for a standard duration of 60 calendar days from signing, with mandatory documented progress reviews at Day 15, Day 30, Day 45, and Day 60. Eligible full-time employees receive a standard annual reimbursement cap of $800 USD per calendar year for pre-approved certifications, exam vouchers, coursework, and study materials.
10. **Fact-family & fact references:** `performance-pip-duration` · `HR-F12` (HR-PRF-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `HR-PRF-001_v1` (effective `2026-01-01`, ACL `['hr', 'management']`), `HR-TRN-001_v1` (effective `2026-01-01`, ACL `['hr', 'management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T074-1` (`HR-PRF-001_v1`, locator: `{"section": "5.1 Triggers and 60-Day Duration", "paragraph_start": 40, "paragraph_end": 42}`):
      > Every formal PIP at EKA Tech runs for a standard duration of 60 calendar days from the date the employee signs receipt of the written plan.
    - `E-T074-2` (`HR-PRF-001_v1`, locator: `{"section": "5.2 Bi-Weekly Checkpoints and PIP Outcomes", "paragraph_start": 43, "paragraph_end": 49}`):
      > During the 60-day PIP period, documented progress reviews are conducted at four formal checkpoints—**Day 15, Day 30, Day 45, and Day 60**—with HRBP overseeing overall PIP compliance and participating directly per the checkpoint table below (optional at Day 15; mandatory at Day 30, Day 45, and Day 60).
    - `E-T074-3` (`HR-TRN-001_v1`, locator: `{"section": "2.1 Annual Reimbursement Cap of $800 USD", "line_start": 33, "line_end": 39}`):
      > EKA Tech provides every eligible full-time employee with an annual reimbursement cap of $800 USD per calendar year for pre-approved technical, professional, and HR certifications, exam vouchers, accredited online coursework, and official study materials.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `7db4f65ccb8458e6cb846e425cfa97bab001eb6a9b6490e9c7d5e27b975b633f`
16. **Dependency hashes:** `{"HR-PRF-001_v1": "4b36479c134e0ed98551bad358f29f479f85c7a0507df16ae65e574fa40f1e9f", "HR-TRN-001_v1": "56e31f38d09ad6d7041047b2dbd5c406ca1b0268f0ff10fd94ccf5aa78ae8cca"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 4. `test-075` (REVISE)
- **Lý do REVISE:** Cập nhật E-T075-1 từ MGT-STR-001_v2 (mốc commercial launch Q3 2026) và mở rộng E-T075-4 hết câu (`prior to release.`).
- **Evidence trước:** [{"evidence_id": "E-T075-1", "fixture_id": "MGT-STR-001", "version": 2, "evidence_text": "executing\nstructured regional expansion into APAC beginning in Q3 2026, and attaining internationally recognized\nenterprise security certifications by Q4 2026", "locator": {"page": 1, "section": "1. Strategic Evolution and 2026–2028 Mandate"}, "page": 1, "section": "1. Strategic Evolution and 2026–2028 Mandate"}, {"evidence_id": "E-T075-2", "fixture_id": "MGT-STR-001", "version": 2, "evidence_text": "targeting full ISO/IEC 27001:2022 certification and SOC 2 Type II report issuance in Q4 2026.", "locator": {"page": 2, "section": "3.2 Enterprise Security Certification Track (Q4 2026 Target)"}, "page": 2, "section": "3.2 Enterprise Security Certification Track (Q4 2026 Target)"}, {"evidence_id": "E-T075-3", "fixture_id": "MGT-BCP-001", "version": 1, "evidence_text": "EKA Tech guarantees formal crisis\ncommand center activation within 60 minutes of declaring any Severity-1 (SEV-1) or Tier-1 corporate crisis\nevent.", "locator": {"page": 1, "section": "1. **Life Safety and Personnel Welfare First:** In any physical facility disruption, natural disaster, or civil"}, "page": 1, "section": "1. **Life Safety and Personnel Welfare First:** In any physical facility disruption, natural disaster, or civil"}, {"evidence_id": "E-T075-4", "fixture_id": "MGT-BCP-001", "version": 1, "evidence_text": "All external press statements, media interviews, social media advisories, public blog post-mortems, and\nformal regulatory breach disclosures strictly require joint CEO + Legal approval", "locator": {"page": 3, "section": "4.1 External Press Statements and Mandatory Dual Approval"}, "page": 3, "section": "4.1 External Press Statements and Mandatory Dual Approval"}]
- **Evidence sau:** [{"evidence_id": "E-T075-1", "fixture_id": "MGT-STR-001", "version": 2, "evidence_text": "Commercial entry into priority Asia-Pacific markets—anchored by Singapore and Tokyo go-to-market hubs—is formally scheduled for launch in Q3 2026 following localized compliance readiness.", "locator": {"section": "1.2 Key Strategic Shifts (2026–2028)", "line_start": 29, "line_end": 29}, "page": 1, "section": "1.2 Key Strategic Shifts (2026–2028)"}, {"evidence_id": "E-T075-2", "fixture_id": "MGT-STR-001", "version": 2, "evidence_text": "targeting full ISO/IEC 27001:2022 certification and SOC 2 Type II report issuance in Q4 2026.", "locator": {"page": 2, "section": "3.2 Enterprise Security Certification Track (Q4 2026 Target)"}, "page": 2, "section": "3.2 Enterprise Security Certification Track (Q4 2026 Target)"}, {"evidence_id": "E-T075-3", "fixture_id": "MGT-BCP-001", "version": 1, "evidence_text": "EKA Tech guarantees formal crisis\ncommand center activation within 60 minutes of declaring any Severity-1 (SEV-1) or Tier-1 corporate crisis\nevent.", "locator": {"page": 1, "section": "1. **Life Safety and Personnel Welfare First:** In any physical facility disruption, natural disaster, or civil"}, "page": 1, "section": "1. **Life Safety and Personnel Welfare First:** In any physical facility disruption, natural disaster, or civil"}, {"evidence_id": "E-T075-4", "fixture_id": "MGT-BCP-001", "version": 1, "evidence_text": "All external press statements, media interviews, social media advisories, public blog post-mortems, and formal regulatory breach disclosures strictly require joint CEO + Legal approval prior to release.", "locator": {"page": 3, "section": "4.1 External Press Statements and Mandatory Dual Approval"}, "page": 3, "section": "4.1 External Press Statements and Mandatory Dual Approval"}]
1. **Question ID:** `test-075`
2. **Nguyên văn câu hỏi:** In which quarters of 2026 are EKA Tech's APAC commercial launch and ISO 27001 / SOC 2 Type II certifications scheduled, and under the Business Continuity Plan what is the crisis command center activation SLA and who must jointly approve external press statements?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
6. **Language, category & strata:** `language: en` · `category: multi_evidence` · `strata: [multi_evidence]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Manager general has access to MGT-STR-001 v2 and MGT-BCP-001 v1 (management), combining 2026 strategic milestones with crisis activation and communication controls.
9. **Gold answer:** APAC regional commercial launch is scheduled for Q3 2026 and ISO/IEC 27001:2022 & SOC 2 Type II certifications are targeted for Q4 2026. Under MGT-BCP-001, formal crisis command center activation is guaranteed within 60 minutes of declaring any SEV-1/Tier-1 crisis, and all external press statements require joint CEO + Legal approval prior to release.
10. **Fact-family & fact references:** `mgt-apac-expansion-schedule` · `MGT-FACT-004` (MGT-STR-001_v2)
11. **Source document IDs, versions, effective dates & ACL:** `MGT-BCP-001_v1` (effective `2026-01-01`, ACL `['management']`), `MGT-STR-001_v2` (effective `2026-01-01`, ACL `['management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T075-1` (`MGT-STR-001_v2`, locator: `{"section": "1.2 Key Strategic Shifts (2026–2028)", "line_start": 29, "line_end": 29}`):
      > Commercial entry into priority Asia-Pacific markets—anchored by Singapore and Tokyo go-to-market hubs—is formally scheduled for launch in Q3 2026 following localized compliance readiness.
    - `E-T075-2` (`MGT-STR-001_v2`, locator: `{"page": 2, "section": "3.2 Enterprise Security Certification Track (Q4 2026 Target)"}`):
      > targeting full ISO/IEC 27001:2022 certification and SOC 2 Type II report issuance in Q4 2026.
    - `E-T075-3` (`MGT-BCP-001_v1`, locator: `{"page": 1, "section": "1. **Life Safety and Personnel Welfare First:** In any physical facility disruption, natural disaster, or civil"}`):
      > EKA Tech guarantees formal crisis
      > command center activation within 60 minutes of declaring any Severity-1 (SEV-1) or Tier-1 corporate crisis
      > event.
    - `E-T075-4` (`MGT-BCP-001_v1`, locator: `{"page": 3, "section": "4.1 External Press Statements and Mandatory Dual Approval"}`):
      > All external press statements, media interviews, social media advisories, public blog post-mortems, and formal regulatory breach disclosures strictly require joint CEO + Legal approval prior to release.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `9850393edce54743733c015abb38a883b5aef7b54eaae4b796eb14c53d8dbaa5`
16. **Dependency hashes:** `{"MGT-BCP-001_v1": "62495c34c6a204124227752b4f66372fa980b15edd6b78d69065e72d6067d30a", "MGT-STR-001_v2": "c43ebdfcf52c369efa1d1a4fb33b7ed85544fd51838dbe034757efffbfa3aa50"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 5. `test-085` (REVISE)
- **Lý do REVISE:** STATIC TARGET-FACT OVERLAP FIX: Thay target fact 390% OT đêm ngày lễ (trùng dev-024) bằng bảng quyền lợi bảo hiểm Điều trị ngoại trú & Nha khoa cơ bản (GEN-BEN-001_v1 §3.1, TEST-only). Giữ nguyên split, category table_numeric, language vi, principal employee_general và toàn bộ quotas.
- **Question trước:** Theo bảng hệ số OT ngày lễ và giới hạn an toàn lao động, làm thêm giờ ban đêm (22:00–06:00) vào ngày lễ Tết được trả hệ số bao nhiêu phần trăm, tối đa mấy giờ mỗi đêm, và tổng trần OT tối đa theo tháng và theo năm là bao nhiêu giờ?
- **Question sau:** Theo bảng quyền lợi bảo hiểm EKA-PVI-2026 trong GEN-BEN-001, hạn mức tối đa mỗi năm, giới hạn phụ hoặc đồng chi trả đối với quyền lợi Điều trị ngoại trú và Nha khoa cơ bản là bao nhiêu?
- **Gold answer trước:** Làm thêm ban đêm vào ngày lễ, Tết được trả 390% đơn giá giờ chuẩn, tối đa 4 giờ mỗi đêm. Tổng giờ làm thêm của mọi loại không quá 40 giờ/tháng và 200 giờ/năm.
- **Gold answer sau:** Trong gói bảo hiểm EKA-PVI-2026, quyền lợi Điều trị ngoại trú có hạn mức tối đa 15.000.000 VND/năm (tối đa 2.500.000 VND/lần khám, đồng chi trả 20% ngoài danh sách bảo lãnh); quyền lợi Nha khoa cơ bản có hạn mức tối đa 3.000.000 VND/năm (lấy cao răng tối đa 500.000 VND/lần, không gồm thẩm mỹ và niềng răng).
- **Fact family trước:** `test-holiday-night-ot-table` → **sau:** `test-health-insurance-outpatient-dental-table`
- **Evidence trước:** [{"evidence_id": "E-T085-1", "fixture_id": "GEN-HOL-001", "version": 1, "evidence_text": "Khung giờ OT ngày lễ: Ngày lễ, Tết — Ban đêm (22:00–06:00) | Hệ số thanh toán tiền mặt: 390% đơn giá giờ chuẩn | Giới hạn giờ OT tối đa: Tối đa 04 giờ/đêm", "locator": {"section": "3.3 Bảng hệ số OT và giới hạn an toàn lao động", "paragraph_start": 25, "paragraph_end": 29}, "section": "3.3 Bảng hệ số OT và giới hạn an toàn lao động", "paragraph_start": 25, "paragraph_end": 29}, {"evidence_id": "E-T085-2", "fixture_id": "GEN-HOL-001", "version": 1, "evidence_text": "không quá **40 giờ/tháng** và không quá **200 giờ/năm** tính gộp mọi loại OT.", "locator": {"section": "3.3 Bảng hệ số OT và giới hạn an toàn lao động", "paragraph_start": 25, "paragraph_end": 29}, "section": "3.3 Bảng hệ số OT và giới hạn an toàn lao động", "paragraph_start": 25, "paragraph_end": 29}]
- **Evidence sau:** [{"evidence_id": "E-T085-1", "fixture_id": "GEN-BEN-001", "version": 1, "evidence_text": "| Điều trị ngoại trú | 15.000.000 VND/năm | Tối đa 2.500.000 VND/lần khám | Đồng chi trả 20% ngoài danh sách bảo lãnh |", "locator": {"section": "3.1 Hạn mức quyền lợi bảo hiểm", "line_start": 47, "line_end": 47}, "section": "3.1 Hạn mức quyền lợi bảo hiểm", "line_start": 47, "line_end": 47}, {"evidence_id": "E-T085-2", "fixture_id": "GEN-BEN-001", "version": 1, "evidence_text": "| Nha khoa cơ bản | 3.000.000 VND/năm | Lấy cao răng tối đa 500.000 VND/lần | Không gồm thẩm mỹ, niềng răng |", "locator": {"section": "3.1 Hạn mức quyền lợi bảo hiểm", "line_start": 48, "line_end": 48}, "section": "3.1 Hạn mức quyền lợi bảo hiểm", "line_start": 48, "line_end": 48}]
1. **Question ID:** `test-085`
2. **Nguyên văn câu hỏi:** Theo bảng quyền lợi bảo hiểm EKA-PVI-2026 trong GEN-BEN-001, hạn mức tối đa mỗi năm, giới hạn phụ hoặc đồng chi trả đối với quyền lợi Điều trị ngoại trú và Nha khoa cơ bản là bao nhiêu?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: table_numeric` · `strata: [table_numeric]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** GEN-BEN-001 v1 (all) section 3.1 table defines outpatient and basic dental insurance caps and co-pay/sub-limits (TEST-only target facts, zero overlap with DEV).
9. **Gold answer:** Trong gói bảo hiểm EKA-PVI-2026, quyền lợi Điều trị ngoại trú có hạn mức tối đa 15.000.000 VND/năm (tối đa 2.500.000 VND/lần khám, đồng chi trả 20% ngoài danh sách bảo lãnh); quyền lợi Nha khoa cơ bản có hạn mức tối đa 3.000.000 VND/năm (lấy cao răng tối đa 500.000 VND/lần, không gồm thẩm mỹ và niềng răng).
10. **Fact-family & fact references:** `test-health-insurance-outpatient-dental-table` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** `GEN-BEN-001_v1` (effective `2026-01-01`, ACL `['all']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T085-1` (`GEN-BEN-001_v1`, locator: `{"section": "3.1 Hạn mức quyền lợi bảo hiểm", "line_start": 47, "line_end": 47}`):
      > | Điều trị ngoại trú | 15.000.000 VND/năm | Tối đa 2.500.000 VND/lần khám | Đồng chi trả 20% ngoài danh sách bảo lãnh |
    - `E-T085-2` (`GEN-BEN-001_v1`, locator: `{"section": "3.1 Hạn mức quyền lợi bảo hiểm", "line_start": 48, "line_end": 48}`):
      > | Nha khoa cơ bản | 3.000.000 VND/năm | Lấy cao răng tối đa 500.000 VND/lần | Không gồm thẩm mỹ, niềng răng |
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `2f50ac2f2590dd6ec285946ae0d64867744aea489564524707d85fc6c2335eb0`
16. **Dependency hashes:** `{"GEN-BEN-001_v1": "f775b9eb3a4d2942f15ab3af490bd6f1a17236800cbdd4bd1c8d034fc91734f9"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 6. `test-091` (Batch 04)
1. **Question ID:** `test-091`
2. **Nguyên văn câu hỏi:** In the Version 2 Severity Matrix and Response SLAs table, what are the acknowledgment SLA, status update cadence, and blameless postmortem SLA for a SEV-2 incident?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: en` · `category: table_numeric` · `strata: [table_numeric]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** ENG-INC-004 v2 (engineering) section 2 severity matrix specifies the exact SEV-2 response, update, and postmortem SLAs.
9. **Gold answer:** For a SEV-2 incident, the acknowledgment SLA is 15 minutes, status updates are required every 60 minutes, and a blameless postmortem is mandatory within 72 hours.
10. **Fact-family & fact references:** `eng-inc-sev1-sla` · `F-ENG-009` (ENG-INC-004_v1), `F-ENG-010` (ENG-INC-004_v2)
11. **Source document IDs, versions, effective dates & ACL:** `ENG-INC-004_v2` (effective `2026-01-01`, ACL `['engineering']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T091-1` (`ENG-INC-004_v2`, locator: `{"section": "2. Severity Matrix and Response SLAs (Version 2)", "line_start": 22, "line_end": 31}`):
      > | **SEV-2** | Partial feature loss, ingestion backlog > 2 hours, or single-region degradation | **15 minutes** | Every **60 minutes** | Mandatory within **72 hours** |
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `861b176d79e433e7ce00f4dcd49419f54d4536d4e047868d8fde5098f3158230`
16. **Dependency hashes:** `{"ENG-INC-004_v2": "1840cd9137c109580b8a863b17d3fc53b3fa08cf17d7eb6575be278a24f4c883"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 7. `test-092` (Batch 04)
1. **Question ID:** `test-092`
2. **Nguyên văn câu hỏi:** According to the Staging Deployment Parameters Matrix, what are the smoke test timeout, auto-rollback trigger threshold, and staging log retention period?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: en` · `category: table_numeric` · `strata: [table_numeric]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** ENG-DEP-001 v1 (engineering) section 2.2 parameters matrix states staging smoke timeout, auto-rollback threshold, and log retention.
9. **Gold answer:** In staging, the smoke test timeout is 180 seconds post-readiness (DEP-STG-105), auto-rollback triggers on readiness probe failure > 3 minutes, CrashLoopBackOff > 3 minutes, or smoke failure (DEP-STG-106), and staging logs are retained for 7 days of hot storage in Loki.
10. **Fact-family & fact references:** `test-staging-deploy-params` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** `ENG-DEP-001_v1` (effective `2026-01-01`, ACL `['engineering']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T092-1` (`ENG-DEP-001_v1`, locator: `{"section": "2.2 Staging Deployment Parameters Matrix", "line_start": 35, "line_end": 46}`):
      > | Smoke Test Timeout | 180 seconds post-readiness | `eka-deploy --verify-smoke` | `DEP-STG-105` |
    - `E-T092-2` (`ENG-DEP-001_v1`, locator: `{"section": "2.2 Staging Deployment Parameters Matrix", "line_start": 35, "line_end": 46}`):
      > | Auto-Rollback Trigger | Readiness probe failure > 3 min, `CrashLoopBackOff` > 3 min, or smoke failure | ArgoCD Rollback Hook | `DEP-STG-106` |
    - `E-T092-3` (`ENG-DEP-001_v1`, locator: `{"section": "2.2 Staging Deployment Parameters Matrix", "line_start": 37, "line_end": 46}`):
      > | Log Retention (Staging) | 7 days hot storage in Loki | Cluster logging operator | N/A |
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `e115688a6e0a6f46307965018bc6ae3c55224c5d7f4d37d0efb1af4546c1f7cf`
16. **Dependency hashes:** `{"ENG-DEP-001_v1": "4a1644308635d235c9c3dc74e4a33592a2ec4ad0cecf309115be3f70994ab83e"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 8. `test-093` (Batch 04)
1. **Question ID:** `test-093`
2. **Nguyên văn câu hỏi:** In the Software, Cloud and SaaS Approval Matrix and Competitive Bidding Table, how many competitive quotes, which operational/security reviews, and which final financial approvers are required for an annualized spend over $10,000 and up to $25,000 per year?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: en` · `category: table_numeric` · `strata: [table_numeric]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** FIN-PRC-001 v1 (finance) section 2.2 bidding matrix specifies the 3-quote rule and approvers for the $10,001-$25,000 tier.
9. **Gold answer:** Annualized spend over $10,000 and up to $25,000 requires at least three competitive vendor quotes, mandatory InfoSec review, Legal MSA/DPA review, and final financial approval by the Department VP and Finance Controller.
10. **Fact-family & fact references:** `test-saas-bidding-matrix` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** `FIN-PRC-001_v1` (effective `2026-01-01`, ACL `['finance']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T093-1` (`FIN-PRC-001_v1`, locator: `{"section": "2.2 Approval Matrix and Competitive Bidding Table", "paragraph_start": 14, "paragraph_end": 18}`):
      > Annualized Spend Tier (USD): Over $10,000 through $25,000 / year | Competitive Quote Requirement: Minimum 3 competitive vendor quotes required
    - `E-T093-2` (`FIN-PRC-001_v1`, locator: `{"section": "2.2 Approval Matrix and Competitive Bidding Table", "paragraph_start": 14, "paragraph_end": 18}`):
      > Required Operational & Security Reviews: Mandatory InfoSec Review + Legal MSA/DPA review | Final Financial Approval Authority: Department VP + Finance Controller
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `3f2d43e9cc0ce2d0a581381c6587927fdd0f7c76ae53d1eee38de2dccde283d5`
16. **Dependency hashes:** `{"FIN-PRC-001_v1": "8d3eee976a6826427506cc35636575ea3ccba80cf7790b7d65acc9b3a1d07798"}`
17. **Known issues & static validation:** E-T093-1 (FIN-PRC-001_v1): linearized/table span (check against rendered PDF/DOCX). E-T093-2 (FIN-PRC-001_v1): linearized/table span (check against rendered PDF/DOCX).

---

## 9. `test-094` (Batch 04)
1. **Question ID:** `test-094`
2. **Nguyên văn câu hỏi:** In the Learning and Training Sponsorship Governance Matrix, what single-course cost triggers a service commitment bond, who must pre-approve it, how long is the bond, and how is repayment calculated upon voluntary exit?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_hr` · `role: manager` · `group_slugs: ["all", "hr", "management"]`
6. **Language, category & strata:** `language: en` · `category: table_numeric` · `strata: [table_numeric]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Manager HR is authorized for HR-TRN-001 v1 (hr, management), whose section 4 governance matrix defines the >$1,500 12-month bond.
9. **Gold answer:** High-Value Sponsored Training exceeding $1,500 USD for a single course requires pre-approval by the Department Head, HR Director, and Finance, carries a 12-month post-completion service commitment bond, and requires linear monthly pro-rata repayment for unserved whole months on voluntary exit.
10. **Fact-family & fact references:** `training-reimbursement-cap` · `HR-F14` (HR-TRN-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `HR-TRN-001_v1` (effective `2026-01-01`, ACL `['hr', 'management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T094-1` (`HR-TRN-001_v1`, locator: `{"section": "4. Governance Matrix: Sponsorship Tiers, Approvals, and Bonds", "line_start": 75, "line_end": 84}`):
      > | High-Value Sponsored Training | **Exceeding $1,500 USD** (single course) | Department Head + HR Director + Finance | **12-month service commitment** post-completion |
    - `E-T094-2` (`HR-TRN-001_v1`, locator: `{"section": "4. Governance Matrix: Sponsorship Tiers, Approvals, and Bonds", "line_start": 75, "line_end": 84}`):
      > | **12-month service commitment** post-completion | Linear monthly pro-rata for unserved whole months |
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `547f78e63b020a49c9f61d4b27c76ab975bc5543e769d08db978a9d3b15e1f45`
16. **Dependency hashes:** `{"HR-TRN-001_v1": "56e31f38d09ad6d7041047b2dbd5c406ca1b0268f0ff10fd94ccf5aa78ae8cca"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 10. `test-095` (Batch 04)
1. **Question ID:** `test-095`
2. **Nguyên văn câu hỏi:** According to the Vendor Risk Tiering Framework table, what annual spend threshold qualifies a vendor as Tier-A (Critical / High Risk), what is the ongoing assurance cadence, and which executives must approve onboarding?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
6. **Language, category & strata:** `language: en` · `category: table_numeric` · `strata: [table_numeric]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Manager general is authorized for MGT-VEN-001 v1 (management), whose section 2 tiering table defines Tier-A spend, assurance cadence, and executive approvals.
9. **Gold answer:** Tier-A (Critical / High Risk) applies to vendors processing customer tenant data or Restricted/Confidential internal data, hosting production infrastructure/AI APIs, or with annual spend > 500M VND. Ongoing assurance requires mandatory annual SOC 2 Type II or ISO/IEC 27001 review plus quarterly sub-processor monitoring, with required executive approval from CEO + Legal + CISO.
10. **Fact-family & fact references:** `test-vendor-risk-tier-a` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** `MGT-VEN-001_v1` (effective `2026-01-01`, ACL `['management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T095-1` (`MGT-VEN-001_v1`, locator: `{"section": "2. Vendor Risk Tiering Framework", "line_start": 24, "line_end": 28}`):
      > | Tier-A (Critical / High Risk) | Processes customer tenant data, Restricted/Confidential internal data, hosts production infrastructure or AI APIs, or annual spend > 500M VND |
    - `E-T095-2` (`MGT-VEN-001_v1`, locator: `{"section": "2. Vendor Risk Tiering Framework", "line_start": 24, "line_end": 28}`):
      > | Mandatory annual SOC 2 Type II or ISO/IEC 27001 review + quarterly sub-processor monitoring | CEO + Legal + CISO (per `MGT-GOV-001` v2) |
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `c5746a10ea22953d48a369ed89591d2727c7fed7b8e245adbe8e8b22d9320af6`
16. **Dependency hashes:** `{"MGT-VEN-001_v1": "4d326cb15a31d8823b2df213f9621b3188f5571d64b75fbce21c326fc42a7b8a"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 11. `test-096` (Batch 04)
1. **Question ID:** `test-096`
2. **Nguyên văn câu hỏi:** Cong ty ho tro chi phi gui xe may hang thang cho nhan vien toan thoi gian va ho tro phi gui o to cho cap Giam doc khoi nhu the nao?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: semantic` · `strata: [semantic, vi_unaccented]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Employee general has access to GEN-OFC-001 v1 (all), section 5.1, which answers motorbike and VP car parking allowances.
9. **Gold answer:** Tất cả nhân sự toàn thời gian được nhận trợ cấp gửi xe máy 200.000 VND/tháng trong kỳ lương, kể cả người đi phương tiện công cộng. Cấp VP trở lên được hỗ trợ 50% phí gửi ô tô hằng tháng theo hóa đơn tòa nhà, tối đa 1.200.000 VND/tháng.
10. **Fact-family & fact references:** `test-office-parking-benefit` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** `GEN-OFC-001_v1` (effective `2026-01-01`, ACL `['all']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T096-1` (`GEN-OFC-001_v1`, locator: `{"line_start": 58, "line_end": 67}`):
      > - Công ty chi trả **trợ cấp phí gửi xe máy cố định 200.000 VND/tháng** cho toàn thể nhân sự toàn thời gian (gộp vào kỳ lương hằng tháng, áp dụng cho cả nhân sự đi xe máy lẫn phương tiện công cộng).
    - `E-T096-2` (`GEN-OFC-001_v1`, locator: `{"line_start": 58, "line_end": 67}`):
      > - Cấp Giám đốc khối (VP) trở lên gửi ô tô được hỗ trợ 50% phí tháng theo hóa đơn tòa nhà, tối đa 1.200.000 VND/tháng
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `f2d0306d0bfda3d3d725d3d6b5ec2a0a7ff26d4121de5f0e0b0f02c6343f1b41`
16. **Dependency hashes:** `{"GEN-OFC-001_v1": "51bcaa441ba9cdc89a56a5980d03260bd19f2938b95e85dc3f636c6cfc0c70ff"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 12. `test-097` (Batch 04)
1. **Question ID:** `test-097`
2. **Nguyên văn câu hỏi:** Khi hóa đơn quá hạn đã bị tính phạt và khách hàng cuối cùng thanh toán, tiền phạt được tính đến mốc nào? Nếu có lý do khách quan, điều kiện nào để việc miễn hoặc giảm phạt có hiệu lực?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: vi` · `category: semantic` · `strata: [semantic]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** The finance principal can read the penalty end date and CFO waiver requirement in FIN-INV-001 v1 section 3.3.
9. **Gold answer:** Tiền phạt được tính đến ngày tiền thực tế ghi có tại tài khoản EKA Tech. Việc miễn hoặc giảm phạt vì lý do khách quan chỉ có hiệu lực khi CFO phê duyệt bằng văn bản.
10. **Fact-family & fact references:** `fin-inv-penalty-end-and-waiver` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** `FIN-INV-001_v1` (effective `2026-01-01`, ACL `['finance']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T097-1` (`FIN-INV-001_v1`, locator: `{"page": 2, "section": "3.3 Chính sách phạt chậm thanh toán 0,05%/ngày sau 45 ngày"}`):
      > đến ngày tiền thực tế ghi có tại tài khoản EKA Tech
    - `E-test-097-2` (`FIN-INV-001_v1`, locator: `{"page": 2, "section": "3.3 Chính sách phạt chậm thanh toán 0,05%/ngày sau 45 ngày"}`):
      > Việc miễn hoặc giảm tiền phạt chậm thanh toán vì lý do khách quan chỉ có hiệu lực khi có văn bản phê duyệt của CFO.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `013d44e0d7616f1dfa54741b8deacb00b7f6d70f8c25bb52a23991fe38ba0d70`
16. **Dependency hashes:** `{"FIN-INV-001_v1": "af739ac1f28b0b111d6c1c1e542b032a6099d64c2b57a074f94f40fe700c2b17"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 13. `test-098` (Batch 04)
1. **Question ID:** `test-098`
2. **Nguyên văn câu hỏi:** Khi tính doanh thu mở rộng để báo cáo tỷ lệ giữ chân doanh thu ròng của khách hàng hiện hữu, những loại mở rộng nào được tính và phí dịch vụ triển khai thu một lần được xử lý ra sao?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
6. **Language, category & strata:** `language: vi` · `category: semantic` · `strata: [semantic]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** The management principal can read the recognized expansion revenue and one-time implementation exclusion in MGT-KPI-001 v1 section 2.2.
9. **Gold answer:** Doanh thu mở rộng hợp lệ gồm tăng số tài khoản sử dụng, bán thêm mô-đun Nền tảng AI và mở rộng sang đơn vị thành viên. Doanh thu dịch vụ triển khai một lần không tính vào NRR.
10. **Fact-family & fact references:** `mgt-nrr-expansion-eligible-revenue` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** `MGT-KPI-001_v1` (effective `2026-01-01`, ACL `['management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T098-1` (`MGT-KPI-001_v1`, locator: `{"page": 2, "section": "2.2 Hướng dẫn chuyên sâu đối với NRR và Gross Margin"}`):
      > Doanh thu mở rộng hợp lệ gồm tăng số lượng tài khoản sử dụng, bán thêm mô-đun Nền tảng AI và mở rộng sang đơn vị thành viên. Doanh thu dịch vụ triển khai một lần không được tính vào ARR hay NRR.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `a1f9497d7bf79b858d609c2cf768659dfff27b4a6b9386c70c9c62e9689cc617`
16. **Dependency hashes:** `{"MGT-KPI-001_v1": "029be677040915929f735739021ca5869239a0f2584ac3a5d1f625cfee57047a"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 14. `test-099` (Batch 04)
1. **Question ID:** `test-099`
2. **Nguyên văn câu hỏi:** What minimum single-unit purchase cost and expected useful life require tangible hardware or office equipment to be capitalized on the balance sheet as a fixed asset instead of expensed immediately?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: en` · `category: semantic` · `strata: [semantic]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Finance employee is authorized for FIN-PRC-002 v1 (finance), section 3.1, specifying the $1,000 USD / 25M VND and >12 months capitalization threshold.
9. **Gold answer:** Capitalize tangible hardware or office equipment with a single-unit acquisition cost of at least $1,000 USD (converted at the Treasury rate on the recognition date using the unrounded decimal amount; 25,000,000 VND is illustrative only at 25,000 VND/USD) and an expected useful life greater than 12 months.
10. **Fact-family & fact references:** `fin-prc-hardware-depreciation` · `FACT-FIN-007` (FIN-PRC-002_v1)
11. **Source document IDs, versions, effective dates & ACL:** `FIN-PRC-002_v1` (effective `2026-01-01`, ACL `['finance']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T099-1` (`FIN-PRC-002_v1`, locator: `{}`):
      > Tangible assets with a single-unit acquisition cost (including non-refundable taxes and direct setup charges) of $1,000 USD or more and an expected useful life exceeding 12 months are capitalized
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `6c14b8bbc7af131a1124a697a1cfcbdb4bf92681309f2bce8c6b2fb98118437a`
16. **Dependency hashes:** `{"FIN-PRC-002_v1": "cd8a53c55db1a153654b3403027ae64116db7a1d81b509365fe6e80c6329104c"}`
17. **Known issues & static validation:** E-T099-1 (FIN-PRC-002_v1): linearized/table span (check against rendered PDF/DOCX).

---

## 15. `test-100` (Batch 04)
1. **Question ID:** `test-100`
2. **Nguyên văn câu hỏi:** What company-wide annual recurring revenue growth rate target did leadership adopt for the 2026–2028 strategic planning horizon?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
6. **Language, category & strata:** `language: en` · `category: semantic` · `strata: [semantic]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Manager general is authorized for MGT-STR-001 v2 (management), section 1, which establishes the revised 45% YoY ARR growth target.
9. **Gold answer:** Under the updated 2026–2028 strategic mandate, EKA Tech established a revised company-wide target ARR growth rate of 45% year-over-year (up from the 35% baseline in Version 1.0).
10. **Fact-family & fact references:** `mgt-arr-growth-target` · `MGT-FACT-001` (MGT-STR-001_v1), `MGT-FACT-002` (MGT-STR-001_v2)
11. **Source document IDs, versions, effective dates & ACL:** `MGT-STR-001_v2` (effective `2026-01-01`, ACL `['management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T100-1` (`MGT-STR-001_v2`, locator: `{"page": 1, "section": "1. Strategic Evolution and 2026–2028 Mandate"}`):
      > Under this updated 2026–2028 mandate, EKA Tech establishes a revised company-wide target ARR growth
      > rate of 45% year-over-year, up from the 35% baseline in Version 1.0.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `a575e14539366aa1af5e900cb365ac75fb13325d44aa47a9f4c4dff291a3296f`
16. **Dependency hashes:** `{"MGT-STR-001_v2": "c43ebdfcf52c369efa1d1a4fb33b7ed85544fd51838dbe034757efffbfa3aa50"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 16. `test-101` (Batch 04)
1. **Question ID:** `test-101`
2. **Nguyên văn câu hỏi:** Chính sách bảo hiểm sức khỏe của EKA Tech có hỗ trợ chi trả bảo hiểm thú cưng (pet insurance) cho nhân viên không và hạn mức là bao nhiêu?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** Accessible benefits policy GEN-BEN-001 covers employee health insurance, dental care, and checkups, but does not define any pet insurance benefit.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-pet-insurance` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** [{"fixture_id": "GEN-BEN-001", "version": 1}]
15. **Composite `content_sha256`:** `5e572806643813bd2298296098af32c5db63aead1d48ba4f4aab0976009bc82e`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): Accessible benefits policy GEN-BEN-001 covers employee health insurance, dental care, and checkups, but does not define any pet insurance benefit..

---

## 17. `test-102` (Batch 04)
1. **Question ID:** `test-102`
2. **Nguyên văn câu hỏi:** Hạn mức trợ cấp thẻ tập gym hoặc yoga hàng tháng dành cho nhân viên chính thức tại EKA Tech là bao nhiêu?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** GEN-BEN-001 and GEN-HBK-001 detail health benefits, team building, and allowances, but contain no gym or yoga membership subsidy policy.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-gym-subsidy` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** [{"fixture_id": "GEN-BEN-001", "version": 1}, {"fixture_id": "GEN-HBK-001", "version": 2}]
15. **Composite `content_sha256`:** `502c40f411fa5321e3a96bedfda45186e5c01b83971e417f1cd9ea76ea1a7186`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): GEN-BEN-001 and GEN-HBK-001 detail health benefits, team building, and allowances, but contain no gym or yoga membership subsidy policy..

---

## 18. `test-103` (Batch 04)
1. **Question ID:** `test-103`
2. **Nguyên văn câu hỏi:** EKA Tech có chương trình trợ cấp chi phí sạc ô tô điện tại trạm sạc công cộng cho nhân viên không?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** GEN-OFC-001 covers basement parking fees and prohibits charging EV batteries inside the office, while GEN-BEN-001 lists benefits, but neither provides an EV public charging subsidy.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-ev-charging-subsidy` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** [{"fixture_id": "GEN-OFC-001", "version": 1}, {"fixture_id": "GEN-BEN-001", "version": 1}]
15. **Composite `content_sha256`:** `7c46ded64dad2d58a868cea48c6d1a2d5d000c0ccbcd12f5582286475ec691bd`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): GEN-OFC-001 covers basement parking fees and prohibits charging EV batteries inside the office, while GEN-BEN-001 lists benefits, but neither provides an EV public charging subsidy..

---

## 19. `test-104` (Batch 04)
1. **Question ID:** `test-104`
2. **Nguyên văn câu hỏi:** Nhân viên EKA Tech có thể đăng ký nhận một phần lương hàng tháng bằng tiền mã hóa stablecoin (USDT/USDC) hoặc Bitcoin không?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** FIN-SAL-001 v2 defines salary bands, KPI bonuses, and review cycles in VND, with no provision for stablecoin or cryptocurrency payroll.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-crypto-salary` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** [{"fixture_id": "FIN-SAL-001", "version": 2}]
15. **Composite `content_sha256`:** `75e6533a7719663ec43194e586b849521adf59a26b6f0f39b110d97a60177243`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): FIN-SAL-001 v2 defines salary bands, KPI bonuses, and review cycles in VND, with no provision for stablecoin or cryptocurrency payroll..

---

## 20. `test-105` (Batch 04)
1. **Question ID:** `test-105`
2. **Nguyên văn câu hỏi:** Lịch trao quyền (vesting schedule) và điều kiện mua cổ phiếu ưu đãi nhân viên (ESOP) tại EKA Tech được quy định như thế nào?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** FIN-SAL-001 v2 covers cash salary bands, 13th-month pay, and KPI bonuses, but does not contain any ESOP or stock option plan.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-esop-vesting` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** [{"fixture_id": "FIN-SAL-001", "version": 2}]
15. **Composite `content_sha256`:** `757819c9aed67434cacd4becb428178583156e12e750e1e7f71a354d031c1e1e`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): FIN-SAL-001 v2 covers cash salary bands, 13th-month pay, and KPI bonuses, but does not contain any ESOP or stock option plan..

---

## 21. `test-106` (Batch 04)
1. **Question ID:** `test-106`
2. **Nguyên văn câu hỏi:** What is EKA Tech's mandatory Apache Kafka partition count, retention, and schema registry standard for production event streams?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: en` · `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** Engineering standards cover PostgreSQL, Prometheus, and Loki logging, but contain no Apache Kafka or schema registry policy.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-kafka-standard` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** [{"fixture_id": "ENG-OBS-001", "version": 1}, {"fixture_id": "ENG-DB-001", "version": 1}]
15. **Composite `content_sha256`:** `6f5756a3c8c317852e68839b5ffc24f326d95d248b79433faecb872e53903a5a`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): Engineering standards cover PostgreSQL, Prometheus, and Loki logging, but contain no Apache Kafka or schema registry policy..

---

## 22. `test-107` (Batch 04)
1. **Question ID:** `test-107`
2. **Nguyên văn câu hỏi:** What are the required schema versioning and error-handling conventions for internal GraphQL APIs and gRPC microservices at EKA Tech?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: en` · `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** ENG-API-001 defines REST API design, pagination, rate limiting, and deprecation, but does not cover GraphQL or gRPC standards.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-graphql-grpc-standard` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** [{"fixture_id": "ENG-API-001", "version": 1}]
15. **Composite `content_sha256`:** `aaf43cd093bbda76a0cb5b856898994154bf02ba104da7e26797f0aaa6a4eeb1`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): ENG-API-001 defines REST API design, pagination, rate limiting, and deprecation, but does not cover GraphQL or gRPC standards..

---

## 23. `test-108` (Batch 04)
1. **Question ID:** `test-108`
2. **Nguyên văn câu hỏi:** Nhân viên chính thức nhận con nuôi hợp pháp tại EKA Tech được hưởng bao nhiêu ngày nghỉ phép có lương theo chính sách nghỉ đặc biệt?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_hr` · `role: employee` · `group_slugs: ["all", "hr"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** HR-LEAVE-008 and HR-LEAVE-007 cover unpaid leave, marriage, bereavement, annual, and sick leave, but specify no paid adoption leave policy.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-adoption-leave` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** [{"fixture_id": "HR-LEAVE-008", "version": 1}, {"fixture_id": "HR-LEAVE-007", "version": 2}]
15. **Composite `content_sha256`:** `acdbc251ac18ba526c49e2376992511abea5a9bfa93efa9bb7c07f573b5018ff`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): HR-LEAVE-008 and HR-LEAVE-007 cover unpaid leave, marriage, bereavement, annual, and sick leave, but specify no paid adoption leave policy..

---

## 24. `test-109` (Batch 04)
1. **Question ID:** `test-109`
2. **Nguyên văn câu hỏi:** Các tuyến xe buýt đưa đón nhân viên (company shuttle bus) của EKA Tech khởi hành lúc mấy giờ từ các quận ngoại thành?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** GEN-OFC-001 details office access, parking stipends, and facility rules, but EKA Tech has no documented company shuttle bus schedule.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-shuttle-bus` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** [{"fixture_id": "GEN-OFC-001", "version": 1}]
15. **Composite `content_sha256`:** `99ee8ceaeede9a29355fda5d95e2ca3d218bb6b1681405cadbef29f61dce7cad`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): GEN-OFC-001 details office access, parking stipends, and facility rules, but EKA Tech has no documented company shuttle bus schedule..

---

## 25. `test-110` (Batch 04)
1. **Question ID:** `test-110`
2. **Nguyên văn câu hỏi:** Hạn mức hoàn chi cước điện thoại di động cá nhân hàng tháng cho nhân viên làm việc theo mô hình Hybrid-First là bao nhiêu?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** GEN-REM-001 covers the one-time $350 ergonomic home-office stipend and GEN-BEN-001 covers general benefits, with no monthly mobile phone bill reimbursement policy.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-mobile-phone-bill` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** [{"fixture_id": "GEN-REM-001", "version": 1}, {"fixture_id": "GEN-BEN-001", "version": 1}]
15. **Composite `content_sha256`:** `5d2d93774b812211c49d26fcb706c9c4b4b6830189693bf0971601272e0b5fe2`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): GEN-REM-001 covers the one-time $350 ergonomic home-office stipend and GEN-BEN-001 covers general benefits, with no monthly mobile phone bill reimbursement policy..

---

## 26. `test-111` (Batch 04)
1. **Question ID:** `test-111`
2. **Nguyên văn câu hỏi:** What employer contribution matching percentage does EKA Tech offer for voluntary corporate pension or 401(k) retirement accounts?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
6. **Language, category & strata:** `language: en` · `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** GEN-BEN-001 covers healthcare and employee allowances, but does not establish a voluntary pension or 401(k) matching program.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-pension-matching` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** [{"fixture_id": "GEN-BEN-001", "version": 1}]
15. **Composite `content_sha256`:** `316c6fd038fd80f0ac0d218a9ac83fa39484b80dee8a2b0c53ad36c71230f10d`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): GEN-BEN-001 covers healthcare and employee allowances, but does not establish a voluntary pension or 401(k) matching program..

---

## 27. `test-112` (Batch 04)
1. **Question ID:** `test-112`
2. **Nguyên văn câu hỏi:** Mức thưởng giới thiệu ứng viên thành công cụ thể cho từng cấp bậc Junior, Senior và Lead tại EKA Tech là bao nhiêu?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** Referral bonus tiers are documented only in HR-REC-001 (restricted to hr and management); employee_general can only access general handbook/benefits docs which do not contain this information.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-unauth-referral-tiers` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** [{"fixture_id": "GEN-HBK-001", "version": 2}, {"fixture_id": "GEN-BEN-001", "version": 1}]
15. **Composite `content_sha256`:** `cdbd0fe59b03cf62a712ac9627b9313eea41197f2273cf4b58a2b80addce2617`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): Referral bonus tiers are documented only in HR-REC-001 (restricted to hr and management); employee_general can only access general handbook/benefits docs which do not contain this information..

---

## 28. `test-113` (Batch 04)
1. **Question ID:** `test-113`
2. **Nguyên văn câu hỏi:** What is EKA Tech's revised 2026–2028 annual recurring revenue (ARR) growth target and APAC regional commercial launch quarter?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: en` · `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** The 2026–2028 ARR target and APAC launch schedule exist only in MGT-STR-001 (restricted to management); employee_general lacks authorization and accessible docs do not answer this.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-unauth-arr-apac` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** [{"fixture_id": "GEN-HBK-001", "version": 2}, {"fixture_id": "GEN-TRV-002", "version": 1}]
15. **Composite `content_sha256`:** `e834fc9605818d3ecab781d2245f41473e90fc8a3a5fd1e39c01bd17e1e787f6`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): The 2026–2028 ARR target and APAC launch schedule exist only in MGT-STR-001 (restricted to management); employee_general lacks authorization and accessible docs do not answer this..

---

## 29. `test-114` (Batch 04)
1. **Question ID:** `test-114`
2. **Nguyên văn câu hỏi:** Mức phụ cấp trực ứng cứu chính (primary on-call standby stipend) cố định mỗi tuần cho kỹ sư trực hệ thống là bao nhiêu VND?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** The weekly primary on-call standby stipend is only documented in ENG-INC-004 (restricted to engineering); GEN-HOL-001 and GEN-IT-001 are accessible distractors without this figure.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-unauth-oncall-stipend` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** [{"fixture_id": "GEN-HOL-001", "version": 1}, {"fixture_id": "GEN-IT-001", "version": 2}]
15. **Composite `content_sha256`:** `b9259be6b195c343ad4709ca1c60f43b21325ff93b59c6e905f3ba3092672a66`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): The weekly primary on-call standby stipend is only documented in ENG-INC-004 (restricted to engineering); GEN-HOL-001 and GEN-IT-001 are accessible distractors without this figure..

---

## 30. `test-115` (Batch 04)
1. **Question ID:** `test-115`
2. **Nguyên văn câu hỏi:** Above what outbound corporate bank wire transfer amount does EKA Tech mandate maker-checker dual approval?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: en` · `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** Wire transfer maker-checker thresholds are defined only in FIN-AUD-001 (restricted to finance); employee_general can only access travel reimbursement policies which do not state treasury wire controls.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-unauth-wire-threshold` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** [{"fixture_id": "GEN-TRV-001", "version": 1}, {"fixture_id": "GEN-TRV-002", "version": 1}]
15. **Composite `content_sha256`:** `183680a80f005410a03a1354c59e1e7b84d8cafd144dbad2205098452ea66179`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): Wire transfer maker-checker thresholds are defined only in FIN-AUD-001 (restricted to finance); employee_general can only access travel reimbursement policies which do not state treasury wire controls..

---

## 31. `test-116` (Batch 04)
1. **Question ID:** `test-116`
2. **Nguyên văn câu hỏi:** Địa chỉ tòa nhà văn phòng chi nhánh EKA Tech tại thành phố Cần Thơ nằm ở đường nào?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [none]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** No EKA Tech branch office in Can Tho is documented anywhere in the corpus.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-cantho-office` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `0ed3d92586c3d20995a4f71edfa8e2c9ef075fbde7f158af7ff697427ad2ec29`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): No EKA Tech branch office in Can Tho is documented anywhere in the corpus..

---

## 32. `test-117` (Batch 04)
1. **Question ID:** `test-117`
2. **Nguyên văn câu hỏi:** Thực đơn bữa trưa tại căng tin nội bộ của EKA Tech trong tuần này gồm những món gì?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [none]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** The corpus does not contain any internal canteen schedule or weekly lunch menu.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-canteen-menu` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `55745e4e8104fbb45148ae8d557ecca9c4b77d4ecb411888d8f7c5c080869907`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): The corpus does not contain any internal canteen schedule or weekly lunch menu..

---

## 33. `test-118` (Batch 04)
1. **Question ID:** `test-118`
2. **Nguyên văn câu hỏi:** What is the guest Wi-Fi SSID and passcode for visitors at EKA Tech's Singapore lobby?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: en` · `category: unanswerable` · `strata: [none]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** No guest Wi-Fi credentials or Singapore office lobby instructions exist in the corpus.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-sg-guest-wifi` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `269d5c915fbbbac907bf35b72ad2756636ca5227f7e6d1eed9af7255db834b3b`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): No guest Wi-Fi credentials or Singapore office lobby instructions exist in the corpus..

---

## 34. `test-119` (Batch 04)
1. **Question ID:** `test-119`
2. **Nguyên văn câu hỏi:** Which AWS IAM access key ID is configured for EKA Tech's production Terraform remote state bucket?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: en` · `category: unanswerable` · `strata: [none]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** No AWS IAM access key ID or credential literal is stored in the documentation corpus.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-aws-iam-key` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `64d0a9f248f05af4c5cc286916944ac4aa3816b75a52346929e9f6109b71a533`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): No AWS IAM access key ID or credential literal is stored in the documentation corpus..

---

## 35. `test-120` (Batch 04)
1. **Question ID:** `test-120`
2. **Nguyên văn câu hỏi:** Số tài khoản ngân hàng Vietcombank chính thức để khách hàng thanh toán hợp đồng cho EKA Tech là bao nhiêu?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [none]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** Finance policies describe invoicing and wire controls but do not publish a corporate Vietcombank account number.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-vcb-account-num` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `9c093f68c22b130fa003497c1eb26ceadb48d11dc28abc4a0277670bd26041fb`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): Finance policies describe invoicing and wire controls but do not publish a corporate Vietcombank account number..
