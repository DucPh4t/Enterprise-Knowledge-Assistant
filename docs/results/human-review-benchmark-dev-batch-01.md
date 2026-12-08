# Human Review Benchmark — DEV Batch 01 (`dev-001` đến `dev-030`)

**Ngày xuất:** 2026-12-08 · **Số lượng:** 30 câu hỏi `dev` (`pending`). Không chứa model predictions, retrieval ranking hay metrics.

## Bảng Inventory DEV Batch 01

| # | Question ID | Language | Category | Expected Policy | Principal | Fact Family | `content_sha256` | Trạng thái |
|---:|---|---|---|---|---|---|---|---|
| 1 | `dev-001` | `en` | `exact_code` | `answer` | `employee_eng` | `eng-staging-reset` | `20d51ae0f8567915017697039b3b1f63cc0a6c1c0786aa4e0e4c9a9969fe29b3` | `pending` |
| 2 | `dev-002` | `vi` | `exact_code` | `answer` | `employee_eng` | `eng-git-pr-size` | `f9b68506939d4a6da1ab5f34f419da14fed9ab8ef6a0d92d0297a26221cbfb9f` | `pending` |
| 3 | `dev-003` | `en` | `exact_code` | `answer` | `employee_eng` | `eng-api-deprecation` | `bb73d9dea7aee4b90ed0e44b3a495a1fda0abeaec87677f8656e01496008a6c5` | `pending` |
| 4 | `dev-004` | `vi` | `exact_code` | `answer` | `employee_eng` | `eng-db-timeouts` | `8f9394cdb428c504fbf360869cf480166e486acfdb7511c4b4051db0d221ae01` | `pending` |
| 5 | `dev-005` | `vi` | `exact_code` | `answer` | `employee_general` | `holiday_overtime` | `d645681cffc812e29be7d6b5f9d9f18a5403fa3c2d23317a846e7dd9beda91db` | `pending` |
| 6 | `dev-006` | `vi` | `exact_code` | `answer` | `employee_general` | `meeting_room_checkin` | `cce19be51cee923280624a008f67b6e8cd56545f25e567e33aeac2b2079a0a41` | `pending` |
| 7 | `dev-007` | `en` | `exact_code` | `answer` | `employee_hr` | `contractor-access-expiry` | `84ff86f0a91327eee8589188f789d0a333417450292630869e5d7e13e32ab6fc` | `pending` |
| 8 | `dev-008` | `vi` | `exact_code` | `answer` | `employee_hr` | `offboarding-access-revocation` | `3d8399157635d93ad88aafc1f4b1f32d8e2ca2740b3b9743c8d4ffe8b6790552` | `pending` |
| 9 | `dev-009` | `vi` | `semantic` | `answer` | `employee_eng` | `eng-staging-reset` | `097332c1c4f00e2d3439e2505a0253e002c736f5409596af3ffad4b97372644e` | `pending` |
| 10 | `dev-010` | `en` | `semantic` | `answer` | `employee_eng` | `eng-api-pagination` | `85f990967e31c87522c2e9f4ed1baf9f96989721b491dca7dd2ee2eefea8c108` | `pending` |
| 11 | `dev-011` | `vi` | `semantic` | `answer` | `employee_finance` | `fin-prc-saas-security-review` | `a73de696461d6cfc51622bcd1ca0d4c345a2744002f933298cafb7fc33837845` | `pending` |
| 12 | `dev-012` | `en` | `semantic` | `answer` | `employee_finance` | `fin-prc-hardware-tagging` | `1e359e12e228de06fd651f7f2b5c2238bf56978e28b2c687ffc99e9508f91910` | `pending` |
| 13 | `dev-013` | `vi` | `semantic` | `answer` | `employee_general` | `rfc_review_timeline` | `773cefd54b1cb0e08dc6e1e26e216ee7370cf97080c41f0f3a66642708d00001` | `pending` |
| 14 | `dev-014` | `vi` | `semantic` | `answer` | `employee_general` | `lunch_allowance` | `754c64b76a968fc848b7168cfa72127dd4587447aa8f755fe3dc53b59fb986a8` | `pending` |
| 15 | `dev-015` | `en` | `semantic` | `answer` | `manager_hr` | `marriage-leave` | `028b94b8f7c57b4989b509f7f994a686148566e0fefe345b4ef08e5120fdcd01` | `pending` |
| 16 | `dev-016` | `en` | `semantic` | `answer` | `manager_general` | `mgt-dpa-breach-notification` | `26c3f978e8a945f94349a71ea31e24eaf7016025b3ad84d05bdfc31c2b1fc2b1` | `pending` |
| 17 | `dev-017` | `en` | `semantic` | `answer` | `manager_general` | `mgt-board-pack-lead-time` | `6f280b8cbc5230b83f96f38ef4c6196b861fb2ba106efb6d11c28b2e47c903b2` | `pending` |
| 18 | `dev-018` | `vi` | `semantic` | `answer` | `manager_general` | `mgt-hiring-approval` | `79af1e32d0d08ab4c300e2cd897f6aaba1b4ab308002c0ca69a4f407600f0b88` | `pending` |
| 19 | `dev-019` | `en` | `multi_evidence` | `answer` | `employee_eng` | `eng-db-timeouts` | `6da713aa41469da219bd33415e3f20330cfc01477c1072f4ff9f4d13c2a90418` | `pending` |
| 20 | `dev-020` | `en` | `multi_evidence` | `answer` | `employee_eng` | `eng-api-deprecation` | `507555afa96158100fc5f5e463f219a39669dd8a0b45c1038a57e70001e8b0d3` | `pending` |
| 21 | `dev-021` | `en` | `multi_evidence` | `answer` | `employee_finance` | `fin-prc-saas-security-review` | `26edfc4f46c8c1176f96029bc77e33856298aa57c76491057b3e288ee5f46377` | `pending` |
| 22 | `dev-022` | `vi` | `multi_evidence` | `answer` | `employee_hr` | `offboarding-access-revocation` | `8699fa7dfcd8e81d2c33855dc43953865546d64087287e4ab9650874a3f484a4` | `pending` |
| 23 | `dev-023` | `vi` | `multi_evidence` | `answer` | `employee_hr` | `contractor-final-review-and-settlement` | `9283f8a04adc739a62a94fe29791ff870899db37fb84341f2f99992f2f0a8109` | `pending` |
| 24 | `dev-024` | `en` | `multi_evidence` | `answer` | `employee_general` | `holiday_overtime` | `68fa5f6344dfde0d992ee07799354eeb9ef8b357e5cab86d4233cd14609215cd` | `pending` |
| 25 | `dev-025` | `en` | `multi_evidence` | `answer` | `manager_general` | `mgt-dpa-breach-notification` | `2d713ee21dd166fcfc61be283f9186fe73ce079d403504f159fce8aa48ea1700` | `pending` |
| 26 | `dev-026` | `en` | `table_numeric` | `answer` | `employee_eng` | `dev-api-rate-limit-ingestion` | `28a0445fa98ecfde45d5feefc94f952c50b0e69aafeca85755eeafa461423738` | `pending` |
| 27 | `dev-027` | `vi` | `table_numeric` | `answer` | `employee_finance` | `fin-exp-hospitality-cap` | `cd43f60d8df7b177d1bb038ac8a328bd4a5d1631e513b191948db9d31df0caf9` | `pending` |
| 28 | `dev-028` | `en` | `table_numeric` | `answer` | `employee_finance` | `fin-prc-saas-security-review` | `86b17b165e09f28e43d0e1889841325246fee4fb93c17054e4d63f18b2aeb135` | `pending` |
| 29 | `dev-029` | `vi` | `table_numeric` | `answer` | `employee_general` | `holiday_overtime` | `f8c3884c33ac9a0dd89ad21d7d10887b6843eff8071141088b145bd92f3fa27c` | `pending` |
| 30 | `dev-030` | `vi` | `table_numeric` | `answer` | `employee_general` | `leave-tenure-bonus` | `a7d8e0846fc5f253f773178afb215ae8aa360b5dc0e051d9e4123fc6d71d2b1e` | `pending` |

---

## 1. `dev-001`

1. **Question ID:** `dev-001`
2. **Nguyên văn câu hỏi:** Under ENG-DEP-001, what root cause triggers error code DEP-STG-108 and what is the immediate triage action?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: exact_code` · `strata: [exact_code]`
7. **Expected policy:** `answer` *(rationale: Authorized engineering principal querying active ENG-DEP-001 v1 error code table.)*
8. **Gold answer:** DEP-STG-108 is caused when the daily 02:00 UTC synthetic DB reset fails its checksum. The immediate triage action is to page Platform on-call in Slack (non-paging severity) and re-run `stg-db-seed-reset` manually.
9. **Fact-family ID & facts liên quan:** `eng-staging-reset` · facts trong registry: `F-ENG-001` (ENG-DEP-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `ENG-DEP-001_v1` (effective `2026-01-01`, ACL `['engineering']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E001` (`ENG-DEP-001_v1`, locator: `{"section": "5.2 Common Staging Error Codes and Triage Actions", "line_start": 128, "line_end": 137}`):
      > | `DEP-STG-108` | Daily `02:00 UTC` synthetic DB reset failed checksum | Page Platform on-call in Slack (non-paging severity); re-run `stg-db-seed-reset` manually |
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `20d51ae0f8567915017697039b3b1f63cc0a6c1c0786aa4e0e4c9a9969fe29b3`
14. **Dependency hashes:** `{"ENG-DEP-001_v1": "4a1644308635d235c9c3dc74e4a33592a2ec4ad0cecf309115be3f70994ab83e"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 2. `dev-002`

1. **Question ID:** `dev-002`
2. **Nguyên văn câu hỏi:** Theo tài liệu ENG-GIT-001, cảnh báo GIT-SIZE-WARN xuất hiện khi nào và tác giả PR cần xử lý như thế nào?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: exact_code` · `strata: [exact_code, cross_lingual_vi_to_en]`
7. **Expected policy:** `answer` *(rationale: Authorized engineering principal asking in Vietnamese against EN-only ENG-GIT-001 v1.)*
8. **Gold answer:** Cảnh báo `GIT-SIZE-WARN` xuất hiện khi tổng số dòng thay đổi ròng (net diff) vượt quá mức khuyến nghị 400 dòng. Tác giả cần tách PR thành các PR nhỏ hơn hoặc bổ sung giải trình bằng văn bản trong phần mô tả PR.
9. **Fact-family ID & facts liên quan:** `eng-git-pr-size` · facts trong registry: `F-ENG-002` (ENG-GIT-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `ENG-GIT-001_v1` (effective `2026-01-01`, ACL `['engineering']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E002` (`ENG-GIT-001_v1`, locator: `{"section": "6. Error Codes and Policy Exception Process", "line_start": 112, "line_end": 122}`):
      > `GIT-SIZE-WARN`: Net diff exceeds recommended `400 lines`. Split PR or add written justification in description.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `f9b68506939d4a6da1ab5f34f419da14fed9ab8ef6a0d92d0297a26221cbfb9f`
14. **Dependency hashes:** `{"ENG-GIT-001_v1": "4ed3e51afd9190cda47939bd6727455dd97b5c76a9d7600f92203793a3985c22"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 3. `dev-003`

1. **Question ID:** `dev-003`
2. **Nguyên văn câu hỏi:** What minimum notice period does policy code API-DEP-090 in ENG-API-001 require before removing an /api/v1 endpoint?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: exact_code` · `strata: [exact_code]`
7. **Expected policy:** `answer` *(rationale: Authorized engineering principal querying active ENG-API-001 v1 deprecation code.)*
8. **Gold answer:** The owning squad must provide at least 90 days’ deprecation notice before removing the endpoint.
9. **Fact-family ID & facts liên quan:** `eng-api-deprecation` · facts trong registry: `F-ENG-005` (ENG-API-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `ENG-API-001_v1` (effective `2026-01-01`, ACL `['engineering']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E003` (`ENG-API-001_v1`, locator: `{"section": "2.2 Deprecation Notice Window (`90 Days` Minimum)", "line_start": 25, "line_end": 34}`):
      > Before any `/api/v1` endpoint, query parameter, or response field may be removed or sunsetted, the owning squad MUST provide a minimum **90-day deprecation notice** (`API-DEP-090`)
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `bb73d9dea7aee4b90ed0e44b3a495a1fda0abeaec87677f8656e01496008a6c5`
14. **Dependency hashes:** `{"ENG-API-001_v1": "c54ab4f64bdc96c119879be753881c1629e290ace92fd2b0639fe1c8f4c2bac8"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 4. `dev-004`

1. **Question ID:** `dev-004`
2. **Nguyên văn câu hỏi:** Trong ENG-DB-001, khi migration bị hủy với mã lỗi DB-MIG-55P03 (lock_timeout = 5s), trình chạy migration sẽ thử lại theo cơ chế nào?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: exact_code` · `strata: [exact_code, cross_lingual_vi_to_en]`
7. **Expected policy:** `answer` *(rationale: Authorized engineering principal asking in Vietnamese against EN-only ENG-DB-001 v1.)*
8. **Gold answer:** Khi migration bị hủy với mã `DB-MIG-55P03` (`lock_timeout = 5s`), trình chạy migration chờ theo khoảng trễ ngẫu nhiên (randomized backoff) từ 10 giây đến 20 giây và tự động thử lại tối đa 2 lần (tối đa 3 lần thực thi tổng cộng tính cả lần đầu).
9. **Fact-family ID & facts liên quan:** `eng-db-timeouts` · facts trong registry: `F-ENG-004` (ENG-DB-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `ENG-DB-001_v1` (effective `2026-01-01`, ACL `['engineering']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E004` (`ENG-DB-001_v1`, locator: `{"page": 2, "section": "3.3 Retry Strategy on Lock Contention"}`):
      > When a migration aborts with `DB-MIG-55P03` (`lock_timeout = 5s`), the migration runner waits a randomized backoff of `10s–20s` and retries up to 2 times automatically (3 attempts total, including the initial attempt).
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `8f9394cdb428c504fbf360869cf480166e486acfdb7511c4b4051db0d221ae01`
14. **Dependency hashes:** `{"ENG-DB-001_v1": "49f8d78de58f74ff0010c57579d522b94b8c79f1d4e3ae74cede5eaa4e38e671"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 5. `dev-005`

1. **Question ID:** `dev-005`
2. **Nguyên văn câu hỏi:** Theo GEN-HOL-001, với công việc làm thêm giờ ngày lễ có kế hoạch, nhân viên phải tạo phiếu OT-REQ trên EKA-HR trước tối thiểu bao nhiêu giờ?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: exact_code` · `strata: [exact_code]`
7. **Expected policy:** `answer` *(rationale: Authorized general employee querying active GEN-HOL-001 v1 form code OT-REQ.)*
8. **Gold answer:** Nhân viên phải tạo phiếu `OT-REQ` trên `EKA-HR` trước tối thiểu 48 giờ so với thời điểm nghỉ lễ, nêu rõ phạm vi và mã ticket.
9. **Fact-family ID & facts liên quan:** `holiday_overtime` · facts trong registry: `FACT-GEN-003` (GEN-HOL-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `GEN-HOL-001_v1` (effective `2026-01-01`, ACL `['all']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E005` (`GEN-HOL-001_v1`, locator: `{"section": "5.1 Phê duyệt trước 48 giờ và xác nhận sau thực hiện", "paragraph_start": 37, "paragraph_end": 38}`):
      > Với công việc có kế hoạch, tạo phiếu `OT-REQ` trên `EKA-HR` trước tối thiểu **48 giờ** so với thời điểm nghỉ lễ, nêu rõ phạm vi và mã ticket.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `d645681cffc812e29be7d6b5f9d9f18a5403fa3c2d23317a846e7dd9beda91db`
14. **Dependency hashes:** `{"GEN-HOL-001_v1": "b2f96e6c2cd788fb41de1be7df89df0a2b9a64b249d6537066ebd62c89b8bbdd"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 6. `dev-006`

1. **Question ID:** `dev-006`
2. **Nguyên văn câu hỏi:** Theo tai lieu GEN-OFC-001, sau bao nhieu phut khong bam Check-in tren man hinh EKA-Room thi lich phong hop bi tu dong huy?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: exact_code` · `strata: [exact_code, vi_unaccented]`
7. **Expected policy:** `answer` *(rationale: Authorized general employee asking unaccented Vietnamese query against active GEN-OFC-001 v1.)*
8. **Gold answer:** Sau 15 phút kể từ giờ bắt đầu cuộc họp nếu người đặt phòng hoặc thành viên tham dự không bấm Check-in trên màn hình `EKA-Room`, hệ thống tự động hủy lịch và giải phóng phòng họp ngay lập tức.
9. **Fact-family ID & facts liên quan:** `meeting_room_checkin` · facts trong registry: `FACT-GEN-004` (GEN-OFC-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `GEN-OFC-001_v1` (effective `2026-01-01`, ACL `['all']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E006` (`GEN-OFC-001_v1`, locator: `{"line_start": 48, "line_end": 56}`):
      > Sau **15 phút** không check-in, hệ thống tự động hủy lịch và giải phóng phòng họp cho nhóm khác sử dụng ngay lập tức.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `cce19be51cee923280624a008f67b6e8cd56545f25e567e33aeac2b2079a0a41`
14. **Dependency hashes:** `{"GEN-OFC-001_v1": "51bcaa441ba9cdc89a56a5980d03260bd19f2938b95e85dc3f636c6cfc0c70ff"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 7. `dev-007`

1. **Question ID:** `dev-007`
2. **Nguyên văn câu hỏi:** Under HR-ONB-002, what email suffix and internal chat label are assigned to contractors and interns, and what is the default maximum IAM account validity?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_hr` · `role: employee` · `group_slugs: ["all", "hr"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: exact_code` · `strata: [exact_code, cross_lingual_en_to_vi]`
7. **Expected policy:** `answer` *(rationale: Authorized HR employee asking in English against VI-only HR-ONB-002 v1.)*
8. **Gold answer:** Contractors and interns receive partner email accounts with the `@contractor.ekatech.vn` suffix (displayed with the `[EXT]` label on internal chat), and their VPN and sandbox repository access are provisioned with a default maximum validity of 90 days.
9. **Fact-family ID & facts liên quan:** `contractor-access-expiry` · facts trong registry: `HR-F10` (HR-ONB-002_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `HR-ONB-002_v1` (effective `2026-01-01`, ACL `['hr']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E007a` (`HR-ONB-002_v1`, locator: `{"section": "3.2 Quy định cấp phát thiết bị và tài khoản giới hạn 90 ngày", "paragraph_start": 23, "paragraph_end": 26}`):
      > tài khoản email đối tác gắn hậu tố `@contractor.ekatech.vn` (hiển thị nhãn `[EXT]` trên hệ thống trò chuyện nội bộ)
    - `E007b` (`HR-ONB-002_v1`, locator: `{"section": "3.2 Quy định cấp phát thiết bị và tài khoản giới hạn 90 ngày", "paragraph_start": 23, "paragraph_end": 26}`):
      > tài khoản VPN và quyền truy cập kho mã nguồn thử nghiệm được cấp với thời hạn giới hạn mặc định tối đa 90 ngày.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `84ff86f0a91327eee8589188f789d0a333417450292630869e5d7e13e32ab6fc`
14. **Dependency hashes:** `{"HR-ONB-002_v1": "4c867dbe981abb997e430b7c4b75ec5e0587ee39d3e466df5d9c0f4f5f084d3c"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 8. `dev-008`

1. **Question ID:** `dev-008`
2. **Nguyên văn câu hỏi:** Theo quy chuẩn của quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống của nhân viên nghỉ việc tự nguyện theo quy trình thông thường trong vòng bao lâu?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_hr` · `role: employee` · `group_slugs: ["all", "hr"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: exact_code` · `strata: [exact_code]`
7. **Expected policy:** `answer` *(rationale: Authorized HR principal querying ordinary voluntary offboarding under HR-OFF-001; the two-hour SLA starts at the confirmed actual end of the final working period. Security-related involuntary termination uses the separate emergency rule.)*
8. **Gold answer:** IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ khi kết thúc giờ làm việc cuối cùng của nhân viên.
9. **Fact-family ID & facts liên quan:** `offboarding-access-revocation` · facts trong registry: `HR-F13` (HR-OFF-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `HR-OFF-001_v1` (effective `2026-01-01`, ACL `['hr']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E008` (`HR-OFF-001_v1`, locator: `{}`):
      > Theo quy chuẩn bắt buộc của quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập
      > hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `3d8399157635d93ad88aafc1f4b1f32d8e2ca2740b3b9743c8d4ffe8b6790552`
14. **Dependency hashes:** `{"HR-OFF-001_v1": "11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 9. `dev-009`

1. **Question ID:** `dev-009`
2. **Nguyên văn câu hỏi:** Nếu kỹ sư QA cần giữ nguyên dữ liệu trên môi trường staging qua khung giờ reset 02:00 UTC để chạy kiểm thử dài ngày thì có thể tạm hoãn tối đa bao lâu?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: semantic` · `strata: [semantic, cross_lingual_vi_to_en]`
7. **Expected policy:** `answer` *(rationale: Authorized engineering principal asking in Vietnamese against EN-only ENG-DEP-001 v1.)*
8. **Gold answer:** Đội ngũ có thể hoãn lần reset kế tiếp một lần, tối đa 24 giờ.
9. **Fact-family ID & facts liên quan:** `eng-staging-reset` · facts trong registry: `F-ENG-001` (ENG-DEP-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `ENG-DEP-001_v1` (effective `2026-01-01`, ACL `['engineering']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E009` (`ENG-DEP-001_v1`, locator: `{"section": "4.2 Requesting a Temporary Reset Pause", "line_start": 97, "line_end": 108}`):
      > requires staging data to persist across the `02:00 UTC` boundary for a multi-day soak test or external partner demo, they may pause the next scheduled reset once (maximum 24-hour deferral)
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `097332c1c4f00e2d3439e2505a0253e002c736f5409596af3ffad4b97372644e`
14. **Dependency hashes:** `{"ENG-DEP-001_v1": "4a1644308635d235c9c3dc74e4a33592a2ec4ad0cecf309115be3f70994ab83e"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 10. `dev-010`

1. **Question ID:** `dev-010`
2. **Nguyên văn câu hỏi:** For REST API collection pagination, what are the default and maximum page sizes, and what error is returned if a client sends a limit above the maximum?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: semantic` · `strata: [semantic]`
7. **Expected policy:** `answer` *(rationale: Authorized engineering principal querying active ENG-API-001 v1 pagination rules.)*
8. **Gold answer:** The default `limit` is 20 items when omitted and the maximum allowed is 100 items per request. Supplying `limit < 1` or `limit > 100` returns `HTTP 400 Bad Request` with error code `API-400-LIMIT` rather than silently clamping.
9. **Fact-family ID & facts liên quan:** `eng-api-pagination` · facts trong registry: `F-ENG-003` (ENG-API-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `ENG-API-001_v1` (effective `2026-01-01`, ACL `['engineering']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E010` (`ENG-API-001_v1`, locator: `{"section": "3.1 Cursor-Based Pagination Standard (`Default 20`, `Max 100`)", "line_start": 40, "line_end": 49}`):
      > **Default is `20` items** when omitted; **maximum allowed is `100` items** per request. Supplying `limit < 1` or `limit > 100` returns `HTTP 400 Bad Request` with error code `API-400-LIMIT`
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `85f990967e31c87522c2e9f4ed1baf9f96989721b491dca7dd2ee2eefea8c108`
14. **Dependency hashes:** `{"ENG-API-001_v1": "c54ab4f64bdc96c119879be753881c1629e290ace92fd2b0639fe1c8f4c2bac8"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 11. `dev-011`

1. **Question ID:** `dev-011`
2. **Nguyên văn câu hỏi:** Ngưỡng chi phí hằng tháng nào khiến một ứng dụng SaaS, dịch vụ cloud hoặc API bên thứ ba bắt buộc phải qua đánh giá An ninh thông tin và Quyền riêng tư dữ liệu trước khi ký hợp đồng?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: semantic` · `strata: [semantic, cross_lingual_vi_to_en]`
7. **Expected policy:** `answer` *(rationale: Authorized finance employee asking in Vietnamese against EN-only FIN-PRC-001 v1.)*
8. **Gold answer:** Bất kỳ ứng dụng SaaS, dịch vụ đám mây hoặc gói đăng ký API bên thứ ba nào có chi phí trên 500 USD/tháng đều bắt buộc hoàn tất đánh giá An ninh thông tin và Quyền riêng tư dữ liệu trước khi ký hợp đồng hoặc đăng ký thanh toán bằng thẻ tín dụng công ty.
9. **Fact-family ID & facts liên quan:** `fin-prc-saas-security-review` · facts trong registry: `FACT-FIN-005` (FIN-PRC-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `FIN-PRC-001_v1` (effective `2026-01-01`, ACL `['finance']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E011` (`FIN-PRC-001_v1`, locator: `{"section": "2.3 Mandatory Threshold Rules", "paragraph_start": 21, "paragraph_end": 22}`):
      > Any SaaS application, cloud service, or third-party API subscription costing more than $500/month requires a completed Information Security and Data Privacy review before contract signature
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `a73de696461d6cfc51622bcd1ca0d4c345a2744002f933298cafb7fc33837845`
14. **Dependency hashes:** `{"FIN-PRC-001_v1": "8d3eee976a6826427506cc35636575ea3ccba80cf7790b7d65acc9b3a1d07798"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 12. `dev-012`

1. **Question ID:** `dev-012`
2. **Nguyên văn câu hỏi:** How soon after receipt at EKA Tech facilities must capitalized hardware and office assets undergo physical asset tagging?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: semantic` · `strata: [semantic]`
7. **Expected policy:** `answer` *(rationale: Authorized finance employee querying active FIN-PRC-002 v1 asset tagging turnaround.)*
8. **Gold answer:** Every capitalized hardware device and office asset must undergo physical asset tagging within 48 hours of receipt at EKA Tech facilities.
9. **Fact-family ID & facts liên quan:** `fin-prc-hardware-tagging` · facts trong registry: `FACT-FIN-008` (FIN-PRC-002_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `FIN-PRC-002_v1` (effective `2026-01-01`, ACL `['finance']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E012` (`FIN-PRC-002_v1`, locator: `{"page": 3, "section": "4.2 Mandatory 48-Hour Asset Tagging Rule"}`):
      > every capitalized
      > hardware device and office asset must undergo physical asset tagging within 48 hours of receipt at EKA
      > Tech facilities.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `1e359e12e228de06fd651f7f2b5c2238bf56978e28b2c687ffc99e9508f91910`
14. **Dependency hashes:** `{"FIN-PRC-002_v1": "cd8a53c55db1a153654b3403027ae64116db7a1d81b509365fe6e80c6329104c"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 13. `dev-013`

1. **Question ID:** `dev-013`
2. **Nguyên văn câu hỏi:** Sau khi công bố bản nháp RFC hoàn chỉnh và thông báo trên kênh #rfc-announcements, người phản biện có bao nhiêu ngày làm việc để đọc, góp ý và xác nhận phê duyệt?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: semantic` · `strata: [semantic, cross_lingual_vi_to_en]`
7. **Expected policy:** `answer` *(rationale: Authorized general employee asking in Vietnamese against EN-only GEN-COM-001 v1.)*
8. **Gold answer:** Người phản biện có đúng 5 ngày làm việc để đọc, để lại nhận xét trực tiếp, nêu quan ngại kỹ thuật hoặc tuân thủ và xác nhận đồng thuận hay phản đối.
9. **Fact-family ID & facts liên quan:** `rfc_review_timeline` · facts trong registry: `FACT-GEN-005` (GEN-COM-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `GEN-COM-001_v1` (effective `2026-01-01`, ACL `['all']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E013` (`GEN-COM-001_v1`, locator: `{"line_start": 53, "line_end": 57}`):
      > Once an author publishes a complete RFC draft and announces it in `#rfc-announcements` and relevant stakeholder channels, reviewers have exactly **5 business days** to read,
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `773cefd54b1cb0e08dc6e1e26e216ee7370cf97080c41f0f3a66642708d00001`
14. **Dependency hashes:** `{"GEN-COM-001_v1": "1cf36444ddbfa59678fb926299b948dc42e870be1e279a8ee017e6b00a4e2e71"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 14. `dev-014`

1. **Question ID:** `dev-014`
2. **Nguyên văn câu hỏi:** Ngay nghi phep nam, nghi le co luong va ngay lam viec 0,5 ngay cong duoc tinh tro cap an trua nhu the nao?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: semantic` · `strata: [semantic, vi_unaccented]`
7. **Expected policy:** `answer` *(rationale: Authorized general employee asking unaccented Vietnamese query against active GEN-HBK-001 v2.)*
8. **Gold answer:** Ngày phép năm, nghỉ lễ có lương, nghỉ ốm BHXH và nghỉ không lương không hưởng trợ cấp ăn trưa; làm việc 0,5 ngày công hưởng 30.000 VND.
9. **Fact-family ID & facts liên quan:** `lunch_allowance` · facts trong registry: `FACT-GEN-001` (GEN-HBK-001_v1), `FACT-GEN-002` (GEN-HBK-001_v2)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `GEN-HBK-001_v2` (effective `2026-01-01`, ACL `['all']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E014` (`GEN-HBK-001_v2`, locator: `{"page": 2, "section": "4.1 Mức trợ cấp ăn trưa cập nhật"}`):
      > Ngày phép
      > năm, nghỉ lễ có lương, nghỉ ốm BHXH và nghỉ không lương không hưởng trợ cấp ăn trưa. Làm việc 0,5 ngày
      > công hưởng 30.000 VND.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `754c64b76a968fc848b7168cfa72127dd4587447aa8f755fe3dc53b59fb986a8`
14. **Dependency hashes:** `{"GEN-HBK-001_v2": "67c0353a8970c08883b3580b4d22d00e4360658014b7222f4ed91f57fcafc666"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 15. `dev-015`

1. **Question ID:** `dev-015`
2. **Nguyên văn câu hỏi:** How many paid working days are granted for an employee's own marriage versus a child's marriage?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `manager_hr` · `role: manager` · `group_slugs: ["all", "hr", "management"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: semantic` · `strata: [semantic, cross_lingual_en_to_vi]`
7. **Expected policy:** `answer` *(rationale: Authorized HR manager asking in English against VI-only HR-LEAVE-008 v1.)*
8. **Gold answer:** An employee receives 3 paid working days for their own marriage and 1 paid working day when their biological or legally adopted child gets married.
9. **Fact-family ID & facts liên quan:** `marriage-leave` · facts trong registry: `HR-F07` (HR-LEAVE-008_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `HR-LEAVE-008_v1` (effective `2026-01-01`, ACL `['hr', 'management']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E015` (`HR-LEAVE-008_v1`, locator: `{"section": "3.1 Nghỉ kết hôn hưởng nguyên lương", "paragraph_start": 21, "paragraph_end": 24}`):
      > 1. Bản thân nhân viên kết hôn được nghỉ 3 ngày làm việc hưởng nguyên lương. 2. Con đẻ hoặc con nuôi hợp pháp kết hôn được nghỉ 1 ngày làm việc hưởng nguyên lương.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `028b94b8f7c57b4989b509f7f994a686148566e0fefe345b4ef08e5120fdcd01`
14. **Dependency hashes:** `{"HR-LEAVE-008_v1": "4ad77793929f5e0759fcd4b17cbba8d2d40b78551af4aff274f0649085d05491"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 16. `dev-016`

1. **Question ID:** `dev-016`
2. **Nguyên văn câu hỏi:** What mandatory breach notification timeframe must be included in every EKA Tech vendor Data Processing Agreement, and is any exception allowed?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: semantic` · `strata: [semantic]`
7. **Expected policy:** `answer` *(rationale: Authorized management principal querying active MGT-VEN-001 v1 DPA breach clause.)*
8. **Gold answer:** A mandatory 72-hour breach notification clause must be incorporated in all Data Processing Agreements executed by EKA Tech without exception, requiring notification to `security-incidents@ekatech.example`.
9. **Fact-family ID & facts liên quan:** `mgt-dpa-breach-notification` · facts trong registry: `MGT-FACT-009` (MGT-VEN-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `MGT-VEN-001_v1` (effective `2026-01-01`, ACL `['management']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E016` (`MGT-VEN-001_v1`, locator: `{"section": "3.2 Enforcement of the 72-Hour Breach Notification Clause", "line_start": 59, "line_end": 63}`):
      > A mandatory 72-hour breach notification clause must be incorporated in all Data Processing Agreements executed by EKA Tech without exception.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `26c3f978e8a945f94349a71ea31e24eaf7016025b3ad84d05bdfc31c2b1fc2b1`
14. **Dependency hashes:** `{"MGT-VEN-001_v1": "4d326cb15a31d8823b2df213f9621b3188f5571d64b75fbce21c326fc42a7b8a"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 17. `dev-017`

1. **Question ID:** `dev-017`
2. **Nguyên văn câu hỏi:** How far in advance must the complete Board Pack be uploaded to the Encrypted Board Portal, and what is the rule for updates issued after that deadline?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: semantic` · `strata: [semantic, cross_lingual_en_to_vi]`
7. **Expected policy:** `answer` *(rationale: Authorized management principal asking in English against VI-only MGT-KPI-001 v1.)*
8. **Gold answer:** The complete Board Pack must be uploaded to the Encrypted Board Portal and announced to all Board members at least 5 working days before the official meeting date. Any subsequent updates may only be issued as a correction addendum of no more than 2 pages signed by the CEO.
9. **Fact-family ID & facts liên quan:** `mgt-board-pack-lead-time` · facts trong registry: `MGT-FACT-011` (MGT-KPI-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `MGT-KPI-001_v1` (effective `2026-01-01`, ACL `['management']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E017a` (`MGT-KPI-001_v1`, locator: `{"page": 2, "section": "3.1 Thời hạn gửi Board Pack trước tối thiểu 5 ngày làm việc"}`):
      > Cổng quản trị
      > mã hóa (Encrypted Board Portal) và gửi thông báo tới tất cả thành viên HĐQT **trước tối thiểu 5 ngày làm
      > việc** so với ngày họp chính thức.
    - `E017b` (`MGT-KPI-001_v1`, locator: `{"page": 2, "section": "3.1 Thời hạn gửi Board Pack trước tối thiểu 5 ngày làm việc"}`):
      > Mọi cập nhật phát sinh sau thời điểm này chỉ được phát hành dưới dạng
      > phụ lục đính chính không quá 2 trang có chữ ký duyệt của Tổng Giám đốc.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `6f280b8cbc5230b83f96f38ef4c6196b861fb2ba106efb6d11c28b2e47c903b2`
14. **Dependency hashes:** `{"MGT-KPI-001_v1": "029be677040915929f735739021ca5869239a0f2584ac3a5d1f625cfee57047a"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 18. `dev-018`

1. **Question ID:** `dev-018`
2. **Nguyên văn câu hỏi:** Doi voi tuyen dung moi trong dinh bien tai khu vuc APAC, ngoai co che dong phe duyet VP + HR thi can bo sung buoc ra soat nao?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: semantic` · `strata: [semantic, vi_unaccented]`
7. **Expected policy:** `answer` *(rationale: Authorized management principal asking unaccented Vietnamese query against active MGT-GOV-001 v2.)*
8. **Gold answer:** Phê duyệt tuyển dụng mới trong định biên vẫn áp dụng cơ chế đồng phê duyệt VP + HR; riêng tuyển dụng tại khu vực APAC phải bổ sung rà soát khung lương và nghĩa vụ lao động sở tại.
9. **Fact-family ID & facts liên quan:** `mgt-hiring-approval` · facts trong registry: `MGT-FACT-007` (MGT-GOV-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `MGT-GOV-001_v2` (effective `2026-01-01`, ACL `['management']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E018` (`MGT-GOV-001_v2`, locator: `{"section": "2.2 Kiểm soát tuyển dụng và giới hạn ủy quyền", "paragraph_start": 21, "paragraph_end": 22}`):
      > áp dụng cơ chế đồng phê duyệt VP + HR nhằm giữ tỷ lệ quỹ lương đúng ngân sách. Riêng tuyển dụng tại khu vực APAC phải bổ sung rà soát khung lương và nghĩa vụ lao động sở tại.
12. **Equivalent sufficient evidence sets:** [{"patch_id": "G4-EQUIV-dev-018", "question_id": "dev-018", "split": "dev", "evidence_id": "E018", "equivalent_supports": [{"fixture_id": "HR-REC-001", "version": 1, "evidence_text": "VP phụ trách khối và Giám đốc Nhân sự đồng phê duyệt cuối; mục tiêu xử lý là 2 ngày làm việc. Yêu cầu ngoài định biên hoặc từ cấp Director trở lên do VP phụ trách khối đề xuất, HR và CFO thẩm định, Tổng Giám đốc phê duyệt cuối. Với tuyển dụng tại APAC, hồ sơ cần thêm rà soát khung lương và nghĩa vụ lao động sở tại trước khi trình phê duyệt."}], "merge_semantics": {"within_one_set": "AND", "between_sets_for_one_evidence_unit": "OR", "between_required_evidence_units": "AND", "new_required_evidence_units": 0}}]
13. **Content SHA-256 (composite review item):** `79af1e32d0d08ab4c300e2cd897f6aaba1b4ab308002c0ca69a4f407600f0b88`
14. **Dependency hashes:** `{"MGT-GOV-001_v2": "a56ca6a12eb3d72a0c5bf666e27954d4b2e943d9d1a2c674d5b5b07572e8db3d"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 19. `dev-019`

1. **Question ID:** `dev-019`
2. **Nguyên văn câu hỏi:** What lock_timeout setting is mandated for PostgreSQL schema migrations in ENG-DB-001, and what happens in staging under ENG-DEP-001 if the pre-deploy migration job exits non-zero?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: multi_evidence` · `strata: [multi_evidence]`
7. **Expected policy:** `answer` *(rationale: Authorized engineering principal combining migration lock timeout in ENG-DB-001 v1 with staging rollback behavior in ENG-DEP-001 v1.)*
8. **Gold answer:** ENG-DB-001 enforces `lock_timeout = '5s'` (5000ms), aborting DDL with SQLSTATE `55P03` if a table lock is not acquired within 5 seconds. In staging under ENG-DEP-001, if the pre-deploy migration job exits non-zero, ArgoCD aborts the rollout (`DEP-STG-107`) and posts the tail of `stderr` to `#eng-staging-deploys`.
9. **Fact-family ID & facts liên quan:** `eng-db-timeouts` · facts trong registry: `F-ENG-004` (ENG-DB-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `ENG-DB-001_v1` (effective `2026-01-01`, ACL `['engineering']`), `ENG-DEP-001_v1` (effective `2026-01-01`, ACL `['engineering']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E019a` (`ENG-DB-001_v1`, locator: `{"page": 2, "section": "3.1 Enforced Migration Timeout Settings (`5s` Lock / `15s` Statement)"}`):
      > **`lock_timeout = '5s'`** (`5000ms`): If a migration cannot acquire its required table lock within **5
      > seconds**, PostgreSQL immediately aborts the DDL statement with SQLSTATE `55P03`
    - `E019b` (`ENG-DEP-001_v1`, locator: `{"section": "3.2 Stage 2: Pre-Deploy Schema Migration", "line_start": 56, "line_end": 58}`):
      > If the migration job exits non-zero, ArgoCD aborts the rollout (`DEP-STG-107`) and posts the tail of `stderr` to `#eng-staging-deploys`.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `6da713aa41469da219bd33415e3f20330cfc01477c1072f4ff9f4d13c2a90418`
14. **Dependency hashes:** `{"ENG-DB-001_v1": "49f8d78de58f74ff0010c57579d522b94b8c79f1d4e3ae74cede5eaa4e38e671", "ENG-DEP-001_v1": "4a1644308635d235c9c3dc74e4a33592a2ec4ad0cecf309115be3f70994ab83e"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 20. `dev-020`

1. **Question ID:** `dev-020`
2. **Nguyên văn câu hỏi:** Under ENG-API-001, what minimum notice period and proactive day-60 tracking are required for deprecating an /api/v1 endpoint, and where is failure code API-DEP-090 automatically enforced?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: multi_evidence` · `strata: [multi_evidence]`
7. **Expected policy:** `answer` *(rationale: Authorized engineering principal synthesizing deprecation telemetry and CI enforcement across two chunks of ENG-API-001 v1.)*
8. **Gold answer:** Owning squads must provide at least a 90-day deprecation notice (`API-DEP-090`), monitor callers via Prometheus `deprecated_route`, and proactively file migration tickets at day 60 for internal services still calling the route. Failure code `API-DEP-090` is automatically enforced in both CI and staging contract tests.
9. **Fact-family ID & facts liên quan:** `eng-api-deprecation` · facts trong registry: `F-ENG-005` (ENG-API-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `ENG-API-001_v1` (effective `2026-01-01`, ACL `['engineering']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E020a` (`ENG-API-001_v1`, locator: `{"section": "2.2 Deprecation Notice Window (`90 Days` Minimum)", "line_start": 25, "line_end": 34}`):
      > Monitor remaining callers via Prometheus label `deprecated_route="/api/v1/..."` and proactively file migration tickets for any internal service still invoking the route at day 60.
    - `E020b` (`ENG-API-001_v1`, locator: `{"section": "6.1 Contract Verification in CI", "line_start": 115, "line_end": 128}`):
      > `API-DEP-090` (premature removal before 90-day sunset), `API-400-LIMIT`, and `API-400-IDEMPOTENCY` are enforced automatically in both CI and staging contract tests.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `507555afa96158100fc5f5e463f219a39669dd8a0b45c1038a57e70001e8b0d3`
14. **Dependency hashes:** `{"ENG-API-001_v1": "c54ab4f64bdc96c119879be753881c1629e290ace92fd2b0639fe1c8f4c2bac8"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 21. `dev-021`

1. **Question ID:** `dev-021`
2. **Nguyên văn câu hỏi:** For a SaaS tool costing $800/month, how many business days does the Security team take to complete vetting, and can an employee purchase it on a corporate P-Card?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: multi_evidence` · `strata: [multi_evidence]`
7. **Expected policy:** `answer` *(rationale: Authorized finance employee combining Security vetting SLA and P-Card ceiling across two chunks of FIN-PRC-001 v1.)*
8. **Gold answer:** Because the tool exceeds $500/month, the Security team evaluates its attestations, encryption, data residency, and sub-processors within 5 business days. It cannot be bought on a corporate P-Card because P-Cards are restricted to low-risk developer utilities under $500/month after IT catalog registration.
9. **Fact-family ID & facts liên quan:** `fin-prc-saas-security-review` · facts trong registry: `FACT-FIN-005` (FIN-PRC-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `FIN-PRC-001_v1` (effective `2026-01-01`, ACL `['finance']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E021a` (`FIN-PRC-001_v1`, locator: `{"section": "3.1 Step-by-Step Procurement Process", "paragraph_start": 24, "paragraph_end": 25}`):
      > For any SaaS exceeding $500/month, or handling corporate/confidential/restricted data, or integrating with SSO regardless of price (including at or below $500/month), the Security team evaluates SOC 2 Type II or ISO 27001 attestations, encryption standards, data residency, and sub-processor lists within 5 business days.
    - `E021b` (`FIN-PRC-001_v1`, locator: `{"section": "4.3 Prohibition of Shadow IT and Personal Credit Card Purchases", "paragraph_start": 33, "paragraph_end": 34}`):
      > Corporate procurement cards (P-Cards) may be used for low-risk developer utilities under $500/month only after IT catalog registration.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `26edfc4f46c8c1176f96029bc77e33856298aa57c76491057b3e288ee5f46377`
14. **Dependency hashes:** `{"FIN-PRC-001_v1": "8d3eee976a6826427506cc35636575ea3ccba80cf7790b7d65acc9b3a1d07798"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 22. `dev-022`

1. **Question ID:** `dev-022`
2. **Nguyên văn câu hỏi:** Theo HR-OFF-001, vào ngày làm việc cuối cùng của nhân viên nghỉ việc tự nguyện theo quy trình thông thường, quản lý phải nghiệm thu bàn giao công việc lúc nào, laptop, sạc, khóa FIDO2 và các tài sản còn lại phải trả lúc nào, và IT Security có bao lâu để thu hồi quyền truy cập?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_hr` · `role: employee` · `group_slugs: ["all", "hr"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: multi_evidence` · `strata: [multi_evidence]`
7. **Expected policy:** `answer` *(rationale: Authorized HR principal querying ordinary voluntary offboarding under HR-OFF-001; the two-hour SLA starts at the confirmed actual end of the final working period. Security-related involuntary termination uses the separate emergency rule.)*
8. **Gold answer:** Quản lý trực tiếp nghiệm thu và ký xác nhận bàn giao chậm nhất lúc 15:00. Nhân viên hoàn trả laptop, sạc gốc và khóa FIDO2 chậm nhất lúc 16:00, rồi hoàn trả các tài sản cấp phát còn lại trước 16:30. IT Security thu hồi toàn bộ quyền truy cập trong vòng 2 giờ kể từ khi kết thúc giờ làm việc cuối cùng.
9. **Fact-family ID & facts liên quan:** `offboarding-access-revocation` · facts trong registry: `HR-F13` (HR-OFF-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `HR-OFF-001_v1` (effective `2026-01-01`, ACL `['hr']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E022a` (`HR-OFF-001_v1`, locator: `{}`):
      > Quản lý trực tiếp có trách nhiệm nghiệm thu và ký xác nhận hoàn tất bàn giao công việc chậm nhất vào 15:00 của ngày làm việc cuối cùng.
    - `E022b` (`HR-OFF-001_v1`, locator: `{}`):
      > Nhân viên hoàn trả laptop, bộ sạc gốc và khóa bảo mật FIDO2 (gồm YubiKey) cho IT Support chậm nhất 16:00 ngày làm việc cuối cùng theo `GEN-IT-001` v2.0.
    - `E022c` (`HR-OFF-001_v1`, locator: `{}`):
      > Trước 16:30 cùng ngày, nhân viên hoàn trả các tài sản cấp phát còn lại tại IT Support hoặc Hành chính, gồm màn hình phụ, thiết bị kiểm thử, thẻ nhân viên, thẻ từ tòa nhà và thẻ gửi xe.
    - `E-dev-022-4` (`HR-OFF-001_v1`, locator: `{}`):
      > Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên
12. **Equivalent sufficient evidence sets:** [{"patch_id": "G5-EQUIV-dev-022", "question_id": "dev-022", "split": "dev", "evidence_id": "E022b", "equivalent_supports": [{"fixture_id": "GEN-IT-001", "version": 2, "evidence_text": "Khi nghỉ việc, bàn giao đủ laptop, sạc và khóa FIDO2 chậm nhất 16:00 ngày làm việc cuối cùng."}], "merge_semantics": {"within_one_set": "AND", "between_sets_for_one_evidence_unit": "OR", "between_required_evidence_units": "AND", "new_required_evidence_units": 0}}]
13. **Content SHA-256 (composite review item):** `8699fa7dfcd8e81d2c33855dc43953865546d64087287e4ab9650874a3f484a4`
14. **Dependency hashes:** `{"HR-OFF-001_v1": "11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 23. `dev-023`

1. **Question ID:** `dev-023`
2. **Nguyên văn câu hỏi:** Khi cong tac vien hoac thuc tap sinh sap ket thuc hop dong, nguoi huong dan phai danh gia tong ket truoc bao nhieu ngay lam viec va Ke toan phai chi tra thu lao quyet toan trong bao lau ke tu khi nhan du bien ban nghiem thu da ky?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_hr` · `role: employee` · `group_slugs: ["all", "hr"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: multi_evidence` · `strata: [multi_evidence, vi_unaccented]`
7. **Expected policy:** `answer` *(rationale: The HR principal can read HR-ONB-002 v1. The final performance review and final payment SLA are separate requirements in sections 5.1 and 5.2.)*
8. **Gold answer:** Người hướng dẫn đánh giá tổng kết trước ngày kết thúc hợp đồng ít nhất 15 ngày làm việc. Kế toán chi trả thù lao quyết toán trong vòng 10 ngày làm việc sau khi có biên bản nghiệm thu đầy đủ chữ ký.
9. **Fact-family ID & facts liên quan:** `contractor-final-review-and-settlement` · facts trong registry: `F-HR-DEV-CONTRACTOR-EXIT-REVIEW` (HR-ONB-002_v1), `F-HR-DEV-CONTRACTOR-EXIT-PAY` (HR-ONB-002_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `HR-ONB-002_v1` (effective `2026-01-01`, ACL `['hr']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E023a` (`HR-ONB-002_v1`, locator: `{"section": "5.1 Đánh giá và lộ trình chuyển đổi sang nhân viên chính thức", "paragraph_start": 36, "paragraph_end": 37}`):
      > Người hướng dẫn (Supervisor) thực hiện đánh giá giữa kỳ sau 6 tuần và đánh giá tổng kết trước ngày kết thúc hợp đồng ít nhất 15 ngày làm việc.
    - `E023b` (`HR-ONB-002_v1`, locator: `{"section": "5.2 Thủ tục nghiệm thu và kết thúc hợp đồng", "paragraph_start": 38, "paragraph_end": 39}`):
      > Bộ phận Kế toán chi trả thù lao quyết toán trong vòng 10 ngày làm việc sau khi có biên bản nghiệm thu đầy đủ chữ ký.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `9283f8a04adc739a62a94fe29791ff870899db37fb84341f2f99992f2f0a8109`
14. **Dependency hashes:** `{"HR-ONB-002_v1": "4c867dbe981abb997e430b7c4b75ec5e0587ee39d3e466df5d9c0f4f5f084d3c"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 24. `dev-024`

1. **Question ID:** `dev-024`
2. **Nguyên văn câu hỏi:** Under EKA Tech's holiday policy, how many total paid holidays do employees receive each year, and what are the overtime pay multipliers for daytime versus nighttime holiday work?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: multi_evidence` · `strata: [multi_evidence, cross_lingual_en_to_vi]`
7. **Expected policy:** `answer` *(rationale: Authorized general employee asking in English across two chunks of VI-only GEN-HOL-001 v1.)*
8. **Gold answer:** Employees receive 12 paid holidays per year (11 statutory public holidays plus 1 company founding day on May 15). Daytime holiday overtime (06:00–22:00) is paid at 300% of the standard hourly rate, and nighttime holiday overtime (22:00–06:00) is paid at a combined multiplier of 390%.
9. **Fact-family ID & facts liên quan:** `holiday_overtime` · facts trong registry: `FACT-GEN-003` (GEN-HOL-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `GEN-HOL-001_v1` (effective `2026-01-01`, ACL `['all']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E024a` (`GEN-HOL-001_v1`, locator: `{"section": "2.1 Tổng 12 ngày nghỉ lễ mỗi năm (11 ngày luật định + 01 ngày công ty)", "paragraph_start": 8, "paragraph_end": 15}`):
      > được nghỉ làm việc hưởng 100% lương trong **12 ngày/năm**, gồm 11 ngày nghỉ lễ, Tết luật định và 01 ngày nghỉ đặc biệt kỷ niệm Ngày thành lập công ty EKA Tech (15/05 hằng năm).
    - `E024b` (`GEN-HOL-001_v1`, locator: `{"section": "3.2 Hệ số thanh toán lương làm thêm giờ ngày lễ", "paragraph_start": 22, "paragraph_end": 24}`):
      > Hệ số thanh toán lương làm thêm giờ ngày lễ, Tết là **300%** đơn giá giờ chuẩn
    - `E024c` (`GEN-HOL-001_v1`, locator: `{"section": "3.2 Hệ số thanh toán lương làm thêm giờ ngày lễ", "paragraph_start": 22, "paragraph_end": 24}`):
      > **OT ban đêm (22:00–06:00)**: Gồm 300% làm thêm ngày lễ cộng 30% phụ cấp làm đêm cộng 20% đơn giá giờ làm thêm ban ngày của ngày lễ (60%), đạt tổng hệ số **390%** đơn giá giờ chuẩn.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `68fa5f6344dfde0d992ee07799354eeb9ef8b357e5cab86d4233cd14609215cd`
14. **Dependency hashes:** `{"GEN-HOL-001_v1": "b2f96e6c2cd788fb41de1be7df89df0a2b9a64b249d6537066ebd62c89b8bbdd"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 25. `dev-025`

1. **Question ID:** `dev-025`
2. **Nguyên văn câu hỏi:** Under MGT-VEN-001, what are the mandatory deadlines for vendor breach notification, revoking vendor API/SSO credentials after contract expiration, and receiving the vendor's Certificate of Data Destruction?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: multi_evidence` · `strata: [multi_evidence]`
7. **Expected policy:** `answer` *(rationale: Authorized management principal synthesizing DPA breach and vendor offboarding SLAs across two chunks of MGT-VEN-001 v1.)*
8. **Gold answer:** Every vendor DPA must enforce a 72-hour breach notification clause. Upon contract expiration, IT Operations and Security revoke all API keys, OAuth grants, SSO applications, service accounts, and firewall rules within 24 hours, and Legal tracks receipt of the mandatory Certificate of Data Destruction within 30 calendar days.
9. **Fact-family ID & facts liên quan:** `mgt-dpa-breach-notification` · facts trong registry: `MGT-FACT-009` (MGT-VEN-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `MGT-VEN-001_v1` (effective `2026-01-01`, ACL `['management']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E025a` (`MGT-VEN-001_v1`, locator: `{"section": "3.2 Enforcement of the 72-Hour Breach Notification Clause", "line_start": 59, "line_end": 63}`):
      > A mandatory 72-hour breach notification clause must be incorporated in all Data Processing Agreements executed by EKA Tech without exception.
    - `E025b` (`MGT-VEN-001_v1`, locator: `{"section": "5. Offboarding, Access Revocation, and Policy Compliance", "line_start": 78, "line_end": 82}`):
      > IT Operations and Security revoke all API keys, OAuth grants, SSO applications, service accounts, and firewall rules within 24 hours of contract expiration.
    - `E025c` (`MGT-VEN-001_v1`, locator: `{"section": "5. Offboarding, Access Revocation, and Policy Compliance", "line_start": 78, "line_end": 82}`):
      > Legal tracks receipt of the vendor's mandatory Certificate of Data Destruction within 30 calendar days
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `2d713ee21dd166fcfc61be283f9186fe73ce079d403504f159fce8aa48ea1700`
14. **Dependency hashes:** `{"MGT-VEN-001_v1": "4d326cb15a31d8823b2df213f9621b3188f5571d64b75fbce21c326fc42a7b8a"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 26. `dev-026`

1. **Question ID:** `dev-026`
2. **Nguyên văn câu hỏi:** In the rate limit matrix in ENG-API-001, what are the sustained rate, burst allowance, key scope, and rejection code for the Ingestion Write tier?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: table_numeric` · `strata: [table_numeric]`
7. **Expected policy:** `answer` *(rationale: The engineering principal can read the Ingestion Write row of the rate limit matrix in ENG-API-001 v1.)*
8. **Gold answer:** Ingestion Write has a sustained rate of 20 requests per minute and allows a burst of 5 requests per 10 seconds. The limit is per principal, with a 120 requests per minute limit per tenant. The rejection code is API-429-INGEST.
9. **Fact-family ID & facts liên quan:** `dev-api-rate-limit-ingestion` · facts trong registry: `F-ENG-DEV-INGEST-RATE-LIMIT` (ENG-API-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `ENG-API-001_v1` (effective `2026-01-01`, ACL `['engineering']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E026` (`ENG-API-001_v1`, locator: `{"section": "5.1 Standard API Control and Rate Limit Matrix", "line_start": 80, "line_end": 88}`):
      > | **Ingestion Write** | `POST /api/v1/documents/upload`, `POST /api/v1/reindex` | `20 req/min` | `5 req/10s` | Per principal (`120 req/min` per tenant) | `API-429-INGEST` |
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `28a0445fa98ecfde45d5feefc94f952c50b0e69aafeca85755eeafa461423738`
14. **Dependency hashes:** `{"ENG-API-001_v1": "c54ab4f64bdc96c119879be753881c1629e290ace92fd2b0639fe1c8f4c2bac8"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 27. `dev-027`

1. **Question ID:** `dev-027`
2. **Nguyên văn câu hỏi:** Theo bieu han muc chi tieu cap nhat trong FIN-EXP-003, chi phi tiep khach doi tac toi da moi nguoi co khac nhau giua cap Nhan vien (L1-L3), Quan ly (L4-L5) va Giam doc khoi (L6+) khong, va can chung tu chinh nao?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: table_numeric` · `strata: [table_numeric, vi_unaccented]`
7. **Expected policy:** `answer` *(rationale: Authorized finance employee querying unaccented Vietnamese against active FIN-EXP-003 v2 hospitality table row.)*
8. **Gold answer:** Không khác nhau: cả ba cấp Nhân viên (L1–L3), Quản lý (L4–L5) và Giám đốc khối (L6+) đều áp dụng chung mức tối đa 750.000 VND/người; chứng từ chính gồm hóa đơn VAT, phiếu món ăn và danh sách khách.
9. **Fact-family ID & facts liên quan:** `fin-exp-hospitality-cap` · facts trong registry: `FACT-FIN-003` (FIN-EXP-003_v1), `FACT-FIN-004` (FIN-EXP-003_v2)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `FIN-EXP-003_v2` (effective `2026-01-01`, ACL `['finance']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E027` (`FIN-EXP-003_v2`, locator: `{"page": 2, "section": "3.1 Biểu hạn mức chi tiêu cập nhật"}`):
      > Chi phí tiếp khách đối
      > tác
      > Tối đa 750.000/người
      > Tối đa 750.000/người
      > Tối đa 750.000/người
      > Hóa đơn VAT, phiếu
      > món ăn, danh sách
      > khách
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `cd43f60d8df7b177d1bb038ac8a328bd4a5d1631e513b191948db9d31df0caf9`
14. **Dependency hashes:** `{"FIN-EXP-003_v2": "2ccc8a1d5ea7845c94625019546e5a2ca9280228a3a9ae0613627331e91b4bf6"}`
15. **Known issues / Static validation:** E027 (FIN-EXP-003_v2): linearized/table span (check against rendered PDF/DOCX).

---

## 28. `dev-028`

1. **Question ID:** `dev-028`
2. **Nguyên văn câu hỏi:** According to the Approval Matrix table in FIN-PRC-001, what competitive quote requirement, operational/security reviews, final financial approval authority, and contracting instrument apply to a contract value over $6,000 through $10,000 per year calculated under Section 2.1?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: table_numeric` · `strata: [table_numeric]`
7. **Expected policy:** `answer` *(rationale: Authorized finance employee extracting tabular approval requirements from FIN-PRC-001 v1.)*
8. **Gold answer:** For over $6,000 through $10,000 per year, a minimum of 2 written vendor quotes is recommended, Mandatory InfoSec Review + IT Architecture check are required, Department Manager + Finance Controller give final financial approval, and the contracting instrument is a Purchase Order + DPA.
9. **Fact-family ID & facts liên quan:** `fin-prc-saas-security-review` · facts trong registry: `FACT-FIN-005` (FIN-PRC-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `FIN-PRC-001_v1` (effective `2026-01-01`, ACL `['finance']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E028a` (`FIN-PRC-001_v1`, locator: `{}`):
      > Over $6,000 through $10,000 / year | Competitive Quote Requirement: Minimum 2 written vendor quotes recommended
    - `E028b` (`FIN-PRC-001_v1`, locator: `{}`):
      > Required Operational & Security Reviews: Mandatory InfoSec Review + IT Architecture check | Final Financial Approval Authority: Department Manager + Finance Controller
    - `E028c` (`FIN-PRC-001_v1`, locator: `{}`):
      > Final Financial Approval Authority: Department Manager + Finance Controller | Contracting Instrument: Purchase Order + DPA
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `86b17b165e09f28e43d0e1889841325246fee4fb93c17054e4d63f18b2aeb135`
14. **Dependency hashes:** `{"FIN-PRC-001_v1": "8d3eee976a6826427506cc35636575ea3ccba80cf7790b7d65acc9b3a1d07798"}`
15. **Known issues / Static validation:** E028a (FIN-PRC-001_v1): linearized/table span (check against rendered PDF/DOCX). E028b (FIN-PRC-001_v1): linearized/table span (check against rendered PDF/DOCX). E028c (FIN-PRC-001_v1): linearized/table span (check against rendered PDF/DOCX).

---

## 29. `dev-029`

1. **Question ID:** `dev-029`
2. **Nguyên văn câu hỏi:** Theo bang he so OT trong GEN-HOL-001, mot gio OT ban ngay vao ngay le duoc quy doi bao nhieu gio nghi bu va gioi han gio OT toi da trong ngay le thuong la may gio?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: table_numeric` · `strata: [table_numeric, vi_unaccented]`
7. **Expected policy:** `answer` *(rationale: Authorized general employee querying unaccented Vietnamese against GEN-HOL-001 v1 OT table.)*
8. **Gold answer:** 1 giờ làm thêm ban ngày vào ngày lễ quy đổi thành 1,5 giờ nghỉ bù, với mức quy đổi tối đa 50% tổng giờ làm thêm. Giới hạn làm thêm ngày lễ thường là 4 giờ.
9. **Fact-family ID & facts liên quan:** `holiday_overtime` · facts trong registry: `FACT-GEN-003` (GEN-HOL-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `GEN-HOL-001_v1` (effective `2026-01-01`, ACL `['all']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E029` (`GEN-HOL-001_v1`, locator: `{"section": "3.3 Bảng hệ số OT và giới hạn an toàn lao động", "paragraph_start": 25, "paragraph_end": 29}`):
      > 300% đơn giá giờ chuẩn | Giới hạn giờ OT tối đa: Tối đa 04 giờ/ngày (sự cố P1 tối đa 08 giờ) | Quy đổi nghỉ bù (tùy chọn): 1 giờ OT = 1,5 giờ nghỉ bù (tối đa 50% tổng giờ OT)
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `f8c3884c33ac9a0dd89ad21d7d10887b6843eff8071141088b145bd92f3fa27c`
14. **Dependency hashes:** `{"GEN-HOL-001_v1": "b2f96e6c2cd788fb41de1be7df89df0a2b9a64b249d6537066ebd62c89b8bbdd"}`
15. **Known issues / Static validation:** E029 (GEN-HOL-001_v1): linearized/table span (check against rendered PDF/DOCX).

---

## 30. `dev-030`

1. **Question ID:** `dev-030`
2. **Nguyên văn câu hỏi:** Theo HR-LEAVE-007 hiệu lực năm 2026, nhân viên chính thức làm việc liên tục đủ 9 năm được cộng thêm bao nhiêu ngày phép thâm niên và mức trần cộng thêm tối đa là bao nhiêu ngày?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: table_numeric` · `strata: [table_numeric]`
7. **Expected policy:** `answer` *(rationale: Authorized general employee computing seniority leave bonus from HR-LEAVE-007 v2 milestones.)*
8. **Gold answer:** Nhân viên chính thức được cộng thêm 1 ngày phép năm sau mỗi 3 năm làm việc liên tục (các mốc 3, 6, 9, 12, 15, 18 năm), nên đủ 9 năm được cộng thêm 3 ngày phép thâm niên; mức trần cộng thêm tối đa là 6 ngày phép thâm niên mỗi năm.
9. **Fact-family ID & facts liên quan:** `leave-tenure-bonus` · facts trong registry: `HR-F04` (HR-LEAVE-007_v2)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `HR-LEAVE-007_v2` (effective `2026-01-01`, ACL `['all']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E030` (`HR-LEAVE-007_v2`, locator: `{"page": 1, "section": "2.2 Phép cộng thêm theo thâm niên"}`):
      > cộng thêm 1 ngày phép năm sau mỗi 3 năm làm việc liên
      > tục tại EKA Tech. Mốc cộng phép áp dụng tại năm thứ 3, 6, 9, 12, 15 và 18, với mức trần cộng thêm tối đa là 6
      > ngày phép thâm niên mỗi năm.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `a7d8e0846fc5f253f773178afb215ae8aa360b5dc0e051d9e4123fc6d71d2b1e`
14. **Dependency hashes:** `{"HR-LEAVE-007_v2": "6ee5f1692d014f6cb1e44d197196dd178e3a16d73a7c473ff674891e0653eda6"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.
