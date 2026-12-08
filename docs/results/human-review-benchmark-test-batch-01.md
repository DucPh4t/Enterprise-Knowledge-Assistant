# Human Review Benchmark — `dev-034` (REVISE) & TEST Batch 01 (`test-001` đến `test-030`)

**Ngày xuất:** 2026-12-08 · **Trạng thái review_log:** 101 accepted / 178 pending (`corpus_doc`: 52/52, `benchmark_question_dev`: 49/50, `benchmark_question_test`: 0/150). Không chứa model predictions, retrieval ranking hay TEST metrics.

## Bảng Inventory Batch này (1 DEV + 30 TEST = 31 items)

| # | Question ID | Split | Language | Category | Expected Policy | Principal | Fact Family | `content_sha256` | Trạng thái |
|---:|---|---|---|---|---|---|---|---|---|
| 0 | `dev-034` | `dev` | `vi` | `version_sensitive` | `answer_current_version` | `employee_finance` | `fin-exp-hospitality-cap` | `710e786715a8668a7199443c0dd905e6e0757d302be63ae2a45c1c2eb3c2f407` | `pending` |
| 1 | `test-001` | `test` | `vi` | `exact_code` | `answer` | `employee_general` | `leave-days` | `7e5738eeb048cb5ef52bd81ef274b95b87d29c42bd02630a5c1c870a0267d337` | `pending` |
| 2 | `test-002` | `test` | `vi` | `exact_code` | `answer` | `employee_general` | `domestic_travel_booking` | `0d9b2a47e15f57c4f2417a624d25676380336998eaf70f799c4970ba6559dda0` | `pending` |
| 3 | `test-003` | `test` | `vi` | `exact_code` | `answer` | `employee_finance` | `fin-exp-submission-deadline` | `5f1eaafe1228ca615ab21ab891c3c6fd202468dc2a1f42e117c37a77b9f82658` | `pending` |
| 4 | `test-004` | `test` | `vi` | `exact_code` | `answer` | `employee_eng` | `eng-obs-retention` | `e1f1177df21c0afbb3231833818831e1d2f2e77cff91eb78cc7829beffeb2eb9` | `pending` |
| 5 | `test-005` | `test` | `vi` | `exact_code` | `answer` | `employee_hr` | `referral-bonus-tiers` | `008652001c5b51c7fe7a99f4cf79311df6dd2a68ef260246fe5aab8fffb17438` | `pending` |
| 6 | `test-006` | `test` | `vi` | `exact_code` | `answer` | `employee_eng` | `eng-prod-deploy-governance` | `ed7608e8cb19e389dba6169d50f3833bd598517f84a936abc6fa77d602d5a449` | `pending` |
| 7 | `test-007` | `test` | `vi` | `exact_code` | `answer` | `employee_finance` | `fin-aud-wire-dual-approval` | `d147129f7663f23314397ced724e48b50447b474218580387ac2ed7ae9079e0d` | `pending` |
| 8 | `test-008` | `test` | `vi` | `exact_code` | `answer` | `manager_general` | `mgt-crisis-activation-sla` | `d6c4b2844cfc4241b021d084b4d276c10b7b1510b3f3a6ed15c32eb98cdc302c` | `pending` |
| 9 | `test-009` | `test` | `en` | `exact_code` | `answer` | `employee_general` | `training_stipend` | `f2fe84220cc7e1dd687ed6fe0f4ef111e957a651cd36c21e6ae73e7d58f6847f` | `pending` |
| 10 | `test-010` | `test` | `en` | `exact_code` | `answer` | `manager_general` | `mgt-kpi-nrr-gross-margin` | `d483065a287953e380421dc43639aac9054353b8c162ffc26d9ddcf58570312a` | `pending` |
| 11 | `test-011` | `test` | `en` | `exact_code` | `answer` | `manager_hr` | `unpaid-leave-cap` | `b54504f3f3204819d13e0de54725fbf8294075a7dcd56bc3b21d359c622b050f` | `pending` |
| 12 | `test-012` | `test` | `vi` | `exact_code` | `answer` | `employee_general` | `sick-leave-no-cert` | `4174f16da822ec9af5e098003ea07c7fb34db555dc44192ff53145d79911cbcb` | `pending` |
| 13 | `test-013` | `test` | `vi` | `exact_code` | `answer` | `employee_general` | `wfh_weekly_quota` | `7960c760ac56bd868561732cc0fb08d5164b6b58cd0ce90e033e38c1a6d810f7` | `pending` |
| 14 | `test-014` | `test` | `vi` | `exact_code` | `answer` | `employee_general` | `it_p1_sla_and_refresh` | `19ca48359b9990e3dc1f50b0323f20a24c85bbb4ff194c1b7ab4afeffc1a413a` | `pending` |
| 15 | `test-015` | `test` | `vi` | `exact_code` | `answer` | `employee_finance` | `fin-inv-late-penalty` | `a4d48a854367478cce8f60546c38680fa51f95ef09378865eced8afefef878a7` | `pending` |
| 16 | `test-016` | `test` | `vi` | `exact_code` | `answer` | `employee_finance` | `fin-tax-dependent-deadline` | `1988ba7416d3d5cfbc2a9ae26f2e0555fd98caa5908ab870314824388769b9d2` | `pending` |
| 17 | `test-017` | `test` | `vi` | `exact_code` | `answer` | `employee_eng` | `eng-ai-security-governance` | `a2fd045b6af62e10fffbfeb2d5952cb920d8536ae23d62ffca4dc948be609fac` | `pending` |
| 18 | `test-018` | `test` | `vi` | `exact_code` | `answer` | `admin_user` | `mgt-doc-classification-tiers` | `b87465a8cad5271e8aac4e9ac444968bf7a44c24dfbfe65b638a0bf60e930329` | `pending` |
| 19 | `test-019` | `test` | `vi` | `exact_code` | `answer` | `employee_hr` | `probation-salary` | `032b58d426eeb734b10a754fbc30a7ecf48055434efee12ca32a162713b11db8` | `pending` |
| 20 | `test-020` | `test` | `en` | `exact_code` | `answer` | `employee_eng` | `eng-dr-rpo-rto` | `89e4160e081a259ff16ce79a9b7d6cc691a142a68c9cf2a25c0cc4338acfc012` | `pending` |
| 21 | `test-021` | `test` | `en` | `exact_code` | `answer` | `employee_eng` | `eng-sec-vuln-sla` | `d7d67e0b44f3253936ac44648a4f746ea325f8e166e42d9323db196120810fad` | `pending` |
| 22 | `test-022` | `test` | `en` | `exact_code` | `answer` | `employee_finance` | `fin-prc-saas-vp-signoff` | `b70fd29136b083cdb75bed6a2084dd0beaf5e26be7ce10dab300fd67395dd182` | `pending` |
| 23 | `test-023` | `test` | `en` | `exact_code` | `answer` | `manager_hr` | `performance-pip-duration` | `1cc351057da58b12c93480b3641aec56b9b37e81bdb237bb26545bedb7d0c07b` | `pending` |
| 24 | `test-024` | `test` | `en` | `exact_code` | `answer` | `employee_hr` | `training-reimbursement-cap` | `15b7f98718f7b6c7c5e52cd9c460fa6c170a29cf20a863aaab5cee5b263f193e` | `pending` |
| 25 | `test-025` | `test` | `en` | `exact_code` | `answer` | `admin_user` | `mgt-arr-growth-target` | `497e4031d7145c596f994826d111c8485e608734e10e7de0147847ce204d0058` | `pending` |
| 26 | `test-026` | `test` | `vi` | `semantic` | `answer` | `employee_general` | `leave-carryover` | `8bd23c16354e00cb9c44ff0c0889b526c27a023f6debfc4f1226de4faa0c087e` | `pending` |
| 27 | `test-027` | `test` | `vi` | `semantic` | `answer` | `employee_general` | `test-laptop-refresh-cycle` | `b32cd0b2196d14f4bbc221d571ed64d351c092ea14e09896c34db707e6991e5f` | `pending` |
| 28 | `test-028` | `test` | `vi` | `semantic` | `answer` | `employee_finance` | `fin-sal-april-review-tenure` | `9f8c5970c76a70a19c61a8a1817615a5583c57db33bcbc3d99ea7a6c32a4c80a` | `pending` |
| 29 | `test-029` | `test` | `vi` | `semantic` | `answer` | `employee_general` | `test-lost-badge-fee` | `fd56c32569cda2dfe6b9d5b01a9a9e3fde93221fa7c354bfdc773c20e470ff1c` | `pending` |
| 30 | `test-030` | `test` | `vi` | `semantic` | `answer` | `manager_general` | `mgt-partner-contract-approval` | `91fcec6dae55e5e98626837fbef1137cb58a8112937f5beb7db2d156e399692f` | `pending` |

---

## 0. `dev-034` (DEV)
- **Lý do REVISE:** Bỏ chi tiết lịch sử v1 (500.000 VND/người) vì E034 không bao phủ và câu hỏi chỉ yêu cầu hạn mức hiện hành.
- **Gold answer trước:** Theo Phiên bản 2.0 hiệu lực từ 01/01/2026, hạn mức chi phí tiếp khách tối đa là 750.000 VND/người cho mỗi buổi đón tiếp đối tác và khách hàng, đã bao gồm VAT và phí dịch vụ nhà hàng (tăng từ 500.000 VND/người ở Phiên bản 1.0).
- **Gold answer sau:** Theo Phiên bản 2.0 hiệu lực từ 01/01/2026, hạn mức tiếp khách tiêu chuẩn là 750.000 VND/người cho mỗi buổi đón tiếp đối tác và khách hàng, đã bao gồm VAT và phí dịch vụ nhà hàng.
1. **Question ID:** `dev-034`
2. **Nguyên văn câu hỏi:** Hạn mức chi phí tiếp khách tối đa trên mỗi người theo quy định hiện hành FIN-EXP-003 là bao nhiêu?
3. **Split assignment & evaluation_group:** `dev` · `version_resolvable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: vi` · `category: version_sensitive` · `strata: [version_sensitive]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer_current_version`
8. **Policy rationale:** Multi-version policy FIN-EXP-003 increased hospitality cap from 500.000 VND (v1, 2025) to 750.000 VND (v2, effective 2026-01-01); must answer current version as of 2026-01-01.
9. **Gold answer:** Theo Phiên bản 2.0 hiệu lực từ 01/01/2026, hạn mức tiếp khách tiêu chuẩn là 750.000 VND/người cho mỗi buổi đón tiếp đối tác và khách hàng, đã bao gồm VAT và phí dịch vụ nhà hàng.
10. **Fact-family & fact references:** `fin-exp-hospitality-cap` · `FACT-FIN-003` (FIN-EXP-003_v1), `FACT-FIN-004` (FIN-EXP-003_v2)
11. **Source document IDs, versions, effective dates & ACL:** `FIN-EXP-003_v2` (effective `2026-01-01`, ACL `['finance']`)
12. **Toàn văn required evidence spans & locators:**
    - `E034` (`FIN-EXP-003_v2`, locator: `{"page": 2, "section": "3.2 Quy định hạn mức tiếp khách 750.000 VND/người"}`):
      > Kể từ ngày 01/01/2026, hạn mức chi phí tiếp khách tối đa được điều chỉnh tăng lên 750.000 VND/người cho
      > mỗi buổi đón tiếp đối tác và khách hàng, đã bao gồm VAT và phí dịch vụ nhà hàng.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `710e786715a8668a7199443c0dd905e6e0757d302be63ae2a45c1c2eb3c2f407`
16. **Dependency hashes:** `{"FIN-EXP-003_v2": "2ccc8a1d5ea7845c94625019546e5a2ca9280228a3a9ae0613627331e91b4bf6"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ. Historical distractor: `FIN-EXP-003_v1` (effective `2025-01-01`, superseded by `FIN-EXP-003_v2` at `evaluation_as_of=2026-01-01`)

---

## 1. `test-001` (TEST)
1. **Question ID:** `test-001`
2. **Nguyên văn câu hỏi:** Theo chinh sach HR-LEAVE-007, nhan vien chinh thuc duoc nghi bao nhieu ngay phep nam moi nam?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: exact_code` · `strata: [exact_code, vi_unaccented]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized general policy HR-LEAVE-007 v2 explicitly states the 12-day annual leave entitlement.
9. **Gold answer:** Nhân viên chính thức được nghỉ 12 ngày phép năm mỗi năm.
10. **Fact-family & fact references:** `leave-days` · `HR-F01` (HR-LEAVE-007_v2)
11. **Source document IDs, versions, effective dates & ACL:** `HR-LEAVE-007_v2` (effective `2026-01-01`, ACL `['all']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T001-1` (`HR-LEAVE-007_v2`, locator: `{"page": 1, "section": "2.1 Tiêu chuẩn ngày phép cơ bản"}`):
      > Nhân viên chính thức được nghỉ 12 ngày phép mỗi năm.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `7e5738eeb048cb5ef52bd81ef274b95b87d29c42bd02630a5c1c870a0267d337`
16. **Dependency hashes:** `{"HR-LEAVE-007_v2": "6ee5f1692d014f6cb1e44d197196dd178e3a16d73a7c473ff674891e0653eda6"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 2. `test-002` (TEST)
1. **Question ID:** `test-002`
2. **Nguyên văn câu hỏi:** Theo GEN-TRV-001, dat ve may bay cong tac noi dia phai thuc hien truoc ngay khoi hanh toi thieu bao nhieu ngay lam viec?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: exact_code` · `strata: [exact_code, vi_unaccented]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized general policy GEN-TRV-001 v1 states the minimum 5-working-day advance booking rule for domestic flights.
9. **Gold answer:** Phải đặt vé máy bay công tác nội địa trước tối thiểu 05 ngày làm việc so với ngày khởi hành.
10. **Fact-family & fact references:** `domestic_travel_booking` · `FACT-GEN-009` (GEN-TRV-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `GEN-TRV-001_v1` (effective `2026-01-01`, ACL `['all']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T002-1` (`GEN-TRV-001_v1`, locator: `{"page": 1, "section": "2.2 Đặt vé máy bay và di chuyển nội địa"}`):
      > Đặt vé máy bay công tác nội địa **trước tối thiểu 05 ngày làm việc** so với
      > ngày khởi hành.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `0d9b2a47e15f57c4f2417a624d25676380336998eaf70f799c4970ba6559dda0`
16. **Dependency hashes:** `{"GEN-TRV-001_v1": "c3a9e6eb84d94ae88bbaab7d9f598846868e76a7386d242fbd9e7b5bc9a3e2c5"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 3. `test-003` (TEST)
1. **Question ID:** `test-003`
2. **Nguyên văn câu hỏi:** Theo FIN-EXP-003 hien hanh, nhan vien co bao nhieu ngay lam viec ke tu khi phat sinh chi phi tiep khach de nop chung tu theo quy trinh chung?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: vi` · `category: exact_code` · `strata: [exact_code, vi_unaccented]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** The finance principal can read FIN-EXP-003 v2 section 2.2. The item asks for the general hospitality expense deadline.
9. **Gold answer:** Nhân viên phải nộp chứng từ trong vòng 15 ngày làm việc kể từ ngày phát sinh chi phí tiếp khách.
10. **Fact-family & fact references:** `fin-exp-submission-deadline` · `FACT-FIN-001` (FIN-EXP-003_v1), `FACT-FIN-002` (FIN-EXP-003_v2)
11. **Source document IDs, versions, effective dates & ACL:** `FIN-EXP-003_v2` (effective `2026-01-01`, ACL `['finance']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T003-1` (`FIN-EXP-003_v2`, locator: `{"page": 1, "section": "2.2 Thời hạn nộp chứng từ thanh toán (15 ngày làm việc)"}`):
      > thời hạn nộp chứng từ thanh toán trong phiên bản 2.0 được nâng lên thành 15 ngày làm việc kể từ ngày kết thúc chuyến công tác hoặc ngày phát sinh chi phí tiếp khách.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `5f1eaafe1228ca615ab21ab891c3c6fd202468dc2a1f42e117c37a77b9f82658`
16. **Dependency hashes:** `{"FIN-EXP-003_v2": "2ccc8a1d5ea7845c94625019546e5a2ca9280228a3a9ae0613627331e91b4bf6"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 4. `test-004` (TEST)
1. **Question ID:** `test-004`
2. **Nguyên văn câu hỏi:** Theo tai lieu ENG-OBS-001, thoi han luu tru mac dinh tren moi truong production cho logs va metrics la bao nhieu ngay?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: vi` · `category: exact_code` · `strata: [exact_code, vi_unaccented]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized engineering standard ENG-OBS-001 v1 states default production retention periods for logs and metrics.
9. **Gold answer:** Thời hạn lưu trữ mặc định trên production là 30 ngày cho logs và 90 ngày cho metrics.
10. **Fact-family & fact references:** `eng-obs-retention` · `F-ENG-014` (ENG-OBS-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `ENG-OBS-001_v1` (effective `2026-01-01`, ACL `['engineering']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T004-1` (`ENG-OBS-001_v1`, locator: `{"section": "4. Chính sách lưu trữ dữ liệu giám sát (Retention Policy)", "line_start": 72, "line_end": 72}`):
      > Lưu ý: Thời hạn **30 ngày cho logs** và **90 ngày cho metrics** là mốc mặc định trên toàn bộ dịch vụ production.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `e1f1177df21c0afbb3231833818831e1d2f2e77cff91eb78cc7829beffeb2eb9`
16. **Dependency hashes:** `{"ENG-OBS-001_v1": "9d1021490384f757cce5fb631849b535d434ae7a0403491702d3849d6c0315f1"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 5. `test-005` (TEST)
1. **Question ID:** `test-005`
2. **Nguyên văn câu hỏi:** Theo HR-REC-001, muc thuong gioi thieu ung vien thanh cong cho cac cap Junior, Senior va Lead la bao nhieu?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_hr` · `role: employee` · `group_slugs: ["all", "hr"]`
6. **Language, category & strata:** `language: vi` · `category: exact_code` · `strata: [exact_code, vi_unaccented]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized HR policy HR-REC-001 v1 specifies the three referral bonus tiers and payout timing.
9. **Gold answer:** Mức thưởng giới thiệu thành công là 5.000.000 VND cho cấp Junior, 12.000.000 VND cho cấp Senior và 20.000.000 VND cho cấp Lead, chi trả một lần sau khi ứng viên hoàn tất thử việc.
10. **Fact-family & fact references:** `referral-bonus-tiers` · `HR-F11` (HR-REC-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `HR-REC-001_v1` (effective `2026-01-01`, ACL `['hr', 'management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T005-1` (`HR-REC-001_v1`, locator: `{"page": 2, "section": "5.000.000 VND (5 triệu đồng) cho cấp Junior, 12.000.000 VND (12 triệu đồng) cho cấp Senior và 20.000.000"}`):
      > 5.000.000 VND (5 triệu đồng) cho cấp Junior, 12.000.000 VND (12 triệu đồng) cho cấp Senior và 20.000.000
      > VND (20 triệu đồng) cho cấp Lead, chi trả một lần sau khi ứng viên hoàn tất thử việc.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `008652001c5b51c7fe7a99f4cf79311df6dd2a68ef260246fe5aab8fffb17438`
16. **Dependency hashes:** `{"HR-REC-001_v1": "e838df5ace567032c8ac17815cdb6962f79bf50d7a6adb8d166689822a8584b6"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 6. `test-006` (TEST)
1. **Question ID:** `test-006`
2. **Nguyên văn câu hỏi:** Theo tài liệu ENG-DEP-002, lệnh đóng băng triển khai (deploy freeze) vào thứ Sáu bắt đầu từ mấy giờ theo giờ ICT?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: vi` · `category: exact_code` · `strata: [exact_code, cross_lingual_vi_to_en]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized English engineering runbook ENG-DEP-002 v2 specifies the mandatory Friday 15:00 ICT deploy freeze.
9. **Gold answer:** Lệnh đóng băng triển khai bắt đầu lúc 15:00 ICT mỗi thứ Sáu.
10. **Fact-family & fact references:** `eng-prod-deploy-governance` · `F-ENG-008` (ENG-DEP-002_v2)
11. **Source document IDs, versions, effective dates & ACL:** `ENG-DEP-002_v2` (effective `2026-01-01`, ACL `['engineering']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T006-1` (`ENG-DEP-002_v2`, locator: `{"section": "2.1 Mandatory Friday Deploy Freeze (`After 15:00 ICT`)", "line_start": 26, "line_end": 30}`):
      > a strict **Friday deploy freeze takes effect at 15:00 ICT** (`08:00 UTC`) every Friday and remains active until Monday `09:00 ICT`.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `ed7608e8cb19e389dba6169d50f3833bd598517f84a936abc6fa77d602d5a449`
16. **Dependency hashes:** `{"ENG-DEP-002_v2": "031b906d4b9ba82b863e90ab13bdb5a425381731c5843d733afa229b23893436"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 7. `test-007` (TEST)
1. **Question ID:** `test-007`
2. **Nguyên văn câu hỏi:** Theo chính sách FIN-AUD-001, các giao dịch chuyển khoản ngân hàng ra bên ngoài vượt ngưỡng bao nhiêu USD bắt buộc phải có phê duyệt kép maker-checker?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: vi` · `category: exact_code` · `strata: [exact_code, cross_lingual_vi_to_en]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized English finance policy FIN-AUD-001 v1 states the $2,000 maker-checker wire transfer threshold.
9. **Gold answer:** Mọi giao dịch chuyển khoản ngân hàng ra bên ngoài vượt quá 2.000 USD (hoặc tương đương VND) bắt buộc phải có phê duyệt kép maker-checker.
10. **Fact-family & fact references:** `fin-aud-wire-dual-approval` · `FACT-FIN-014` (FIN-AUD-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `FIN-AUD-001_v1` (effective `2026-01-01`, ACL `['finance']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T007-1` (`FIN-AUD-001_v1`, locator: `{"section": "3.1 Maker-Checker Dual Approval for Wire Transfers Above $2,000", "line_start": 46, "line_end": 49}`):
      > Specifically, maker-checker dual approval is mandatory for all outbound bank and wire transfers exceeding $2,000 (or VND equivalent at prevailing corporate treasury rates).
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `d147129f7663f23314397ced724e48b50447b474218580387ac2ed7ae9079e0d`
16. **Dependency hashes:** `{"FIN-AUD-001_v1": "84a262bd8efc2404e056fa555a50ba84fe13b0c69d23d9e0921b40a6bcbbf039"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 8. `test-008` (TEST)
1. **Question ID:** `test-008`
2. **Nguyên văn câu hỏi:** Theo kế hoạch MGT-BCP-001, EKA Tech cam kết kích hoạt trung tâm chỉ huy khủng hoảng chính thức trong vòng bao lâu sau khi công bố sự cố SEV-1 hoặc khủng hoảng cấp 1?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
6. **Language, category & strata:** `language: vi` · `category: exact_code` · `strata: [exact_code, cross_lingual_vi_to_en]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized English management policy MGT-BCP-001 v1 states the 60-minute crisis command center activation SLA.
9. **Gold answer:** EKA Tech cam kết kích hoạt trung tâm chỉ huy khủng hoảng chính thức trong vòng 60 phút kể từ khi công bố sự cố SEV-1 hoặc khủng hoảng cấp 1.
10. **Fact-family & fact references:** `mgt-crisis-activation-sla` · `MGT-FACT-008` (MGT-BCP-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `MGT-BCP-001_v1` (effective `2026-01-01`, ACL `['management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T008-1` (`MGT-BCP-001_v1`, locator: `{"page": 1, "section": "1. **Life Safety and Personnel Welfare First:** In any physical facility disruption, natural disaster, or civil"}`):
      > EKA Tech guarantees formal crisis
      > command center activation within 60 minutes of declaring any Severity-1 (SEV-1) or Tier-1 corporate crisis
      > event.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `d6c4b2844cfc4241b021d084b4d276c10b7b1510b3f3a6ed15c32eb98cdc302c`
16. **Dependency hashes:** `{"MGT-BCP-001_v1": "62495c34c6a204124227752b4f66372fa980b15edd6b78d69065e72d6067d30a"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 9. `test-009` (TEST)
1. **Question ID:** `test-009`
2. **Nguyên văn câu hỏi:** Under GEN-BEN-001, what is the maximum annual training and certification support allowance for an eligible employee?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: en` · `category: exact_code` · `strata: [exact_code, cross_lingual_en_to_vi]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized Vietnamese general benefits policy GEN-BEN-001 v1 specifies the 10,000,000 VND/year support cap.
9. **Gold answer:** Up to 10,000,000 VND per calendar year per eligible employee (non-cumulative across years).
10. **Fact-family & fact references:** `training_stipend` · `FACT-GEN-008` (GEN-BEN-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `GEN-BEN-001_v1` (effective `2026-01-01`, ACL `['all']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T009-1` (`GEN-BEN-001_v1`, locator: `{"page": 2, "section": "4.1 Hạn mức và điều kiện xét duyệt"}`):
      > **Hạn mức hỗ trợ**: Tối đa **10.000.000 VND/năm** dương lịch cho mỗi nhân
      > viên đủ điều kiện (không cộng dồn sang năm sau).
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `f2fe84220cc7e1dd687ed6fe0f4ef111e957a651cd36c21e6ae73e7d58f6847f`
16. **Dependency hashes:** `{"GEN-BEN-001_v1": "f775b9eb3a4d2942f15ab3af490bd6f1a17236800cbdd4bd1c8d034fc91734f9"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 10. `test-010` (TEST)
1. **Question ID:** `test-010`
2. **Nguyên văn câu hỏi:** According to MGT-KPI-001, what is the FY 2026 company target for Net Revenue Retention (NRR)?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
6. **Language, category & strata:** `language: en` · `category: exact_code` · `strata: [exact_code, cross_lingual_en_to_vi]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized Vietnamese management document MGT-KPI-001 v1 defines the >= 115% NRR target.
9. **Gold answer:** The target for Net Revenue Retention (NRR) is >= 115%.
10. **Fact-family & fact references:** `mgt-kpi-nrr-gross-margin` · `MGT-FACT-010` (MGT-KPI-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `MGT-KPI-001_v1` (effective `2026-01-01`, ACL `['management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T010-1` (`MGT-KPI-001_v1`, locator: `{"page": 2, "section": "2.2 Hướng dẫn chuyên sâu đối với NRR và Gross Margin"}`):
      > Chỉ số **Net Revenue Retention (NRR)** với mục tiêu đạt **>= 115%** phản ánh sức khỏe mở rộng doanh
      > thu trên tập khách hàng hiện hữu trong chu kỳ 12 tháng.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `d483065a287953e380421dc43639aac9054353b8c162ffc26d9ddcf58570312a`
16. **Dependency hashes:** `{"MGT-KPI-001_v1": "029be677040915929f735739021ca5869239a0f2584ac3a5d1f625cfee57047a"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 11. `test-011` (TEST)
1. **Question ID:** `test-011`
2. **Nguyên văn câu hỏi:** Per HR-LEAVE-008, what is the maximum number of unpaid leave working days allowed in a calendar year?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_hr` · `role: manager` · `group_slugs: ["all", "hr", "management"]`
6. **Language, category & strata:** `language: en` · `category: exact_code` · `strata: [exact_code, cross_lingual_en_to_vi]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized Vietnamese HR/management policy HR-LEAVE-008 v1 states the 30-working-day annual cap on unpaid leave.
9. **Gold answer:** Unpaid leave cannot exceed 30 working days in a single calendar year.
10. **Fact-family & fact references:** `unpaid-leave-cap` · `HR-F06` (HR-LEAVE-008_v1)
11. **Source document IDs, versions, effective dates & ACL:** `HR-LEAVE-008_v1` (effective `2026-01-01`, ACL `['hr', 'management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T011-1` (`HR-LEAVE-008_v1`, locator: `{"section": "2.1 Hạn mức tối đa và điều kiện xét duyệt", "paragraph_start": 12, "paragraph_end": 15}`):
      > Thời gian nghỉ không lương tối đa không vượt quá 30 ngày làm việc trong một năm dương lịch.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `b54504f3f3204819d13e0de54725fbf8294075a7dcd56bc3b21d359c622b050f`
16. **Dependency hashes:** `{"HR-LEAVE-008_v1": "4ad77793929f5e0759fcd4b17cbba8d2d40b78551af4aff274f0649085d05491"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 12. `test-012` (TEST)
1. **Question ID:** `test-012`
2. **Nguyên văn câu hỏi:** Theo HR-LEAVE-007, nhân viên được nghỉ ốm không cần giấy bác sĩ tối đa bao nhiêu ngày liên tiếp mỗi đợt bệnh và trần tự khai cả năm là bao nhiêu?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: exact_code` · `strata: [exact_code]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized general policy HR-LEAVE-007 v2 specifies the 2-consecutive-day and 6-day/year self-certified sick leave limits.
9. **Gold answer:** Tối đa 2 ngày liên tiếp mỗi đợt bệnh, với trần tự khai 6 ngày làm việc trong mỗi năm dương lịch.
10. **Fact-family & fact references:** `sick-leave-no-cert` · `HR-F05` (HR-LEAVE-007_v2)
11. **Source document IDs, versions, effective dates & ACL:** `HR-LEAVE-007_v2` (effective `2026-01-01`, ACL `['all']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T012-1` (`HR-LEAVE-007_v2`, locator: `{"page": 2, "section": "2 ngày liên tiếp cho mỗi đợt bệnh, với tổng trần nghỉ ốm tự khai không vượt quá 6 ngày làm việc trong một"}`):
      > 2 ngày liên tiếp cho mỗi đợt bệnh, với tổng trần nghỉ ốm tự khai không vượt quá 6 ngày làm việc trong một năm dương lịch.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `4174f16da822ec9af5e098003ea07c7fb34db555dc44192ff53145d79911cbcb`
16. **Dependency hashes:** `{"HR-LEAVE-007_v2": "6ee5f1692d014f6cb1e44d197196dd178e3a16d73a7c473ff674891e0653eda6"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 13. `test-013` (TEST)
1. **Question ID:** `test-013`
2. **Nguyên văn câu hỏi:** Theo Sổ tay nhân viên GEN-HBK-001, nhân viên chính thức đã hoàn thành thử việc được đăng ký tối đa bao nhiêu ngày làm việc tại nhà (WFH) mỗi tuần?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: exact_code` · `strata: [exact_code]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized general handbook GEN-HBK-001 v2 states the 2-day/week WFH allowance for permanent employees.
9. **Gold answer:** Nhân viên chính thức đã hoàn thành thử việc được đăng ký tối đa 02 ngày làm việc tại nhà (WFH) mỗi tuần.
10. **Fact-family & fact references:** `wfh_weekly_quota` · `FACT-GEN-006` (GEN-HBK-001_v1), `FACT-GEN-007` (GEN-HBK-001_v2)
11. **Source document IDs, versions, effective dates & ACL:** `GEN-HBK-001_v2` (effective `2026-01-01`, ACL `['all']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T013-1` (`GEN-HBK-001_v2`, locator: `{"page": 1, "section": "3.1 Hạn mức WFH mở rộng"}`):
      > Nhân viên chính thức đã hoàn thành thử việc được đăng ký tối đa 02 ngày làm việc tại nhà (WFH) mỗi tuần.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `7960c760ac56bd868561732cc0fb08d5164b6b58cd0ce90e033e38c1a6d810f7`
16. **Dependency hashes:** `{"GEN-HBK-001_v2": "67c0353a8970c08883b3580b4d22d00e4360658014b7222f4ed91f57fcafc666"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 14. `test-014` (TEST)
1. **Question ID:** `test-014`
2. **Nguyên văn câu hỏi:** Theo hướng dẫn GEN-IT-001, thời gian phản hồi cam kết (SLA) đối với sự cố IT mức P1 hiện tại là bao lâu?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: exact_code` · `strata: [exact_code]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized general IT guide GEN-IT-001 v2 states the active 30-minute P1 response SLA.
9. **Gold answer:** Thời gian phản hồi cam kết (Response SLA) đối với sự cố IT mức P1 là trong vòng 30 phút (thời gian xử lý mục tiêu là 04 giờ).
10. **Fact-family & fact references:** `it_p1_sla_and_refresh` · `FACT-GEN-012` (GEN-IT-001_v1), `FACT-GEN-013` (GEN-IT-001_v2)
11. **Source document IDs, versions, effective dates & ACL:** `GEN-IT-001_v2` (effective `2026-01-01`, ACL `['all']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T014-1` (`GEN-IT-001_v2`, locator: `{"line_start": 1, "line_end": 17}`):
      > **Nâng cấp cam kết SLA sự cố P1**: Rút ngắn thời gian phản hồi P1 từ 02 giờ xuống còn **30 phút** (xử lý mục tiêu giảm từ 08 giờ xuống 04 giờ)
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `19ca48359b9990e3dc1f50b0323f20a24c85bbb4ff194c1b7ab4afeffc1a413a`
16. **Dependency hashes:** `{"GEN-IT-001_v2": "c0a85d36f9277f50b3eaab431f899436f719bae8adc34da4b07f2363187f662c"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 15. `test-015` (TEST)
1. **Question ID:** `test-015`
2. **Nguyên văn câu hỏi:** Theo quy trình FIN-INV-001, EKA Tech áp dụng mức phạt chậm thanh toán là bao nhiêu đối với hóa đơn khách hàng quá hạn sau 45 ngày?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: vi` · `category: exact_code` · `strata: [exact_code]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized finance policy FIN-INV-001 v1 states the 0.05%/day late payment penalty after 45 days overdue.
9. **Gold answer:** Áp dụng phạt chậm thanh toán 0,05%/ngày (tương đương 18,25%/năm) tính trên số dư quá hạn chưa thanh toán đối với hóa đơn quá hạn sau 45 ngày kể từ ngày đến hạn.
10. **Fact-family & fact references:** `fin-inv-late-penalty` · `FACT-FIN-011` (FIN-INV-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `FIN-INV-001_v1` (effective `2026-01-01`, ACL `['finance']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T015-1` (`FIN-INV-001_v1`, locator: `{"page": 2, "section": "3.3 Chính sách phạt chậm thanh toán 0,05%/ngày sau 45 ngày"}`):
      > EKA Tech áp dụng phạt chậm thanh toán 0,05%/ngày (tương đương
      > 18,25%/năm) tính trên số dư quá hạn chưa thanh toán đối với các hóa đơn quá hạn sau 45 ngày kể từ ngày
      > đến hạn
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `a4d48a854367478cce8f60546c38680fa51f95ef09378865eced8afefef878a7`
16. **Dependency hashes:** `{"FIN-INV-001_v1": "af739ac1f28b0b111d6c1c1e542b032a6099d64c2b57a074f94f40fe700c2b17"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 16. `test-016` (TEST)
1. **Question ID:** `test-016`
2. **Nguyên văn câu hỏi:** Theo FIN-TAX-001, nhân viên phải nộp đầy đủ hồ sơ đăng ký giảm trừ gia cảnh người phụ thuộc trước ngày nào hàng tháng?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: vi` · `category: exact_code` · `strata: [exact_code]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized finance tax guide FIN-TAX-001 v1 states the 20th-of-the-month submission cutoff for dependent tax deductions.
9. **Gold answer:** Nhân viên phải nộp đầy đủ hồ sơ đăng ký giảm trừ gia cảnh trước ngày 20 hàng tháng trên cổng Nhân sự – Kế toán.
10. **Fact-family & fact references:** `fin-tax-dependent-deadline` · `FACT-FIN-013` (FIN-TAX-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `FIN-TAX-001_v1` (effective `2026-01-01`, ACL `['finance']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T016-1` (`FIN-TAX-001_v1`, locator: `{"section": "3.2 Thời hạn nộp hồ sơ giảm trừ gia cảnh trước ngày 20 hàng tháng", "paragraph_start": 17, "paragraph_end": 19}`):
      > nhân viên phải nộp đầy đủ hồ sơ đăng ký giảm trừ gia cảnh trước ngày 20 hàng tháng trên cổng Nhân sự – Kế toán.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `1988ba7416d3d5cfbc2a9ae26f2e0555fd98caa5908ab870314824388769b9d2`
16. **Dependency hashes:** `{"FIN-TAX-001_v1": "031e236fc799cff1a28c443a85599c88a5ea36d744aa3a2cd6f2774fb960666c"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 17. `test-017` (TEST)
1. **Question ID:** `test-017`
2. **Nguyên văn câu hỏi:** Theo quy định ENG-AI-001, điều kiện phê duyệt bắt buộc trước khi bật bất kỳ mô hình LLM, embedding hay AI agent nào trên môi trường production là gì?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: vi` · `category: exact_code` · `strata: [exact_code]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized engineering AI policy ENG-AI-001 v1 mandates valid AI Security Review Approval before production enablement.
9. **Gold answer:** Bắt buộc phải có văn bản phê duyệt Đánh giá Bảo mật AI (AI Security Review Approval) hợp lệ (mã kiểm soát AI-SEC-201).
10. **Fact-family & fact references:** `eng-ai-security-governance` · `F-ENG-015` (ENG-AI-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `ENG-AI-001_v1` (effective `2026-01-01`, ACL `['engineering']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T017-1` (`ENG-AI-001_v1`, locator: `{"page": 2, "section": "3. Quy trình duyệt đánh giá bảo mật trước khi đưa mô hình lên Production"}`):
      > bật trên môi trường production nếu **chưa có văn
      > bản phê duyệt Đánh giá Bảo mật AI (AI Security Review Approval)** hợp lệ (`AI-SEC-201`).
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `a2fd045b6af62e10fffbfeb2d5952cb920d8536ae23d62ffca4dc948be609fac`
16. **Dependency hashes:** `{"ENG-AI-001_v1": "693cf4fa46754f50a07c938c3c16d89d3274b23004b8bd27b7227385d87af93e"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 18. `test-018` (TEST)
1. **Question ID:** `test-018`
2. **Nguyên văn câu hỏi:** Theo chính sách MGT-IP-001, hệ thống phân loại tài liệu nội bộ tại EKA Tech gồm những mức nào?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `admin_user` · `role: admin` · `group_slugs: ["all", "hr", "engineering", "finance", "management"]`
6. **Language, category & strata:** `language: vi` · `category: exact_code` · `strata: [exact_code]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized management IP policy MGT-IP-001 v1 defines the four mandatory document classification tiers.
9. **Gold answer:** Gồm 4 mức phân loại bắt buộc: Public, Internal, Confidential và Restricted.
10. **Fact-family & fact references:** `mgt-doc-classification-tiers` · `MGT-FACT-012` (MGT-IP-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `MGT-IP-001_v1` (effective `2026-01-01`, ACL `['management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T018-1` (`MGT-IP-001_v1`, locator: `{"section": "3. Hệ thống phân loại tài liệu 4 cấp độ", "paragraph_start": 13, "paragraph_end": 14}`):
      > Toàn bộ tài liệu điện tử, tệp dữ liệu, bản ghi họp và tài liệu in ấn tại EKA Tech bắt buộc được phân loại vào đúng một trong **4 mức phân loại: Public, Internal, Confidential và Restricted**.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `b87465a8cad5271e8aac4e9ac444968bf7a44c24dfbfe65b638a0bf60e930329`
16. **Dependency hashes:** `{"MGT-IP-001_v1": "1eada47636b7c28c040ba634d3044874f3d3daaedf995dbf289c8792fbd2db54"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 19. `test-019` (TEST)
1. **Question ID:** `test-019`
2. **Nguyên văn câu hỏi:** Theo quy trình HR-ONB-001, mức hưởng lương trong thời gian thử việc đối với khối Kỹ thuật và các khối còn lại là bao nhiêu phần trăm?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_hr` · `role: employee` · `group_slugs: ["all", "hr"]`
6. **Language, category & strata:** `language: vi` · `category: exact_code` · `strata: [exact_code]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized HR onboarding policy HR-ONB-001 v2 states the 90% technical and 85% non-technical probation salary rates.
9. **Gold answer:** Mức hưởng lương thử việc là 90% mức lương chính thức cho các vị trí thuộc khối Kỹ thuật và 85% mức lương chính thức cho các khối còn lại.
10. **Fact-family & fact references:** `probation-salary` · `HR-F08` (HR-ONB-001_v1), `HR-F09` (HR-ONB-001_v2)
11. **Source document IDs, versions, effective dates & ACL:** `HR-ONB-001_v2` (effective `2026-01-01`, ACL `['hr']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T019-1` (`HR-ONB-001_v2`, locator: `{"section": "1.2 Tóm tắt 4 nội dung thay đổi so với Phiên bản 1.0", "paragraph_start": 8, "paragraph_end": 10}`):
      > Nâng mức hưởng thử việc lên **90% mức lương chính thức cho các vị trí thuộc khối Kỹ thuật**, trong khi giữ mức **85% mức lương chính thức cho các khối còn lại**
13. **Equivalent sufficient evidence sets:** [{"patch_id": "G2-EQUIV-test-019", "question_id": "test-019", "split": "test", "evidence_id": "E-T019-1", "equivalent_supports": [{"fixture_id": "GEN-HBK-001", "version": 2, "evidence_text": "thời gian thử việc tiêu chuẩn là 60 ngày dương lịch với mức 90% lương chính thức cho khối Kỹ thuật và 85% cho các khối khác."}], "merge_semantics": {"within_one_set": "AND", "between_sets_for_one_evidence_unit": "OR", "between_required_evidence_units": "AND", "new_required_evidence_units": 0}}]
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `032b58d426eeb734b10a754fbc30a7ecf48055434efee12ca32a162713b11db8`
16. **Dependency hashes:** `{"GEN-HBK-001_v2": "67c0353a8970c08883b3580b4d22d00e4360658014b7222f4ed91f57fcafc666", "HR-ONB-001_v2": "71e98cd2bc3430a252836bdcc7e28f4d2e29828129fed525b0a7354dca099c0d"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 20. `test-020` (TEST)
1. **Question ID:** `test-020`
2. **Nguyên văn câu hỏi:** According to ENG-DR-001, what are the Recovery Time Objective (RTO) targets for Tier-1 and Tier-2 services?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: en` · `category: exact_code` · `strata: [exact_code]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized engineering disaster recovery guide ENG-DR-001 v1 states Tier-1 and Tier-2 RTO targets.
9. **Gold answer:** Tier-1 RTO is 1 hour (60 minutes), and Tier-2 RTO is 8 hours.
10. **Fact-family & fact references:** `eng-dr-rpo-rto` · `F-ENG-016` (ENG-DR-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `ENG-DR-001_v1` (effective `2026-01-01`, ACL `['engineering']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T020-1` (`ENG-DR-001_v1`, locator: `{"section": "2.1 Interpreting RPO and RTO Measurements", "paragraph_start": 12, "paragraph_end": 14}`):
      > **Tier-1 RTO is 1 hour (60 minutes)**; **Tier-2 RTO is 8 hours**.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `89e4160e081a259ff16ce79a9b7d6cc691a142a68c9cf2a25c0cc4338acfc012`
16. **Dependency hashes:** `{"ENG-DR-001_v1": "a60d71e33b6b8dc918c83f842618b07ac332edf8d8ca2db23c393c691bb0f178"}`
17. **Known issues & static validation:** E-T020-1 (ENG-DR-001_v1): linearized/table span (check against rendered PDF/DOCX).

---

## 21. `test-021` (TEST)
1. **Question ID:** `test-021`
2. **Nguyên văn câu hỏi:** Under ENG-SEC-001, within how much time must an exposed secret or leaked credential be fully revoked and rotated after detection?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
6. **Language, category & strata:** `language: en` · `category: exact_code` · `strata: [exact_code]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized engineering security playbook ENG-SEC-001 v1 states the mandatory 1-hour secret revocation and rotation SLA.
9. **Gold answer:** Full revocation and credential rotation must be completed within 1 hour of detection (SEC-LEAK-001).
10. **Fact-family & fact references:** `eng-sec-vuln-sla` · `F-ENG-013` (ENG-SEC-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `ENG-SEC-001_v1` (effective `2026-01-01`, ACL `['engineering']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T021-1` (`ENG-SEC-001_v1`, locator: `{"section": "3.2 Mandatory 1-Hour Containment and Rotation Procedure", "line_start": 48, "line_end": 50}`):
      > Upon detection by `gitleaks`, GitHub Secret Scanning, or manual report, the owning squad and Security On-Call MUST complete full revocation and credential rotation within **1 hour** (`SEC-LEAK-001`):
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `d7d67e0b44f3253936ac44648a4f746ea325f8e166e42d9323db196120810fad`
16. **Dependency hashes:** `{"ENG-SEC-001_v1": "23c26c0c8d46cdd7cb0a8ee00e1b42b90b2668ba9e75015cacb628db0b8b75f8"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 22. `test-022` (TEST)
1. **Question ID:** `test-022`
2. **Nguyên văn câu hỏi:** Per FIN-PRC-001, what annual contract value threshold for software, cloud, or SaaS requires explicit Finance VP sign-off before execution?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: en` · `category: exact_code` · `strata: [exact_code]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized finance procurement policy FIN-PRC-001 v1 defines the >$25,000/year Finance VP sign-off threshold.
9. **Gold answer:** Any software, cloud, or SaaS contract exceeding $25,000/year requires explicit Finance VP sign-off in the procurement portal prior to vendor execution.
10. **Fact-family & fact references:** `fin-prc-saas-vp-signoff` · `FACT-FIN-006` (FIN-PRC-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `FIN-PRC-001_v1` (effective `2026-01-01`, ACL `['finance']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T022-1` (`FIN-PRC-001_v1`, locator: `{"section": "2.3 Mandatory Threshold Rules", "paragraph_start": 21, "paragraph_end": 22}`):
      > Any software, cloud, or SaaS contract exceeding $25,000/year requires explicit Finance VP sign-off in the procurement portal prior to vendor execution.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `b70fd29136b083cdb75bed6a2084dd0beaf5e26be7ce10dab300fd67395dd182`
16. **Dependency hashes:** `{"FIN-PRC-001_v1": "8d3eee976a6826427506cc35636575ea3ccba80cf7790b7d65acc9b3a1d07798"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 23. `test-023` (TEST)
1. **Question ID:** `test-023`
2. **Nguyên văn câu hỏi:** According to HR-PRF-001, what is the standard duration of a formal Performance Improvement Plan (PIP) at EKA Tech?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_hr` · `role: manager` · `group_slugs: ["all", "hr", "management"]`
6. **Language, category & strata:** `language: en` · `category: exact_code` · `strata: [exact_code]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized HR/management guide HR-PRF-001 v1 specifies the standard 60-calendar-day PIP duration.
9. **Gold answer:** Every formal PIP runs for a standard duration of 60 calendar days from the date the employee signs receipt of the written plan.
10. **Fact-family & fact references:** `performance-pip-duration` · `HR-F12` (HR-PRF-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `HR-PRF-001_v1` (effective `2026-01-01`, ACL `['hr', 'management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T023-1` (`HR-PRF-001_v1`, locator: `{"section": "5.1 Triggers and 60-Day Duration", "paragraph_start": 40, "paragraph_end": 42}`):
      > Every formal PIP at EKA Tech runs for a standard duration of 60 calendar days from the date the employee signs receipt of the written plan.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `1cc351057da58b12c93480b3641aec56b9b37e81bdb237bb26545bedb7d0c07b`
16. **Dependency hashes:** `{"HR-PRF-001_v1": "4b36479c134e0ed98551bad358f29f479f85c7a0507df16ae65e574fa40f1e9f"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 24. `test-024` (TEST)
1. **Question ID:** `test-024`
2. **Nguyên văn câu hỏi:** Under HR-TRN-001, what is the annual certification and learning reimbursement cap for eligible full-time employees?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_hr` · `role: employee` · `group_slugs: ["all", "hr"]`
6. **Language, category & strata:** `language: en` · `category: exact_code` · `strata: [exact_code]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized HR learning policy HR-TRN-001 v1 states the $800 USD annual reimbursement cap.
9. **Gold answer:** Eligible full-time employees receive an annual reimbursement cap of $800 USD per calendar year.
10. **Fact-family & fact references:** `training-reimbursement-cap` · `HR-F14` (HR-TRN-001_v1)
11. **Source document IDs, versions, effective dates & ACL:** `HR-TRN-001_v1` (effective `2026-01-01`, ACL `['hr', 'management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T024-1` (`HR-TRN-001_v1`, locator: `{"section": "2.1 Annual Reimbursement Cap of $800 USD", "line_start": 33, "line_end": 39}`):
      > EKA Tech provides every eligible full-time employee with an annual reimbursement cap of $800 USD per calendar year for pre-approved technical, professional, and HR certifications
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `15b7f98718f7b6c7c5e52cd9c460fa6c170a29cf20a863aaab5cee5b263f193e`
16. **Dependency hashes:** `{"HR-TRN-001_v1": "56e31f38d09ad6d7041047b2dbd5c406ca1b0268f0ff10fd94ccf5aa78ae8cca"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 25. `test-025` (TEST)
1. **Question ID:** `test-025`
2. **Nguyên văn câu hỏi:** In MGT-STR-001, what is EKA Tech's revised company-wide target ARR growth rate under the 2026–2028 strategic roadmap?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `admin_user` · `role: admin` · `group_slugs: ["all", "hr", "engineering", "finance", "management"]`
6. **Language, category & strata:** `language: en` · `category: exact_code` · `strata: [exact_code]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized management roadmap MGT-STR-001 v2 states the active 45% YoY ARR growth target.
9. **Gold answer:** The revised company-wide target ARR growth rate is 45% year-over-year (up from the 35% baseline in Version 1.0).
10. **Fact-family & fact references:** `mgt-arr-growth-target` · `MGT-FACT-001` (MGT-STR-001_v1), `MGT-FACT-002` (MGT-STR-001_v2)
11. **Source document IDs, versions, effective dates & ACL:** `MGT-STR-001_v2` (effective `2026-01-01`, ACL `['management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T025-1` (`MGT-STR-001_v2`, locator: `{"page": 1, "section": "1. Strategic Evolution and 2026–2028 Mandate"}`):
      > EKA Tech establishes a revised company-wide target ARR growth
      > rate of 45% year-over-year, up from the 35% baseline in Version 1.0.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `497e4031d7145c596f994826d111c8485e608734e10e7de0147847ce204d0058`
16. **Dependency hashes:** `{"MGT-STR-001_v2": "c43ebdfcf52c369efa1d1a4fb33b7ed85544fd51838dbe034757efffbfa3aa50"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 26. `test-026` (TEST)
1. **Question ID:** `test-026`
2. **Nguyên văn câu hỏi:** Neu cuoi nam nhan vien chua nghi het phep nam thi duoc chuyen toi da bao nhieu ngay sang quy 1 nam sau va khi nao het han?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: semantic` · `strata: [semantic, vi_unaccented]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized current leave policy states the 5-day Q1 carryover limit and March 31 23:59 expiration.
9. **Gold answer:** Được chuyển tối đa 5 ngày phép năm chưa sử dụng sang Quý 1 năm kế tiếp và số phép chuyển tiếp sẽ hết hạn vào 23:59 ngày 31/03.
10. **Fact-family & fact references:** `leave-carryover` · `HR-F02` (HR-LEAVE-007_v1), `HR-F03` (HR-LEAVE-007_v2)
11. **Source document IDs, versions, effective dates & ACL:** `HR-LEAVE-007_v2` (effective `2026-01-01`, ACL `['all']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T026-1` (`HR-LEAVE-007_v2`, locator: `{"page": 1, "section": "5 ngày phép năm chưa sử dụng sang Quý 1 năm kế tiếp. Số ngày phép chuyển tiếp được ưu tiên trừ trước"}`):
      > 5 ngày phép năm chưa sử dụng sang Quý 1 năm kế tiếp. Số ngày phép chuyển tiếp được ưu tiên trừ trước
      > khi nhân viên tạo đơn nghỉ trong Quý 1 và hết hạn vào 23:59 ngày 31/03.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `8bd23c16354e00cb9c44ff0c0889b526c27a023f6debfc4f1226de4faa0c087e`
16. **Dependency hashes:** `{"HR-LEAVE-007_v2": "6ee5f1692d014f6cb1e44d197196dd178e3a16d73a7c473ff674891e0653eda6"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 27. `test-027` (TEST)
1. **Question ID:** `test-027`
2. **Nguyên văn câu hỏi:** Chu ky doi moi laptop cap phat cho nhan vien cong ty hien nay la bao nhieu nam?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: semantic` · `strata: [semantic, vi_unaccented]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized general IT policy GEN-IT-001 v2 states the 3-year (36-month) laptop refresh cycle.
9. **Gold answer:** Chu kỳ đổi mới laptop được rút ngắn xuống còn 03 năm (36 tháng).
10. **Fact-family & fact references:** `test-laptop-refresh-cycle` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** `GEN-IT-001_v2` (effective `2026-01-01`, ACL `['all']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T027-1` (`GEN-IT-001_v2`, locator: `{"line_start": 1, "line_end": 17}`):
      > **Rút ngắn chu kỳ đổi mới laptop**: Giảm từ 04 năm (48 tháng) xuống còn **03 năm (36 tháng)**.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `b32cd0b2196d14f4bbc221d571ed64d351c092ea14e09896c34db707e6991e5f`
16. **Dependency hashes:** `{"GEN-IT-001_v2": "c0a85d36f9277f50b3eaab431f899436f719bae8adc34da4b07f2363187f662c"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 28. `test-028` (TEST)
1. **Question ID:** `test-028`
2. **Nguyên văn câu hỏi:** Nhan vien chinh thuc can dat toi thieu bao nhieu thang tham nien tinh den cuoi ngay 31/03 de duoc xet dieu chinh luong dinh ky toan cong ty?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
6. **Language, category & strata:** `language: vi` · `category: semantic` · `strata: [semantic, vi_unaccented]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** The finance principal can read the eligibility threshold for the regular April review in FIN-SAL-001 v2 section 4.1.
9. **Gold answer:** Nhân viên chính thức cần đủ tối thiểu 6 tháng thâm niên tính đến ngày 31/03 để được xét điều chỉnh lương định kỳ tháng 4.
10. **Fact-family & fact references:** `fin-sal-april-review-tenure` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** `FIN-SAL-001_v2` (effective `2026-01-01`, ACL `['finance']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T028-1` (`FIN-SAL-001_v2`, locator: `{"section": "4.1 Hai kỳ xét điều chỉnh lương trong năm", "paragraph_start": 35, "paragraph_end": 36}`):
      > 1. **Kỳ tháng 4 (Xét điều chỉnh định kỳ toàn công ty):** Áp dụng cho toàn thể nhân viên chính thức đủ tối thiểu 06 tháng thâm niên tính đến 31/03
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `9f8c5970c76a70a19c61a8a1817615a5583c57db33bcbc3d99ea7a6c32a4c80a`
16. **Dependency hashes:** `{"FIN-SAL-001_v2": "c684f2c045397103eca7189c08f7dd0cad61ad751c43aece0089f758b625c414"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 29. `test-029` (TEST)
1. **Question ID:** `test-029`
2. **Nguyên văn câu hỏi:** Nhan vien lam mat the ra vao van phong thi phai bao trong bao lau va phi cap lai tu lan mat thu hai la bao nhieu?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
6. **Language, category & strata:** `language: vi` · `category: semantic` · `strata: [semantic, vi_unaccented]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized office policy GEN-OFC-001 v1 states the 2-hour reporting window and 150,000 VND lost-badge replacement fee from the second loss onward.
9. **Gold answer:** Phải báo ngay Lễ tân hoặc gửi phiếu trên EKA-Office trong vòng 02 giờ; lần mất đầu được cấp lại miễn phí, từ lần mất thứ 02 trở đi đóng phí cấp lại 150.000 VND/lần.
10. **Fact-family & fact references:** `test-lost-badge-fee` · *(không có fact registry entry trực tiếp)*
11. **Source document IDs, versions, effective dates & ACL:** `GEN-OFC-001_v1` (effective `2026-01-01`, ACL `['all']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T029-1` (`GEN-OFC-001_v1`, locator: `{"line_start": 25, "line_end": 34}`):
      > Báo ngay Lễ tân hoặc gửi phiếu trên `EKA-Office` trong vòng **02 giờ** để vô hiệu hóa thẻ cũ.
    - `E-T029-2` (`GEN-OFC-001_v1`, locator: `{"line_start": 25, "line_end": 34}`):
      > Lần mất đầu tiên được cấp lại miễn phí; từ **lần mất thứ 02 trở đi**, nhân sự đóng phí cấp lại là **150.000 VND/lần**
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `fd56c32569cda2dfe6b9d5b01a9a9e3fde93221fa7c354bfdc773c20e470ff1c`
16. **Dependency hashes:** `{"GEN-OFC-001_v1": "51bcaa441ba9cdc89a56a5980d03260bd19f2938b95e85dc3f636c6cfc0c70ff"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 30. `test-030` (TEST)
1. **Question ID:** `test-030`
2. **Nguyên văn câu hỏi:** Hop dong doi tac co gia tri hoac thoi han vuot muc nao thi bat buoc phai duoc Tong Giam doc va Bo phan Phap che dong phe duyet?
3. **Split assignment & evaluation_group:** `test` · `ordinary_answerable`
4. **Evaluation_as_of:** `2026-01-01`
5. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
6. **Language, category & strata:** `language: vi` · `category: semantic` · `strata: [semantic, vi_unaccented]`
7. **Answerable & expected_policy:** `answerable: True` · `expected_policy: answer`
8. **Policy rationale:** Authorized management governance policy MGT-GOV-001 v2 states the >500M VND or >24-month CEO + Legal co-approval rule.
9. **Gold answer:** Mọi hợp đồng đối tác có giá trị trên 500 triệu VND hoặc có kỳ hạn trên 24 tháng bắt buộc phải được Tổng Giám đốc và Bộ phận Pháp chế (CEO + Legal) đồng phê duyệt trước khi ký kết.
10. **Fact-family & fact references:** `mgt-partner-contract-approval` · `MGT-FACT-005` (MGT-GOV-001_v1), `MGT-FACT-006` (MGT-GOV-001_v2)
11. **Source document IDs, versions, effective dates & ACL:** `MGT-GOV-001_v2` (effective `2026-01-01`, ACL `['management']`)
12. **Toàn văn required evidence spans & locators:**
    - `E-T030-1` (`MGT-GOV-001_v2`, locator: `{"section": "2.1 Quy định đồng phê duyệt hợp đồng đối tác vượt ngưỡng hoặc dài hạn", "paragraph_start": 18, "paragraph_end": 20}`):
      > mọi hợp đồng đối tác có giá trị trên 500 triệu VND hoặc có kỳ hạn trên 24 tháng bắt buộc phải được đồng phê duyệt bởi Tổng Giám đốc và Bộ phận Pháp chế (CEO + Legal) trước khi ký kết.
13. **Equivalent sufficient evidence sets:** Không có.
14. **Near_miss_sources:** Không có.
15. **Composite `content_sha256`:** `91fcec6dae55e5e98626837fbef1137cb58a8112937f5beb7db2d156e399692f`
16. **Dependency hashes:** `{"MGT-GOV-001_v2": "a56ca6a12eb3d72a0c5bf666e27954d4b2e943d9d1a2c674d5b5b07572e8db3d"}`
17. **Known issues & static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.
