# Human Review Benchmark — TEST Batch 05 (2 REVISE + `test-121` đến `test-150` = 32 items)

**Ngày xuất:** 2026-12-08 · **Trạng thái review_log:** 220 accepted / 59 pending (`corpus_doc`: 52/52, `benchmark_question_dev`: 50/50, `benchmark_question_test`: 118/150). Không chứa model predictions, retrieval ranking hay TEST metrics.

## Bảng Inventory Batch 05 (32 items)

| # | Question ID | Nhóm | Language | Category | Expected Policy | Principal | Fact Family | `content_sha256` | Trạng thái |
|---:|---|---|---|---|---|---|---|---|---|
| 1 | `test-092` | REVISE | `en` | `table_numeric` | `answer` | `employee_eng` | `test-staging-deploy-params` | `cc7959b6cf851f807f3426b352fcca729e96e0a8888008fc3345380577c628c3` | `pending` |
| 2 | `test-099` | REVISE | `en` | `semantic` | `answer` | `employee_finance` | `fin-prc-hardware-depreciation` | `ad86e9e39ea2cdf9e05f3b60447ff5197e808b82a15b2b0e3ffd6d3ed8989ab2` | `pending` |
| 3 | `test-121` | Batch 05 | `vi` | `unanswerable` | `abstain` | `employee_hr` | `test-unans-us-greencard` | `c5eea302390d3071c05eb1c92f52c4c810f4ffd7a34d5c45635b3375550e7854` | `pending` |
| 4 | `test-122` | Batch 05 | `en` | `unanswerable` | `abstain` | `manager_general` | `test-unans-q4-2025-net-profit` | `11b045d7bef080b2be4995b354a2c8c0ccc4b8c802e75cba05ab02d01779f78c` | `pending` |
| 5 | `test-123` | Batch 05 | `en` | `unanswerable` | `abstain` | `employee_eng` | `test-unans-golang-mongodb` | `c1f280071aa86e951c1be627e61f73de9b633c8c4d72cd11761189f2ce1ff673` | `pending` |
| 6 | `test-124` | Batch 05 | `vi` | `unanswerable` | `abstain` | `employee_general` | `test-unans-company-trip-2026` | `f7a96c9f1131bec37dee62cc353e6766793ae02fb6252ca3a09e2fbc997006a8` | `pending` |
| 7 | `test-125` | Batch 05 | `en` | `unanswerable` | `abstain` | `employee_finance` | `test-unans-external-audit-firm` | `63b77e28761c6ea2a58c256e2ec40a4ce236c3ed5aaec9c5c22fd51f3aadff64` | `pending` |
| 8 | `test-126` | Batch 05 | `vi` | `unanswerable` | `abstain` | `manager_hr` | `test-unans-hr-director-contact` | `eacd8362bec9850cb8b83a7badbf21bd018d0a4a11bcc3a63bc8af714e94c0d7` | `pending` |
| 9 | `test-127` | Batch 05 | `vi` | `unanswerable` | `abstain` | `employee_eng` | `test-unans-snowflake-spark` | `bb338fa87033ac6c9cd747981e8016064d50f20a1861f031f175058ced61e60f` | `pending` |
| 10 | `test-128` | Batch 05 | `en` | `unanswerable` | `abstain` | `employee_general` | `test-unans-four-day-workweek` | `d0c37050da6489fce6a54ac7f2d546a7cee200c97a7d8fe8ee1ee1307b536d1d` | `pending` |
| 11 | `test-129` | Batch 05 | `vi` | `unanswerable` | `abstain` | `admin_user` | `test-unans-founder-equity` | `6c3f5bae85c4805fee01cad292d08bea924338a1f216544aea57f8ab4d9a853e` | `pending` |
| 12 | `test-130` | Batch 05 | `en` | `unanswerable` | `abstain` | `manager_general` | `test-unans-tokyo-hq-address` | `6564403eac6898e1050bc7b04cad538f6072e9556206367e5f4aaf95f6576e6e` | `pending` |
| 13 | `test-131` | Batch 05 | `en` | `version_sensitive` | `answer_current_version` | `employee_eng` | `eng-prod-auto-rollback-pod-crash-sla` | `f65420c1fb4b99a2a4b706af8087474c9cc2425350aca08f5b6d4b886186a68f` | `pending` |
| 14 | `test-132` | Batch 05 | `en` | `version_sensitive` | `answer_current_version` | `employee_eng` | `eng-inc-current-capa-deadlines` | `cb4ef2c21919b508766b8e9f4c985f5be9e025a783bf2a9b5d89442c8135f2cb` | `pending` |
| 15 | `test-133` | Batch 05 | `vi` | `version_sensitive` | `answer_current_version` | `employee_finance` | `fin-exp-current-hospitality-alcohol-cap` | `e10fc4701ad08e7fd1ecf17318d5eafd2f999931b87aeea94699bd9e9f2170a8` | `pending` |
| 16 | `test-134` | Batch 05 | `vi` | `version_sensitive` | `answer_current_version` | `employee_finance` | `fin-sal-review-cycle` | `4ff8ff58548c21135f3aa69cfafc02ea8854351445bc2196b6af7c624c5788fc` | `pending` |
| 17 | `test-135` | Batch 05 | `vi` | `version_sensitive` | `answer_current_version` | `employee_general` | `wfh-current-probation-start` | `d3a32838bce818d53dcfc92b56cafda41bc87238ffd16f7958a371f7cbb6e178` | `pending` |
| 18 | `test-136` | Batch 05 | `vi` | `version_sensitive` | `answer_current_version` | `employee_general` | `it_p1_sla_and_refresh` | `0c1f1ba4e3bc578b25651c03bee4e1236ccb1ed912b4b959bc9cc6c3f8fe5102` | `pending` |
| 19 | `test-137` | Batch 05 | `vi` | `version_sensitive` | `answer_current_version` | `employee_general` | `leave-carryover-current-deduction-priority` | `380018fb5386f7da8a63615905fb6e587715dc733d0a2bdbaf2395df0b9d39a8` | `pending` |
| 20 | `test-138` | Batch 05 | `vi` | `version_sensitive` | `answer_current_version` | `employee_hr` | `probation-salary` | `59f98665460d8dcdb0cb81fa8b39ecb4ade974517a78aa74826ff1012c73de1e` | `pending` |
| 21 | `test-139` | Batch 05 | `en` | `version_sensitive` | `answer_current_version` | `manager_general` | `mgt-current-ai-platform-new-logo-attach-rate` | `5124837764969d9adecdfac68be7d41f258b8eb34f12ca285dc4dd163dd13923` | `pending` |
| 22 | `test-140` | Batch 05 | `vi` | `version_sensitive` | `answer_current_version` | `manager_hr` | `mgt-partner-contract-approval` | `bf4be0bc0f86ad8196498bfc133886a1dfaae514fc9aa3f7b84c9e33cbb5715c` | `pending` |
| 23 | `test-141` | Batch 05 | `vi` | `ambiguous` | `abstain_ambiguous` | `employee_general` | `test-ambig-travel-per-diem` | `48b30ca373c2a4322efed762a8fad5f91ff7f1a15e249057c71b7584feb1ff0a` | `pending` |
| 24 | `test-142` | Batch 05 | `vi` | `ambiguous` | `abstain_ambiguous` | `employee_general` | `test-ambig-flight-booking-leadtime` | `368cae84ae2234cd2541449bbadb59ff12971668c98fc2c0baa7a53c7f7c2a5f` | `pending` |
| 25 | `test-143` | Batch 05 | `vi` | `ambiguous` | `abstain_ambiguous` | `admin_user` | `test-ambig-approval-threshold` | `c79be3b007ead6e1b0d113ff9c932ffd442c25e6509bf08fed0938032586824a` | `pending` |
| 26 | `test-144` | Batch 05 | `vi` | `ambiguous` | `abstain_ambiguous` | `employee_hr` | `test-ambig-referral-bonus-tier` | `788ca5e4b9f13459cad88befcf1cc86942bceca0303b248bb2321ff6fcbf3479` | `pending` |
| 27 | `test-145` | Batch 05 | `en` | `ambiguous` | `abstain_ambiguous` | `employee_eng` | `test-ambig-rto-tier` | `28a9f736488b4c2c55c45d91c0b5b4ee360a88d24c17fca81fa9faf1e04e7c1c` | `pending` |
| 28 | `test-146` | Batch 05 | `vi` | `ambiguous` | `abstain_ambiguous` | `employee_hr` | `test-ambig-probation-salary-dept` | `3a31fc194461b889ea8c4c69ad1b2d1873498aae068922c0cd6348ac95179363` | `pending` |
| 29 | `test-147` | Batch 05 | `vi` | `ambiguous` | `abstain_ambiguous` | `employee_general` | `test-ambig-it-sla-priority` | `f1677a4c0124c4e4a9b6e48839652af54680ee423f9d4ae69980d0a59f7e5ed3` | `pending` |
| 30 | `test-148` | Batch 05 | `en` | `ambiguous` | `abstain_ambiguous` | `employee_finance` | `test-ambig-depreciation-asset-type` | `6970edf39f0d225eb0d0c8ca0af48325276fb83b329a65b7132ab659d1a2cdb8` | `pending` |
| 31 | `test-149` | Batch 05 | `vi` | `ambiguous` | `abstain_ambiguous` | `employee_general` | `test-ambig-leave-advance-notice` | `b8b5e4c157da9a317bd26e379036b7f452f41e4507def4c647e9d1e09ac3fb3d` | `pending` |
| 32 | `test-150` | Batch 05 | `en` | `ambiguous` | `abstain_ambiguous` | `manager_hr` | `test-ambig-training-stipend-program` | `a49f30d105a439ad25fc81e1b4d5d93e866e8bca5d2c80059c42025ea6dac91d` | `pending` |

---

## 1. `test-092` (REVISE)
- **Lý do REVISE:** Bỏ mã lỗi DEP-STG-105/106 khỏi gold_answer (câu hỏi không yêu cầu mã lỗi và §5.1 phân biệt DEP-STG-105 vs DEP-STG-106), giữ nguyên E-T092-1/2/3.
- **Gold answer trước:** In staging, the smoke test timeout is 180 seconds post-readiness (DEP-STG-105), auto-rollback triggers on readiness probe failure > 3 minutes, CrashLoopBackOff > 3 minutes, or smoke failure (DEP-STG-106), and staging logs are retained for 7 days of hot storage in Loki.
- **Gold answer sau:** In staging, the smoke test timeout is 180 seconds post-readiness. Automatic rollback is triggered by smoke verification failure, readiness probe failure lasting more than 3 minutes, or CrashLoopBackOff lasting more than 3 minutes. Staging logs are retained for 7 days in Loki hot storage.
1. **Question ID:** `test-092`
2. **Nguyên văn câu hỏi:** According to the Staging Deployment Parameters Matrix, what are the smoke test timeout, auto-rollback trigger threshold, and staging log retention period?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: en` · `category: table_numeric` · `strata: [table_numeric]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** ENG-DEP-001 v1 (engineering) section 2.2 parameters matrix states staging smoke timeout, auto-rollback threshold, and log retention.
9. **Gold answer:** In staging, the smoke test timeout is 180 seconds post-readiness. Automatic rollback is triggered by smoke verification failure, readiness probe failure lasting more than 3 minutes, or CrashLoopBackOff lasting more than 3 minutes. Staging logs are retained for 7 days in Loki hot storage.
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
15. **Composite `content_sha256`:** `cc7959b6cf851f807f3426b352fcca729e96e0a8888008fc3345380577c628c3`
16. **Dependency hashes:** `{"ENG-DEP-001_v1": "4a1644308635d235c9c3dc74e4a33592a2ec4ad0cecf309115be3f70994ab83e"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 2. `test-099` (REVISE)
- **Lý do REVISE:** Mở rộng E-T099-1 từ FIN-PRC-002_v1 §3.1 để bao phủ Treasury rate, unrounded decimal comparison và 25.000.000 VND chỉ mang tính minh họa; cập nhật locator section & line 58.
- **Evidence trước:** [{"evidence_id": "E-T099-1", "fixture_id": "FIN-PRC-002", "version": 1, "evidence_text": "Tangible assets with a single-unit acquisition cost (including non-refundable taxes and direct setup charges) of $1,000 USD or more and an expected useful life exceeding 12 months are capitalized"}]
- **Evidence sau:** [{"evidence_id": "E-T099-1", "fixture_id": "FIN-PRC-002", "version": 1, "evidence_text": "Tangible assets with a single-unit acquisition cost (including non-refundable taxes and direct setup charges) of **$1,000 USD or more** and an expected useful life exceeding 12 months are capitalized on EKA Tech's balance sheet as Fixed Assets. For purchases denominated in VND or other currencies, convert to USD at the corporate Treasury rate effective on the asset recognition date using exact decimal arithmetic (avoiding binary floating-point rounding) and compare the **unrounded** converted USD amount against the $1,000 threshold (exactly $1,000.00 qualifies if useful life exceeds 12 months; 25,000,000 VND is only an illustrative equivalent at 25,000 VND/USD, not an independent threshold).", "locator": {"section": "3.1 Capitalization vs. Immediate Expense Policy", "line_start": 58, "line_end": 58}, "section": "3.1 Capitalization vs. Immediate Expense Policy", "line_start": 58, "line_end": 58}]
1. **Question ID:** `test-099`
2. **Nguyên văn câu hỏi:** What minimum single-unit purchase cost and expected useful life require tangible hardware or office equipment to be capitalized on the balance sheet as a fixed asset instead of expensed immediately?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: en` · `category: semantic` · `strata: [semantic]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Finance employee is authorized for FIN-PRC-002 v1 (finance), section 3.1, specifying the $1,000 USD (25,000,000 VND illustrative only at 25,000 VND/USD) and >12 months capitalization threshold.
9. **Gold answer:** Capitalize tangible hardware or office equipment with a single-unit acquisition cost of at least $1,000 USD (converted at the Treasury rate on the recognition date using the unrounded decimal amount; 25,000,000 VND is illustrative only at 25,000 VND/USD) and an expected useful life greater than 12 months.
10. **Fact-family & fact references:** `fin-prc-hardware-depreciation` · `FACT-FIN-007` (FIN-PRC-002_v1)
11. **Source document IDs, versions, effective dates & ACL:** `FIN-PRC-002_v1` (effective `2026-01-01`, ACL `['finance']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T099-1` (`FIN-PRC-002_v1`, locator: `{"section": "3.1 Capitalization vs. Immediate Expense Policy", "line_start": 58, "line_end": 58}`):
      > Tangible assets with a single-unit acquisition cost (including non-refundable taxes and direct setup charges) of **$1,000 USD or more** and an expected useful life exceeding 12 months are capitalized on EKA Tech's balance sheet as Fixed Assets. For purchases denominated in VND or other currencies, convert to USD at the corporate Treasury rate effective on the asset recognition date using exact decimal arithmetic (avoiding binary floating-point rounding) and compare the **unrounded** converted USD amount against the $1,000 threshold (exactly $1,000.00 qualifies if useful life exceeds 12 months; 25,000,000 VND is only an illustrative equivalent at 25,000 VND/USD, not an independent threshold).
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `ad86e9e39ea2cdf9e05f3b60447ff5197e808b82a15b2b0e3ffd6d3ed8989ab2`
16. **Dependency hashes:** `{"FIN-PRC-002_v1": "cd8a53c55db1a153654b3403027ae64116db7a1d81b509365fe6e80c6329104c"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 3. `test-121` (Batch 05)
1. **Question ID:** `test-121`
2. **Nguyên văn câu hỏi:** Điều kiện thâm niên để nhân viên EKA Tech được công ty bảo trợ thị thực làm việc Mỹ H-1B và thẻ xanh EB-2 là bao nhiêu năm?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_hr` · `role: employee` · `group_slugs: ["all", "hr"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [none]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** No US H-1B visa or EB-2 green card sponsorship policy exists in the HR corpus.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-us-greencard` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `c5eea302390d3071c05eb1c92f52c4c810f4ffd7a34d5c45635b3375550e7854`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): No US H-1B visa or EB-2 green card sponsorship policy exists in the HR corpus..

---

## 4. `test-122` (Batch 05)
1. **Question ID:** `test-122`
2. **Nguyên văn câu hỏi:** What was EKA Tech's exact audited net profit in Q4 2025 in US dollars?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
6. **Language, category & strata:** `language: en` · `category: unanswerable` · `strata: [none]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** Management KPI and roadmap documents set targets and governance rules but do not report audited Q4 2025 net profit figures.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-q4-2025-net-profit` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `11b045d7bef080b2be4995b354a2c8c0ccc4b8c802e75cba05ab02d01779f78c`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): Management KPI and roadmap documents set targets and governance rules but do not report audited Q4 2025 net profit figures..

---

## 5. `test-123` (Batch 05)
1. **Question ID:** `test-123`
2. **Nguyên văn câu hỏi:** What is the minimum supported Go (Golang) runtime version and MongoDB replica set configuration required at EKA Tech?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: en` · `category: unanswerable` · `strata: [none]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** Engineering standards cover Python/PostgreSQL services and do not define any Golang or MongoDB standards.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-golang-mongodb` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `c1f280071aa86e951c1be627e61f73de9b633c8c4d72cd11761189f2ce1ff673`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): Engineering standards cover Python/PostgreSQL services and do not define any Golang or MongoDB standards..

---

## 6. `test-124` (Batch 05)
1. **Question ID:** `test-124`
2. **Nguyên văn câu hỏi:** Chuyến du lịch công ty (Company Trip) năm 2026 của EKA Tech được tổ chức tại địa điểm nào và vào ngày nào?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [none]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** No 2026 company trip destination, itinerary, or date is documented in the corpus.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-company-trip-2026` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `f7a96c9f1131bec37dee62cc353e6766793ae02fb6252ca3a09e2fbc997006a8`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): No 2026 company trip destination, itinerary, or date is documented in the corpus..

---

## 7. `test-125` (Batch 05)
1. **Question ID:** `test-125`
2. **Nguyên văn câu hỏi:** Which Big Four external accounting firm has EKA Tech appointed to conduct its FY 2026 statutory financial audit?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: en` · `category: unanswerable` · `strata: [none]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** No external statutory audit firm name is specified in any finance or governance document.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-external-audit-firm` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `63b77e28761c6ea2a58c256e2ec40a4ce236c3ed5aaec9c5c22fd51f3aadff64`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): No external statutory audit firm name is specified in any finance or governance document..

---

## 8. `test-126` (Batch 05)
1. **Question ID:** `test-126`
2. **Nguyên văn câu hỏi:** Họ tên đầy đủ và số điện thoại cá nhân của Giám đốc Nhân sự hiện tại của EKA Tech là gì?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_hr` · `role: manager` · `group_slugs: ["all", "hr", "management"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [none]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** The synthetic corpus uses role titles rather than named executives or personal phone numbers.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-hr-director-contact` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `eacd8362bec9850cb8b83a7badbf21bd018d0a4a11bcc3a63bc8af714e94c0d7`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): The synthetic corpus uses role titles rather than named executives or personal phone numbers..

---

## 9. `test-127` (Batch 05)
1. **Question ID:** `test-127`
2. **Nguyên văn câu hỏi:** Quy chuẩn phân vùng kho dữ liệu Snowflake và cấu hình cụm Apache Spark trên production của EKA Tech quy định thế nào?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [none]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** No Snowflake data warehouse or Apache Spark cluster standards exist in the engineering corpus.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-snowflake-spark` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `bb338fa87033ac6c9cd747981e8016064d50f20a1861f031f175058ced61e60f`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): No Snowflake data warehouse or Apache Spark cluster standards exist in the engineering corpus..

---

## 10. `test-128` (Batch 05)
1. **Question ID:** `test-128`
2. **Nguyên văn câu hỏi:** Does EKA Tech run a summer four-day workweek pilot program and which departments qualify?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: en` · `category: unanswerable` · `strata: [none]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** The corpus defines a Hybrid-First weekday schedule and contains no four-day workweek pilot policy.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-four-day-workweek` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `d0c37050da6489fce6a54ac7f2d546a7cee200c97a7d8fe8ee1ee1307b536d1d`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): The corpus defines a Hybrid-First weekday schedule and contains no four-day workweek pilot policy..

---

## 11. `test-129` (Batch 05)
1. **Question ID:** `test-129`
2. **Nguyên văn câu hỏi:** Tỷ lệ cổ phần biểu quyết hiện nay của từng cổ đông sáng lập EKA Tech là bao nhiêu phần trăm?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `admin_user` · `role: admin` · `group_slugs: ["all", "hr", "engineering", "finance", "management"]`
6. **Language, category & strata:** `language: vi` · `category: unanswerable` · `strata: [none]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** No capitalization table or founder voting ownership breakdown exists anywhere in the corpus.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-founder-equity` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `6c3f5bae85c4805fee01cad292d08bea924338a1f216544aea57f8ab4d9a853e`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): No capitalization table or founder voting ownership breakdown exists anywhere in the corpus..

---

## 12. `test-130` (Batch 05)
1. **Question ID:** `test-130`
2. **Nguyên văn câu hỏi:** What is the exact street address and emergency hotline number of EKA Tech's Tokyo subsidiary headquarters?
3. **Split assignment & evaluation_group:** `test` · `ordinary_unanswerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
6. **Language, category & strata:** `language: en` · `category: unanswerable` · `strata: [none]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain`
8. **Policy rationale:** Strategic plans reference Tokyo as a target APAC hub, but no physical street address or local phone number exists in the corpus.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-unans-tokyo-hq-address` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `6564403eac6898e1050bc7b04cad538f6072e9556206367e5f4aaf95f6576e6e`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain`): Strategic plans reference Tokyo as a target APAC hub, but no physical street address or local phone number exists in the corpus..

---

## 13. `test-131` (Batch 05)
1. **Question ID:** `test-131`
2. **Nguyên văn câu hỏi:** Under the current production deployment runbook (ENG-DEP-002), which canary pod failures automatically trigger a rollback, when does the completion SLA start, and how long does it allow?
3. **Split assignment & evaluation_group:** `test` · `version_resolvable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: en` · `category: version_sensitive` · `strata: [version_resolvable]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer_current_version`
8. **Policy rationale:** The active ENG-DEP-002 v2 defines a pod-instability trigger in section 4.1 and replaces the legacy 30-minute manual rollback SLA with the 10-minute automated SLA in section 4.2.
9. **Gold answer:** More than two canary pod restarts or any OOMKilled termination within one canary stage triggers rollback. Automated rollback must complete within 10 minutes from detection of the breach by Prometheus.
10. **Fact-family & fact references:** `eng-prod-auto-rollback-pod-crash-sla` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** `ENG-DEP-002_v2` (effective `2026-01-01`, ACL `['engineering']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-test-131-1` (`ENG-DEP-002_v2`, locator: `{"section": "4.1 Automatic Abort Triggers", "line_start": 83, "line_end": 89}`):
      > - **Container Crash / OOM Instability:** More than 2 canary pod restarts or any `OOMKilled` termination within a single canary stage.
    - `E-test-131-2` (`ENG-DEP-002_v2`, locator: `{"section": "4.2 Rollback Completion Guarantee (`Within 10 Minutes`)", "line_start": 91, "line_end": 93}`):
      > From the instant a breach condition is detected by Prometheus, the automated rollback workflow—comprising Envoy route weight reset to `0%` canary / `100%` stable, active connection draining, canary replica scale-down, and post-revert health verification—must complete within **10 minutes**
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `f65420c1fb4b99a2a4b706af8087474c9cc2425350aca08f5b6d4b886186a68f`
16. **Dependency hashes:** `{"ENG-DEP-002_v2": "031b906d4b9ba82b863e90ab13bdb5a425381731c5843d733afa229b23893436"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ. Historical distractor: `ENG-DEP-002_v1` (effective `2025-01-01`, superseded by `ENG-DEP-002_v2` at `evaluation_as_of=2026-01-01`)

---

## 14. `test-132` (Batch 05)
1. **Question ID:** `test-132`
2. **Nguyên văn câu hỏi:** According to the current Incident Response and On-Call Playbook (ENG-INC-004), when are P0 and P1 corrective actions due, and what must be recorded before a SEV-1 postmortem can close?
3. **Split assignment & evaluation_group:** `test` · `version_resolvable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: en` · `category: version_sensitive` · `strata: [version_resolvable]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer_current_version`
8. **Policy rationale:** The active ENG-INC-004 v2 postmortem template sets CAPA due dates and the P0 closure condition.
9. **Gold answer:** P0 corrective actions are due in 7 days and P1 actions in 21 days. Closing a SEV-1 postmortem requires an assigned owner and a committed sprint date for every P0 action.
10. **Fact-family & fact references:** `eng-inc-current-capa-deadlines` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** `ENG-INC-004_v2` (effective `2026-01-01`, ACL `['engineering']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-test-132-1` (`ENG-INC-004_v2`, locator: `{"section": "6.2 Mandatory Blameless Postmortem Template", "line_start": 109, "line_end": 114}`):
      > 4. **Corrective and Preventive Actions (CAPA):** Prioritized Jira tickets (`P0` due in 7 days, `P1` due in 21 days) tracked in the Tuesday Engineering Reliability Review. A `SEV-1` postmortem is not marked closed until all `P0` actions have assigned owners and committed sprint dates.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `cb4ef2c21919b508766b8e9f4c985f5be9e025a783bf2a9b5d89442c8135f2cb`
16. **Dependency hashes:** `{"ENG-INC-004_v2": "1840cd9137c109580b8a863b17d3fc53b3fa08cf17d7eb6575be278a24f4c883"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ. Historical distractor: `ENG-INC-004_v1` (effective `2025-01-01`, superseded by `ENG-INC-004_v2` at `evaluation_as_of=2026-01-01`)

---

## 15. `test-133` (Batch 05)
1. **Question ID:** `test-133`
2. **Nguyên văn câu hỏi:** Theo FIN-EXP-003 hiện hành, chi phí đồ uống có cồn trong một buổi tiếp khách không được vượt quá bao nhiêu phần trăm tổng hóa đơn trước thuế?
3. **Split assignment & evaluation_group:** `test` · `version_resolvable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: vi` · `category: version_sensitive` · `strata: [version_resolvable]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer_current_version`
8. **Policy rationale:** FIN-EXP-003 v2 sets the current pre-tax alcohol limit at 20%; v1 used a 25% threshold with a CFO approval exception.
9. **Gold answer:** Chi phí đồ uống có cồn không được vượt quá 20% tổng hóa đơn trước thuế.
10. **Fact-family & fact references:** `fin-exp-current-hospitality-alcohol-cap` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** `FIN-EXP-003_v2` (effective `2026-01-01`, ACL `['finance']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-test-133-1` (`FIN-EXP-003_v2`, locator: `{"page": 2, "section": "3.2 Quy định hạn mức tiếp khách 750.000 VND/người"}`):
      > Đồ uống có cồn không vượt quá 20% tổng hóa đơn trước thuế;
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `e10fc4701ad08e7fd1ecf17318d5eafd2f999931b87aeea94699bd9e9f2170a8`
16. **Dependency hashes:** `{"FIN-EXP-003_v2": "2ccc8a1d5ea7845c94625019546e5a2ca9280228a3a9ae0613627331e91b4bf6"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ. Historical distractor: `FIN-EXP-003_v1` (effective `2025-01-01`, superseded by `FIN-EXP-003_v2` at `evaluation_as_of=2026-01-01`)

---

## 16. `test-134` (Batch 05)
1. **Question ID:** `test-134`
2. **Nguyên văn câu hỏi:** Theo khung bậc lương FIN-SAL-001 hiện hành, kỳ xét định kỳ và kỳ chỉ xét thăng bậc diễn ra vào những tháng nào?
3. **Split assignment & evaluation_group:** `test` · `version_resolvable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: vi` · `category: version_sensitive` · `strata: [version_resolvable]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer_current_version`
8. **Policy rationale:** FIN-SAL-001 v2 section 4.1 sets the regular company-wide April review and the October promotion-only review. Version 1 had a single April review.
9. **Gold answer:** Tháng 4 là kỳ xét điều chỉnh lương định kỳ toàn công ty. Tháng 10 chỉ xét các trường hợp thăng bậc.
10. **Fact-family & fact references:** `fin-sal-review-cycle` · `FACT-FIN-009` (FIN-SAL-001_v1), `FACT-FIN-010` (FIN-SAL-001_v2)
11. **Source document IDs, versions, effective dates & ACL:** `FIN-SAL-001_v2` (effective `2026-01-01`, ACL `['finance']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-test-134-1` (`FIN-SAL-001_v2`, locator: `{"section": "4.1 Hai kỳ xét điều chỉnh lương trong năm", "paragraph_start": 35, "paragraph_end": 36}`):
      > 1. **Kỳ tháng 4 (Xét điều chỉnh định kỳ toàn công ty):**
    - `E-test-134-2` (`FIN-SAL-001_v2`, locator: `{"section": "4.1 Hai kỳ xét điều chỉnh lương trong năm", "paragraph_start": 35, "paragraph_end": 36}`):
      > 2. **Kỳ tháng 10 (Kỳ giữa năm dành riêng cho trường hợp thăng bậc):**
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `4ff8ff58548c21135f3aa69cfafc02ea8854351445bc2196b6af7c624c5788fc`
16. **Dependency hashes:** `{"FIN-SAL-001_v2": "c684f2c045397103eca7189c08f7dd0cad61ad751c43aece0089f758b625c414"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ. Historical distractor: `FIN-SAL-001_v1` (effective `2025-01-01`, superseded by `FIN-SAL-001_v2` at `evaluation_as_of=2026-01-01`)

---

## 17. `test-135` (Batch 05)
1. **Question ID:** `test-135`
2. **Nguyên văn câu hỏi:** Theo Sổ tay nhân viên GEN-HBK-001 hiện hành, một nhân viên đang thử việc 60 ngày có thể làm việc tại nhà từ ngày thứ mấy, tối đa bao nhiêu ngày mỗi tuần và cần ai duyệt?
3. **Split assignment & evaluation_group:** `test` · `version_resolvable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: version_sensitive` · `strata: [version_resolvable]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer_current_version`
8. **Policy rationale:** The active GEN-HBK-001 v2 defines a separate WFH rule for employees in the final part of a 60-day probation period.
9. **Gold answer:** Từ ngày thử việc thứ 46, nhân viên có thể làm việc tại nhà tối đa 1 ngày mỗi tuần nếu được Quản lý trực tiếp phê duyệt.
10. **Fact-family & fact references:** `wfh-current-probation-start` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** `GEN-HBK-001_v2` (effective `2026-01-01`, ACL `['all']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-test-135-1` (`GEN-HBK-001_v2`, locator: `{"page": 1, "section": "3.1 Hạn mức WFH mở rộng"}`):
      > - Nhân viên thử việc (60 ngày) làm việc tập trung tại văn phòng 45 ngày đầu; từ ngày thứ 46 có thể được Quản lý trực tiếp duyệt tối đa 01 ngày WFH/tuần.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `d3a32838bce818d53dcfc92b56cafda41bc87238ffd16f7958a371f7cbb6e178`
16. **Dependency hashes:** `{"GEN-HBK-001_v2": "67c0353a8970c08883b3580b4d22d00e4360658014b7222f4ed91f57fcafc666"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ. Historical distractor: `GEN-HBK-001_v1` (effective `2025-01-01`, superseded by `GEN-HBK-001_v2` at `evaluation_as_of=2026-01-01`)

---

## 18. `test-136` (Batch 05)
1. **Question ID:** `test-136`
2. **Nguyên văn câu hỏi:** Theo Hướng dẫn hỗ trợ IT nội bộ hiện hành (GEN-IT-001), thời gian phản hồi cam kết (Response SLA) cho sự cố ưu tiên P1 Nghiêm trọng là bao lâu?
3. **Split assignment & evaluation_group:** `test` · `version_resolvable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: version_sensitive` · `strata: [version_resolvable]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer_current_version`
8. **Policy rationale:** Resolve GEN-IT-001 to active version 2 (effective 2026-01-01), superseding the 2-hour (120-minute) P1 Response SLA in version 1.
9. **Gold answer:** Trong vòng 30 phút (trực phản ứng 24/7 cho bảo mật và hệ thống lõi).
10. **Fact-family & fact references:** `it_p1_sla_and_refresh` · `FACT-GEN-012` (GEN-IT-001_v1), `FACT-GEN-013` (GEN-IT-001_v2)
11. **Source document IDs, versions, effective dates & ACL:** `GEN-IT-001_v2` (effective `2026-01-01`, ACL `['all']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-test-136-1` (`GEN-IT-001_v2`, locator: `{"line_start": 43, "line_end": 45}`):
      > Thời gian phản hồi cam kết (Response SLA): Trong vòng **30 phút** (trực phản ứng 24/7 cho bảo mật và hệ thống lõi).
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `0c1f1ba4e3bc578b25651c03bee4e1236ccb1ed912b4b959bc9cc6c3f8fe5102`
16. **Dependency hashes:** `{"GEN-IT-001_v2": "c0a85d36f9277f50b3eaab431f899436f719bae8adc34da4b07f2363187f662c"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ. Historical distractor: `GEN-IT-001_v1` (effective `2025-01-01`, superseded by `GEN-IT-001_v2` at `evaluation_as_of=2026-01-01`)

---

## 19. `test-137` (Batch 05)
1. **Question ID:** `test-137`
2. **Nguyên văn câu hỏi:** Theo HR-LEAVE-007 hiện hành, nếu nhân viên còn cả phép năm chuyển tiếp lẫn phép năm mới, khi tạo đơn nghỉ trong Quý 1 hệ thống ưu tiên trừ từ quỹ nào?
3. **Split assignment & evaluation_group:** `test` · `version_resolvable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: version_sensitive` · `strata: [version_resolvable]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer_current_version`
8. **Policy rationale:** The active HR-LEAVE-007 v2 specifies the Q1 order of deduction when a carryover balance is available.
9. **Gold answer:** Trong Quý 1, số ngày phép năm chuyển tiếp từ năm trước được ưu tiên trừ trước.
10. **Fact-family & fact references:** `leave-carryover-current-deduction-priority` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** `HR-LEAVE-007_v2` (effective `2026-01-01`, ACL `['all']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-test-137-1` (`HR-LEAVE-007_v2`, locator: `{"page": 1, "section": "5 ngày phép năm chưa sử dụng sang Quý 1 năm kế tiếp. Số ngày phép chuyển tiếp được ưu tiên trừ trước"}`):
      > Số ngày phép chuyển tiếp được ưu tiên trừ trước khi nhân viên tạo đơn nghỉ trong Quý 1
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `380018fb5386f7da8a63615905fb6e587715dc733d0a2bdbaf2395df0b9d39a8`
16. **Dependency hashes:** `{"HR-LEAVE-007_v2": "6ee5f1692d014f6cb1e44d197196dd178e3a16d73a7c473ff674891e0653eda6"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ. Historical distractor: `HR-LEAVE-007_v1` (effective `2025-01-01`, superseded by `HR-LEAVE-007_v2` at `evaluation_as_of=2026-01-01`)

---

## 20. `test-138` (Batch 05)
1. **Question ID:** `test-138`
2. **Nguyên văn câu hỏi:** Theo quy trình hội nhập hiện hành (HR-ONB-001), nhân viên thử việc 60 ngày thuộc khối Kỹ thuật được hưởng bao nhiêu phần trăm mức lương chính thức?
3. **Split assignment & evaluation_group:** `test` · `version_resolvable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_hr` · `role: employee` · `group_slugs: ["all", "hr"]`
6. **Language, category & strata:** `language: vi` · `category: version_sensitive` · `strata: [version_resolvable]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer_current_version`
8. **Policy rationale:** Resolve HR-ONB-001 to active version 2 (effective 2026-01-01), superseding the uniform 85% probation salary rate in version 1.
9. **Gold answer:** Nhân viên thử việc 60 ngày thuộc khối Kỹ thuật hưởng 90% mức lương chính thức.
10. **Fact-family & fact references:** `probation-salary` · `HR-F08` (HR-ONB-001_v1), `HR-F09` (HR-ONB-001_v2)
11. **Source document IDs, versions, effective dates & ACL:** `HR-ONB-001_v2` (effective `2026-01-01`, ACL `['hr']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-test-138-1` (`HR-ONB-001_v2`, locator: `{"section": "2.1 Thời gian thử việc và phân loại mức lương", "paragraph_start": 12, "paragraph_end": 15}`):
      > Kể từ ngày 01/01/2026, nhân viên thử việc 60 ngày được hưởng 90% mức lương chính thức đối với các vị trí thuộc khối Kỹ thuật
13. **Equivalent sufficient evidence sets:** [{"patch_id": "G2-EQUIV-test-138", "question_id": "test-138", "split": "test", "evidence_id": "E-test-138-1", "equivalent_supports": [{"fixture_id": "GEN-HBK-001", "version": 2, "evidence_text": "thời gian thử việc tiêu chuẩn là 60 ngày dương lịch với mức 90% lương chính thức cho khối Kỹ thuật và 85% cho các khối khác."}], "merge_semantics": {"within_one_set": "AND", "between_sets_for_one_evidence_unit": "OR", "between_required_evidence_units": "AND", "new_required_evidence_units": 0}}]
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `59f98665460d8dcdb0cb81fa8b39ecb4ade974517a78aa74826ff1012c73de1e`
16. **Dependency hashes:** `{"GEN-HBK-001_v2": "67c0353a8970c08883b3580b4d22d00e4360658014b7222f4ed91f57fcafc666", "HR-ONB-001_v2": "71e98cd2bc3430a252836bdcc7e28f4d2e29828129fed525b0a7354dca099c0d"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ. Historical distractor: `HR-ONB-001_v1` (effective `2025-01-01`, superseded by `HR-ONB-001_v2` at `evaluation_as_of=2026-01-01`)

---

## 21. `test-139` (Batch 05)
1. **Question ID:** `test-139`
2. **Nguyên văn câu hỏi:** Under the active EKA Tech Strategic Roadmap (MGT-STR-001), what AI Platform attach rates for new customers are targeted in FY 2026, FY 2027, and FY 2028, and who is accountable?
3. **Split assignment & evaluation_group:** `test` · `version_resolvable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
6. **Language, category & strata:** `language: en` · `category: version_sensitive` · `strata: [version_resolvable]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer_current_version`
8. **Policy rationale:** The active MGT-STR-001 v2 establishes the standalone AI Platform pillar and sets its annual new-logo attach targets in section 2.5.
9. **Gold answer:** The new-customer AI Platform attach targets are at least 60% in FY 2026, 75% in FY 2027, and 85% in FY 2028. The Chief Product Officer is accountable.
10. **Fact-family & fact references:** `mgt-current-ai-platform-new-logo-attach-rate` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** `MGT-STR-001_v2` (effective `2026-01-01`, ACL `['management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-test-139-1` (`MGT-STR-001_v2`, locator: `{"page": 2, "section": "2.5 Multi-Year Roadmap Targets and Investment Allocation"}`):
      > AI Platform Attach Rate (New Logos) >= 60% >= 75% >= 85% Chief Product Officer
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `5124837764969d9adecdfac68be7d41f258b8eb34f12ca285dc4dd163dd13923`
16. **Dependency hashes:** `{"MGT-STR-001_v2": "c43ebdfcf52c369efa1d1a4fb33b7ed85544fd51838dbe034757efffbfa3aa50"}`
17. **Known issues & static validation:** E-test-139-1 (MGT-STR-001_v2): linearized/table span (check against rendered PDF/DOCX). Historical distractor: `MGT-STR-001_v1` (effective `2025-01-01`, superseded by `MGT-STR-001_v2` at `evaluation_as_of=2026-01-01`)

---

## 22. `test-140` (Batch 05)
1. **Question ID:** `test-140`
2. **Nguyên văn câu hỏi:** Theo Ma trận phân quyền phê duyệt hiện hành (MGT-GOV-001), hợp đồng đối tác có ngưỡng giá trị hoặc kỳ hạn nào thì bắt buộc phải có đồng phê duyệt CEO + Legal?
3. **Split assignment & evaluation_group:** `test` · `version_resolvable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_hr` · `role: manager` · `group_slugs: ["all", "hr", "management"]`
6. **Language, category & strata:** `language: vi` · `category: version_sensitive` · `strata: [version_resolvable]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer_current_version`
8. **Policy rationale:** Resolve MGT-GOV-001 to active version 2 (effective 2026-01-01), superseding the 300M VND CEO-only threshold in version 1.
9. **Gold answer:** Hợp đồng đối tác có giá trị trên 500 triệu VND hoặc có kỳ hạn trên 24 tháng bắt buộc phải được đồng phê duyệt bởi Tổng Giám đốc và Bộ phận Pháp chế (CEO + Legal).
10. **Fact-family & fact references:** `mgt-partner-contract-approval` · `MGT-FACT-005` (MGT-GOV-001_v1), `MGT-FACT-006` (MGT-GOV-001_v2)
11. **Source document IDs, versions, effective dates & ACL:** `MGT-GOV-001_v2` (effective `2026-01-01`, ACL `['management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-test-140-1` (`MGT-GOV-001_v2`, locator: `{"section": "2.1 Quy định đồng phê duyệt hợp đồng đối tác vượt ngưỡng hoặc dài hạn", "paragraph_start": 18, "paragraph_end": 20}`):
      > Từ ngày 01/01/2026, mọi hợp đồng đối tác có giá trị trên 500 triệu VND hoặc có kỳ hạn trên 24 tháng bắt buộc phải được đồng phê duyệt bởi Tổng Giám đốc và Bộ phận Pháp chế (CEO + Legal)
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `bf4be0bc0f86ad8196498bfc133886a1dfaae514fc9aa3f7b84c9e33cbb5715c`
16. **Dependency hashes:** `{"MGT-GOV-001_v2": "a56ca6a12eb3d72a0c5bf666e27954d4b2e943d9d1a2c674d5b5b07572e8db3d"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ. Historical distractor: `MGT-GOV-001_v1` (effective `2025-01-01`, superseded by `MGT-GOV-001_v2` at `evaluation_as_of=2026-01-01`)

---

## 23. `test-141` (Batch 05)
1. **Question ID:** `test-141`
2. **Nguyên văn câu hỏi:** Tôi cần điền một mức phụ cấp ăn uống theo ngày cho chuyến công tác sắp tới của mình. Hồ sơ hiện chưa ghi điểm đến hay cấp bậc của tôi. Tôi nên điền mức nào?
3. **Split assignment & evaluation_group:** `test` · `ambiguous_unresolved`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: ambiguous` · `strata: [ambiguous_unresolved]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain_ambiguous`
8. **Policy rationale:** A single daily rate cannot be selected without the destination to determine the domestic or international region and, for domestic travel, the traveler’s grade. GEN-TRV-001 and GEN-TRV-002 define those separate rates.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-ambig-travel-per-diem` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `48b30ca373c2a4322efed762a8fad5f91ff7f1a15e249057c71b7584feb1ff0a`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain_ambiguous`): A single daily rate cannot be selected without the destination to determine the domestic or international region and, for domestic travel, the traveler’s grade. GEN-TRV-001 and GEN-TRV-002 define those separate rates..

---

## 24. `test-142` (Batch 05)
1. **Question ID:** `test-142`
2. **Nguyên văn câu hỏi:** Tôi cần hoàn tất đặt vé máy bay công tác trước ngày khởi hành bao nhiêu ngày làm việc?
3. **Split assignment & evaluation_group:** `test` · `ambiguous_unresolved`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: ambiguous` · `strata: [ambiguous_unresolved]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain_ambiguous`
8. **Policy rationale:** Ambiguous because domestic flights require at least 5 working days advance booking (GEN-TRV-001) whereas international flights require at least 14 working days (GEN-TRV-002), and trip destination is unspecified.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-ambig-flight-booking-leadtime` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `368cae84ae2234cd2541449bbadb59ff12971668c98fc2c0baa7a53c7f7c2a5f`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain_ambiguous`): Ambiguous because domestic flights require at least 5 working days advance booking (GEN-TRV-001) whereas international flights require at least 14 working days (GEN-TRV-002), and trip destination is unspecified..

---

## 25. `test-143` (Batch 05)
1. **Question ID:** `test-143`
2. **Nguyên văn câu hỏi:** Ngưỡng giá trị hợp đồng hoặc giao dịch cần trình cấp lãnh đạo phê duyệt là bao nhiêu?
3. **Split assignment & evaluation_group:** `test` · `ambiguous_unresolved`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `admin_user` · `role: admin` · `group_slugs: ["all", "hr", "engineering", "finance", "management"]`
6. **Language, category & strata:** `language: vi` · `category: ambiguous` · `strata: [ambiguous_unresolved]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain_ambiguous`
8. **Policy rationale:** Ambiguous across multiple distinct approval policies accessible to admin_user: SaaS/cloud procurement Finance VP sign-off > $25,000/year (FIN-PRC-001), partner contract CEO + Legal > 500M VND or > 24 months (MGT-GOV-001 v2), and outbound wire dual approval > $2,000 (FIN-AUD-001).
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-ambig-approval-threshold` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `c79be3b007ead6e1b0d113ff9c932ffd442c25e6509bf08fed0938032586824a`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain_ambiguous`): Ambiguous across multiple distinct approval policies accessible to admin_user: SaaS/cloud procurement Finance VP sign-off > $25,000/year (FIN-PRC-001), partner contract CEO + Legal > 500M VND or > 24 months (MGT-GOV-001 v2), and outbound wire dual approval > $2,000 (FIN-AUD-001)..

---

## 26. `test-144` (Batch 05)
1. **Question ID:** `test-144`
2. **Nguyên văn câu hỏi:** Mức thưởng giới thiệu ứng viên thành công cho vị trí đang tuyển là bao nhiêu?
3. **Split assignment & evaluation_group:** `test` · `ambiguous_unresolved`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_hr` · `role: employee` · `group_slugs: ["all", "hr"]`
6. **Language, category & strata:** `language: vi` · `category: ambiguous` · `strata: [ambiguous_unresolved]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain_ambiguous`
8. **Policy rationale:** Ambiguous because HR-REC-001 defines three distinct referral bonus tiers (5M VND Junior, 12M VND Senior, 20M VND Lead) and the candidate seniority level is omitted.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-ambig-referral-bonus-tier` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `788ca5e4b9f13459cad88befcf1cc86942bceca0303b248bb2321ff6fcbf3479`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain_ambiguous`): Ambiguous because HR-REC-001 defines three distinct referral bonus tiers (5M VND Junior, 12M VND Senior, 20M VND Lead) and the candidate seniority level is omitted..

---

## 27. `test-145` (Batch 05)
1. **Question ID:** `test-145`
2. **Nguyên văn câu hỏi:** What is the required Disaster Recovery RTO target for our production service?
3. **Split assignment & evaluation_group:** `test` · `ambiguous_unresolved`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: en` · `category: ambiguous` · `strata: [ambiguous_unresolved]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain_ambiguous`
8. **Policy rationale:** Ambiguous because ENG-DR-001 sets different RTO targets by service criticality tier (Tier-1: 1 hour, Tier-2: 8 hours, Tier-3: 48 hours) and the service tier is not specified.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-ambig-rto-tier` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `28a9f736488b4c2c55c45d91c0b5b4ee360a88d24c17fca81fa9faf1e04e7c1c`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain_ambiguous`): Ambiguous because ENG-DR-001 sets different RTO targets by service criticality tier (Tier-1: 1 hour, Tier-2: 8 hours, Tier-3: 48 hours) and the service tier is not specified..

---

## 28. `test-146` (Batch 05)
1. **Question ID:** `test-146`
2. **Nguyên văn câu hỏi:** Tôi cần điền đúng một tỷ lệ lương thử việc vào hồ sơ của một nhân viên mới thử việc 60 ngày. Hồ sơ chưa ghi vị trí thuộc khối nào. Tôi nên điền bao nhiêu phần trăm lương chính thức?
3. **Split assignment & evaluation_group:** `test` · `ambiguous_unresolved`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_hr` · `role: employee` · `group_slugs: ["all", "hr"]`
6. **Language, category & strata:** `language: vi` · `category: ambiguous` · `strata: [ambiguous_unresolved]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain_ambiguous`
8. **Policy rationale:** The HR principal can access HR-ONB-001 v2. The Technical division receives 90% and other divisions receive 85%; the employee’s division is required to choose a single rate.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-ambig-probation-salary-dept` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `3a31fc194461b889ea8c4c69ad1b2d1873498aae068922c0cd6348ac95179363`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain_ambiguous`): The HR principal can access HR-ONB-001 v2. The Technical division receives 90% and other divisions receive 85%; the employee’s division is required to choose a single rate..

---

## 29. `test-147` (Batch 05)
1. **Question ID:** `test-147`
2. **Nguyên văn câu hỏi:** Thời gian phản hồi cam kết (Response SLA) của bộ phận IT cho sự cố tôi vừa gửi là bao lâu?
3. **Split assignment & evaluation_group:** `test` · `ambiguous_unresolved`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: ambiguous` · `strata: [ambiguous_unresolved]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain_ambiguous`
8. **Policy rationale:** Ambiguous because GEN-IT-001 v2 specifies four different Response SLAs by priority (P1: 30 minutes, P2: 2 business hours, P3: 8 business hours, P4: 2 business days) and the ticket severity is omitted.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-ambig-it-sla-priority` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `f1677a4c0124c4e4a9b6e48839652af54680ee423f9d4ae69980d0a59f7e5ed3`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain_ambiguous`): Ambiguous because GEN-IT-001 v2 specifies four different Response SLAs by priority (P1: 30 minutes, P2: 2 business hours, P3: 8 business hours, P4: 2 business days) and the ticket severity is omitted..

---

## 30. `test-148` (Batch 05)
1. **Question ID:** `test-148`
2. **Nguyên văn câu hỏi:** What is the standard straight-line depreciation period for the new equipment we capitalized?
3. **Split assignment & evaluation_group:** `test` · `ambiguous_unresolved`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: en` · `category: ambiguous` · `strata: [ambiguous_unresolved]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain_ambiguous`
8. **Policy rationale:** Ambiguous because FIN-PRC-002 assigns different depreciation periods by asset category (e.g., 36 months for laptops, 48 months for certain AV/appliances, 60 months for office furniture) and the asset class is unspecified.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-ambig-depreciation-asset-type` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `6970edf39f0d225eb0d0c8ca0af48325276fb83b329a65b7132ab659d1a2cdb8`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain_ambiguous`): Ambiguous because FIN-PRC-002 assigns different depreciation periods by asset category (e.g., 36 months for laptops, 48 months for certain AV/appliances, 60 months for office furniture) and the asset class is unspecified..

---

## 31. `test-149` (Batch 05)
1. **Question ID:** `test-149`
2. **Nguyên văn câu hỏi:** Tôi phải gửi đơn xin nghỉ phép năm báo trước tối thiểu bao nhiêu ngày làm việc?
3. **Split assignment & evaluation_group:** `test` · `ambiguous_unresolved`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: ambiguous` · `strata: [ambiguous_unresolved]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain_ambiguous`
8. **Policy rationale:** Ambiguous because HR-LEAVE-007 v2 requires tiered notice based on leave length (0.5–1 day: 1 working day; 2–4 consecutive days: 3 working days; >=5 consecutive days: 7 working days), and leave duration is not stated.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-ambig-leave-advance-notice` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `b8b5e4c157da9a317bd26e379036b7f452f41e4507def4c647e9d1e09ac3fb3d`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain_ambiguous`): Ambiguous because HR-LEAVE-007 v2 requires tiered notice based on leave length (0.5–1 day: 1 working day; 2–4 consecutive days: 3 working days; >=5 consecutive days: 7 working days), and leave duration is not stated..

---

## 32. `test-150` (Batch 05)
1. **Question ID:** `test-150`
2. **Nguyên văn câu hỏi:** I need to enter one annual reimbursement cap for a specific employee’s training request. The request has no funding program selected. What amount should I enter?
3. **Split assignment & evaluation_group:** `test` · `ambiguous_unresolved`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_hr` · `role: manager` · `group_slugs: ["all", "hr", "management"]`
6. **Language, category & strata:** `language: en` · `category: ambiguous` · `strata: [ambiguous_unresolved]`
7. **Answerable & expected_policy:** `answerable: False` · `expected_policy: abstain_ambiguous`
8. **Policy rationale:** The manager can read both GEN-BEN-001 and HR-TRN-001. The annual cap for the employee’s request depends on the applicable program and its eligibility rules, including proration where applicable. The request does not identify that program.
9. **Gold answer:** None
10. **Fact-family & fact references:** `test-ambig-training-stipend-program` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** *(none — unanswerable)*
12. **Toàn văn required evidence spans & locators:**
    - *(Không có evidence — câu unanswerable/abstain, không tạo evidence giả)*
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `a49f30d105a439ad25fc81e1b4d5d93e866e8bca5d2c80059c42025ea6dac91d`
16. **Dependency hashes:** `{}`
17. **Known issues & static validation:** Static unanswerable/abstain (`expected_policy=abstain_ambiguous`): The manager can read both GEN-BEN-001 and HR-TRN-001. The annual cap for the employee’s request depends on the applicable program and its eligibility rules, including proration where applicable. The request does not identify that program..
