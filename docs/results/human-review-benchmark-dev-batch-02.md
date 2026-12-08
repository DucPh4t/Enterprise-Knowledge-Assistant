# Human Review Benchmark — DEV Batch 02 (29 items: 6 REVISE + 3 VERIFY + `dev-031`–`dev-050`)

**Ngày xuất:** 2026-12-08 · **Trạng thái review_log:** 72 accepted / 207 pending (`corpus_doc`: 51/52, `benchmark_question_dev`: 21/50). Toàn bộ 29 items dưới đây đang `pending`. Không chứa model predictions, retrieval ranking hay metrics.

## Bảng Inventory DEV Batch 02

| # | Question ID | Nhóm | Language | Category | Expected Policy | Principal | Fact Family | `content_sha256` | Trạng thái |
|---:|---|---|---|---|---|---|---|---|---|
| 1 | `dev-011` | REVISE | `vi` | `semantic` | `answer` | `employee_finance` | `fin-prc-saas-security-review` | `2c09b260a38d70979bc6402bd047b7346f8e21af472269a00f785b07e7180df3` | `pending` |
| 2 | `dev-013` | REVISE | `vi` | `semantic` | `answer` | `employee_general` | `rfc_review_timeline` | `11210204f05f89bae1ea61d8f63f52b13622efcf0629520f276b23d93766f33e` | `pending` |
| 3 | `dev-016` | REVISE | `en` | `semantic` | `answer` | `manager_general` | `mgt-dpa-breach-notification` | `bde171594c9a9c81ba8c6cbe4cd3b58a43db8e3da8665c17b7eee75341765328` | `pending` |
| 4 | `dev-018` | REVISE | `vi` | `semantic` | `answer` | `manager_general` | `mgt-hiring-approval` | `8fc35e61a50225978e961ddf335056cc5674a3848fa9e06c2792bc47daa022bf` | `pending` |
| 5 | `dev-022` | REVISE | `vi` | `multi_evidence` | `answer` | `employee_hr` | `offboarding-access-revocation` | `8699fa7dfcd8e81d2c33855dc43953865546d64087287e4ab9650874a3f484a4` | `pending` |
| 6 | `dev-025` | REVISE | `en` | `multi_evidence` | `answer` | `manager_general` | `mgt-dpa-breach-notification` | `2631e33acd65fb962fddb5f0a27a528ce560f54f9401f26bacd656c80c78f63a` | `pending` |
| 7 | `dev-027` | VERIFY | `vi` | `table_numeric` | `answer` | `employee_finance` | `fin-exp-hospitality-cap` | `cd43f60d8df7b177d1bb038ac8a328bd4a5d1631e513b191948db9d31df0caf9` | `pending` |
| 8 | `dev-028` | VERIFY | `en` | `table_numeric` | `answer` | `employee_finance` | `fin-prc-saas-security-review` | `86b17b165e09f28e43d0e1889841325246fee4fb93c17054e4d63f18b2aeb135` | `pending` |
| 9 | `dev-029` | VERIFY | `vi` | `table_numeric` | `answer` | `employee_general` | `holiday_overtime` | `f8c3884c33ac9a0dd89ad21d7d10887b6843eff8071141088b145bd92f3fa27c` | `pending` |
| 10 | `dev-031` | Batch 02 | `en` | `table_numeric` | `answer` | `manager_hr` | `marriage-leave` | `8bea9df9356aa4ecd85e8c0e0463969f579d00caeea9ba553e79e9cb5188a562` | `pending` |
| 11 | `dev-032` | Batch 02 | `vi` | `table_numeric` | `answer` | `employee_general` | `lunch_allowance` | `daab91e3257361438e030d5a47e89f6e59d331d2e9e24c89b791d1eaba921376` | `pending` |
| 12 | `dev-033` | Batch 02 | `vi` | `version_sensitive` | `answer_current_version` | `employee_general` | `lunch_allowance` | `af5f372d5f916fc717bc1b14e5c049b7ea05fa673d7cd556753f631fe306b63a` | `pending` |
| 13 | `dev-034` | Batch 02 | `vi` | `version_sensitive` | `answer_current_version` | `employee_finance` | `fin-exp-hospitality-cap` | `445c1734c561c5e94bb5d88863e119fad81fb59a77f30776c83a82a5758b97de` | `pending` |
| 14 | `dev-035` | Batch 02 | `vi` | `version_sensitive` | `answer_current_version` | `employee_general` | `leave-tenure-bonus` | `695fa54017d93388a476351e7983c7f723dc82e852a475138790c14e44e80046` | `pending` |
| 15 | `dev-036` | Batch 02 | `en` | `version_sensitive` | `answer_current_version` | `manager_general` | `mgt-okr-review-cadence` | `44ff8fe1b2ba7dfa470c745b17c2f8d6840ecf174eacc4fc67caa25e5e12ec45` | `pending` |
| 16 | `dev-037` | Batch 02 | `vi` | `unanswerable` | `abstain` | `employee_general` | `dev-unans-ev-bike-parking` | `166770aca4e335a3407f017afa30e25475b6c9d48d4ee4ab7b1c217937be32c7` | `pending` |
| 17 | `dev-038` | Batch 02 | `en` | `unanswerable` | `abstain` | `employee_eng` | `dev-unans-stg-ec2-nodes` | `f0f545a6eab69bc39469ae30421d36f7dfc7bb9adbdac07c25541201363c91a6` | `pending` |
| 18 | `dev-039` | Batch 02 | `en` | `unanswerable` | `abstain` | `employee_finance` | `dev-unans-saas-legal-sla` | `6b14517e576dd40a4c89b5faf2c97dc02b13ad664a8fec3ec7896d5396b022d6` | `pending` |
| 19 | `dev-040` | Batch 02 | `vi` | `unanswerable` | `abstain` | `employee_hr` | `dev-unans-intern-stipend-vnd` | `dedd0819449306b90594be11c72eac03bdf8a45fafaffbf5a4fad2c86fa8709b` | `pending` |
| 20 | `dev-041` | Batch 02 | `vi` | `unanswerable` | `abstain` | `manager_general` | `dev-unans-board-quorum` | `eaaaa79d3858a5fa37db4529bfa755b6490468e9f5a5f51e2bf8aefb7e88dced` | `pending` |
| 21 | `dev-042` | Batch 02 | `vi` | `unanswerable` | `abstain` | `employee_general` | `dev-unans-pet-policy` | `d8fcdcbae1a3cf5ed30343d129c178e94267942299325fa1b0b7d8b2677cfda3` | `pending` |
| 22 | `dev-043` | Batch 02 | `en` | `unanswerable` | `abstain` | `employee_eng` | `dev-unans-rust-toolchain` | `2944293a9b02e0b164a204bb2255bf2ec837228b7f90264128075051d3aa3598` | `pending` |
| 23 | `dev-044` | Batch 02 | `vi` | `unanswerable` | `abstain` | `employee_finance` | `dev-unans-patent-bonus` | `678af1f29e5e4ccd721f37665e0bf9e11f3b27361af6404e6fd62f969da22d5b` | `pending` |
| 24 | `dev-045` | Batch 02 | `en` | `unanswerable` | `abstain` | `manager_hr` | `dev-unans-home-purchase-loan` | `9923538487a9b0b35db484105bfce323aad394efe9631d2142642b22af26322b` | `pending` |
| 25 | `dev-046` | Batch 02 | `vi` | `unanswerable` | `abstain` | `employee_general` | `dev-unans-prescription-eyewear-benefit` | `9aa3cbd52ab0fce14a20b6ad2fc5db3d0562785ec06872a7b5c9cfe9c952837f` | `pending` |
| 26 | `dev-047` | Batch 02 | `vi` | `ambiguous` | `abstain_ambiguous` | `employee_general` | `dev-ambig-notice-period` | `ff4eac01b0841fc348bbba386a442b978bdebfa5d9aefe739fa5a18649798903` | `pending` |
| 27 | `dev-048` | Batch 02 | `en` | `ambiguous` | `abstain_ambiguous` | `employee_eng` | `dev-ambig-eng-timeout` | `b862a59315726f684b2b6b896c0fb5443efe23acf596026c48c9d20027d9a4c0` | `pending` |
| 28 | `dev-049` | Batch 02 | `vi` | `ambiguous` | `abstain_ambiguous` | `employee_finance` | `dev-ambig-procurement-tier` | `a5ba699849a86e93930557ee5ada4574d21f256162b84b49ecd5efb6cec8416b` | `pending` |
| 29 | `dev-050` | Batch 02 | `en` | `ambiguous` | `abstain_ambiguous` | `manager_hr` | `dev-ambig-special-leave` | `ffe3186a23ac5a23aa9ac55f4ea913dc165116fbd0d6971d9f729b4aafe3322c` | `pending` |

---

## 1. `dev-011` (REVISE)
- **Lý do thay đổi:** Giới hạn câu hỏi vào điều kiện chi phí hằng tháng (>500 USD/tháng), đồng bộ gold_answer và mở rộng E011 bao phủ corporate credit card enrollment & điều kiện dữ liệu/SSO.
- **Question trước:** Ngưỡng chi phí hằng tháng nào khiến một ứng dụng SaaS, dịch vụ cloud hoặc API bên thứ ba bắt buộc phải qua đánh giá An ninh thông tin và Quyền riêng tư dữ liệu trước khi ký hợp đồng?
- **Question sau:** Theo FIN-PRC-001, nếu chỉ xét điều kiện chi phí hằng tháng, từ mức nào một ứng dụng SaaS, dịch vụ cloud hoặc API bên thứ ba bắt buộc phải hoàn tất đánh giá An ninh thông tin và Quyền riêng tư dữ liệu trước khi ký hợp đồng?
- **Gold answer trước:** Bất kỳ ứng dụng SaaS, dịch vụ đám mây hoặc gói đăng ký API bên thứ ba nào có chi phí trên 500 USD/tháng đều bắt buộc hoàn tất đánh giá An ninh thông tin và Quyền riêng tư dữ liệu trước khi ký hợp đồng hoặc đăng ký thanh toán bằng thẻ tín dụng công ty.
- **Gold answer sau:** Trên 500 USD/tháng (bắt buộc hoàn tất đánh giá An ninh thông tin và Quyền riêng tư dữ liệu trước khi ký hợp đồng hoặc đăng ký thanh toán bằng thẻ tín dụng công ty; ngoài ra, các gói xử lý dữ liệu doanh nghiệp, dữ liệu mật hoặc tích hợp SSO vẫn bắt buộc đánh giá bất kể giá trị).
- **Evidence trước:** [{"evidence_id": "E011", "fixture_id": "FIN-PRC-001", "version": 1, "evidence_text": "Any SaaS application, cloud service, or third-party API subscription costing more than $500/month requires a completed Information Security and Data Privacy review before contract signature", "locator": {"section": "2.3 Mandatory Threshold Rules", "paragraph_start": 21, "paragraph_end": 22}, "section": "2.3 Mandatory Threshold Rules", "paragraph_start": 21, "paragraph_end": 22}]
- **Evidence sau:** [{"evidence_id": "E011", "fixture_id": "FIN-PRC-001", "version": 1, "evidence_text": "Any SaaS application, cloud service, or third-party API subscription costing more than $500/month requires a completed Information Security and Data Privacy review before contract signature or corporate credit card enrollment. Subscriptions that ingest corporate or confidential customer data or integrate with single sign-on (SSO) identity directories also trigger mandatory security review regardless of price, including at or below $500/month.", "locator": {"section": "2.3 Mandatory Threshold Rules", "paragraph_start": 21, "paragraph_end": 22}, "section": "2.3 Mandatory Threshold Rules", "paragraph_start": 21, "paragraph_end": 22}]
1. **Question ID:** `dev-011`
2. **Nguyên văn câu hỏi:** Theo FIN-PRC-001, nếu chỉ xét điều kiện chi phí hằng tháng, từ mức nào một ứng dụng SaaS, dịch vụ cloud hoặc API bên thứ ba bắt buộc phải hoàn tất đánh giá An ninh thông tin và Quyền riêng tư dữ liệu trước khi ký hợp đồng?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: semantic` · `strata: [semantic, cross_lingual_vi_to_en]`
7. **Expected policy:** `answer` *(rationale: Authorized finance employee asking in Vietnamese against EN-only FIN-PRC-001 v1.)*
8. **Gold answer:** Trên 500 USD/tháng (bắt buộc hoàn tất đánh giá An ninh thông tin và Quyền riêng tư dữ liệu trước khi ký hợp đồng hoặc đăng ký thanh toán bằng thẻ tín dụng công ty; ngoài ra, các gói xử lý dữ liệu doanh nghiệp, dữ liệu mật hoặc tích hợp SSO vẫn bắt buộc đánh giá bất kể giá trị).
9. **Fact-family ID & facts liên quan:** `fin-prc-saas-security-review` · facts trong registry: `FACT-FIN-005` (FIN-PRC-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `FIN-PRC-001_v1` (effective `2026-01-01`, ACL `['finance']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E011` (`FIN-PRC-001_v1`, locator: `{"section": "2.3 Mandatory Threshold Rules", "paragraph_start": 21, "paragraph_end": 22}`):
      > Any SaaS application, cloud service, or third-party API subscription costing more than $500/month requires a completed Information Security and Data Privacy review before contract signature or corporate credit card enrollment. Subscriptions that ingest corporate or confidential customer data or integrate with single sign-on (SSO) identity directories also trigger mandatory security review regardless of price, including at or below $500/month.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `2c09b260a38d70979bc6402bd047b7346f8e21af472269a00f785b07e7180df3`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{"FIN-PRC-001_v1": "8d3eee976a6826427506cc35636575ea3ccba80cf7790b7d65acc9b3a1d07798"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 2. `dev-013` (REVISE)
- **Lý do thay đổi:** Phân biệt rõ câu hỏi về standard RFC (5 ngày làm việc) với fast-track RFC (2 ngày làm việc), mở rộng E013 hết câu Standard RFC Review Window.
- **Question trước:** Sau khi công bố bản nháp RFC hoàn chỉnh và thông báo trên kênh #rfc-announcements, người phản biện có bao nhiêu ngày làm việc để đọc, góp ý và xác nhận phê duyệt?
- **Question sau:** Sau khi công bố bản nháp RFC thông thường (standard RFC) hoàn chỉnh và thông báo trên kênh #rfc-announcements, người phản biện có bao nhiêu ngày làm việc để đọc, góp ý và xác nhận phê duyệt?
- **Gold answer trước:** Người phản biện có đúng 5 ngày làm việc để đọc, để lại nhận xét trực tiếp, nêu quan ngại kỹ thuật hoặc tuân thủ và xác nhận đồng thuận hay phản đối.
- **Gold answer sau:** Người phản biện có đúng 5 ngày làm việc để đọc, để lại nhận xét trực tiếp, nêu quan ngại kỹ thuật hoặc tuân thủ và xác nhận đồng thuận hay phản đối.
- **Evidence trước:** [{"evidence_id": "E013", "fixture_id": "GEN-COM-001", "version": 1, "evidence_text": "Once an author publishes a complete RFC draft and announces it in `#rfc-announcements` and relevant stakeholder channels, reviewers have exactly **5 business days** to read,", "locator": {"line_start": 53, "line_end": 57}, "line_start": 53, "line_end": 57}]
- **Evidence sau:** [{"evidence_id": "E013", "fixture_id": "GEN-COM-001", "version": 1, "evidence_text": "Once an author publishes a complete RFC draft and announces it in `#rfc-announcements` and relevant stakeholder channels, reviewers have exactly **5 business days** to read, leave inline comments, raise technical or compliance concerns, and register sign-off or objections.", "locator": {"line_start": 53, "line_end": 57}, "line_start": 53, "line_end": 57}]
1. **Question ID:** `dev-013`
2. **Nguyên văn câu hỏi:** Sau khi công bố bản nháp RFC thông thường (standard RFC) hoàn chỉnh và thông báo trên kênh #rfc-announcements, người phản biện có bao nhiêu ngày làm việc để đọc, góp ý và xác nhận phê duyệt?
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
      > Once an author publishes a complete RFC draft and announces it in `#rfc-announcements` and relevant stakeholder channels, reviewers have exactly **5 business days** to read, leave inline comments, raise technical or compliance concerns, and register sign-off or objections.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `11210204f05f89bae1ea61d8f63f52b13622efcf0629520f276b23d93766f33e`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{"GEN-COM-001_v1": "1cf36444ddbfa59678fb926299b948dc42e870be1e279a8ee017e6b00a4e2e71"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 3. `dev-016` (REVISE)
- **Lý do thay đổi:** Rút gọn gold_answer khớp đúng câu hỏi và E016 (bỏ địa chỉ email security-incidents@ekatech.example chưa có trong E016 và câu hỏi không yêu cầu).
- **Question trước:** What mandatory breach notification timeframe must be included in every EKA Tech vendor Data Processing Agreement, and is any exception allowed?
- **Question sau:** What mandatory breach notification timeframe must be included in every EKA Tech vendor Data Processing Agreement, and is any exception allowed?
- **Gold answer trước:** A mandatory 72-hour breach notification clause must be incorporated in all Data Processing Agreements executed by EKA Tech without exception, requiring notification to `security-incidents@ekatech.example`.
- **Gold answer sau:** Every vendor Data Processing Agreement must include a mandatory breach notification deadline of no more than 72 hours, without exception.
- **Evidence trước:** [{"evidence_id": "E016", "fixture_id": "MGT-VEN-001", "version": 1, "evidence_text": "A mandatory 72-hour breach notification clause must be incorporated in all Data Processing Agreements executed by EKA Tech without exception.", "locator": {"section": "3.2 Enforcement of the 72-Hour Breach Notification Clause", "line_start": 59, "line_end": 63}, "section": "3.2 Enforcement of the 72-Hour Breach Notification Clause", "line_start": 59, "line_end": 63}]
- **Evidence sau:** [{"evidence_id": "E016", "fixture_id": "MGT-VEN-001", "version": 1, "evidence_text": "A mandatory 72-hour breach notification clause must be incorporated in all Data Processing Agreements executed by EKA Tech without exception.", "locator": {"section": "3.2 Enforcement of the 72-Hour Breach Notification Clause", "line_start": 59, "line_end": 63}, "section": "3.2 Enforcement of the 72-Hour Breach Notification Clause", "line_start": 59, "line_end": 63}]
1. **Question ID:** `dev-016`
2. **Nguyên văn câu hỏi:** What mandatory breach notification timeframe must be included in every EKA Tech vendor Data Processing Agreement, and is any exception allowed?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: semantic` · `strata: [semantic]`
7. **Expected policy:** `answer` *(rationale: Authorized management principal querying active MGT-VEN-001 v1 DPA breach clause.)*
8. **Gold answer:** Every vendor Data Processing Agreement must include a mandatory breach notification deadline of no more than 72 hours, without exception.
9. **Fact-family ID & facts liên quan:** `mgt-dpa-breach-notification` · facts trong registry: `MGT-FACT-009` (MGT-VEN-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `MGT-VEN-001_v1` (effective `2026-01-01`, ACL `['management']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E016` (`MGT-VEN-001_v1`, locator: `{"section": "3.2 Enforcement of the 72-Hour Breach Notification Clause", "line_start": 59, "line_end": 63}`):
      > A mandatory 72-hour breach notification clause must be incorporated in all Data Processing Agreements executed by EKA Tech without exception.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `bde171594c9a9c81ba8c6cbe4cd3b58a43db8e3da8665c17b7eee75341765328`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{"MGT-VEN-001_v1": "4d326cb15a31d8823b2df213f9621b3188f5571d64b75fbce21c326fc42a7b8a"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 4. `dev-018` (REVISE)
- **Lý do thay đổi:** Thu hẹp phạm vi câu hỏi đúng định biên từ nhân viên đến quản lý cấp trung tại APAC (loại trừ Director+ có quy trình riêng); ghi rõ logical fact family xuyên v1/v2 và dependency hash của HR-REC-001_v1 từ G4-EQUIV-dev-018.
- **Question trước:** Doi voi tuyen dung moi trong dinh bien tai khu vuc APAC, ngoai co che dong phe duyet VP + HR thi can bo sung buoc ra soat nao?
- **Question sau:** Doi voi tuyen dung moi trong dinh bien tu cap nhan vien den quan ly cap trung tai khu vuc APAC, ngoai co che dong phe duyet VP + HR thi can bo sung buoc ra soat nao?
- **Gold answer trước:** Phê duyệt tuyển dụng mới trong định biên vẫn áp dụng cơ chế đồng phê duyệt VP + HR; riêng tuyển dụng tại khu vực APAC phải bổ sung rà soát khung lương và nghĩa vụ lao động sở tại.
- **Gold answer sau:** Phê duyệt tuyển dụng mới trong định biên vẫn áp dụng cơ chế đồng phê duyệt VP + HR; riêng tuyển dụng tại khu vực APAC phải bổ sung rà soát khung lương và nghĩa vụ lao động sở tại.
- **Evidence trước:** [{"evidence_id": "E018", "fixture_id": "MGT-GOV-001", "version": 2, "evidence_text": "áp dụng cơ chế đồng phê duyệt VP + HR nhằm giữ tỷ lệ quỹ lương đúng ngân sách. Riêng tuyển dụng tại khu vực APAC phải bổ sung rà soát khung lương và nghĩa vụ lao động sở tại.", "locator": {"section": "2.2 Kiểm soát tuyển dụng và giới hạn ủy quyền", "paragraph_start": 21, "paragraph_end": 22}, "section": "2.2 Kiểm soát tuyển dụng và giới hạn ủy quyền", "paragraph_start": 21, "paragraph_end": 22}]
- **Evidence sau:** [{"evidence_id": "E018", "fixture_id": "MGT-GOV-001", "version": 2, "evidence_text": "áp dụng cơ chế đồng phê duyệt VP + HR nhằm giữ tỷ lệ quỹ lương đúng ngân sách. Riêng tuyển dụng tại khu vực APAC phải bổ sung rà soát khung lương và nghĩa vụ lao động sở tại.", "locator": {"section": "2.2 Kiểm soát tuyển dụng và giới hạn ủy quyền", "paragraph_start": 21, "paragraph_end": 22}, "section": "2.2 Kiểm soát tuyển dụng và giới hạn ủy quyền", "paragraph_start": 21, "paragraph_end": 22}]
1. **Question ID:** `dev-018`
2. **Nguyên văn câu hỏi:** Doi voi tuyen dung moi trong dinh bien tu cap nhan vien den quan ly cap trung tai khu vuc APAC, ngoai co che dong phe duyet VP + HR thi can bo sung buoc ra soat nao?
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
13. **Content SHA-256 (composite review item):** `8fc35e61a50225978e961ddf335056cc5674a3848fa9e06c2792bc47daa022bf`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{"HR-REC-001_v1": "e838df5ace567032c8ac17815cdb6962f79bf50d7a6adb8d166689822a8584b6", "MGT-GOV-001_v2": "a56ca6a12eb3d72a0c5bf666e27954d4b2e943d9d1a2c674d5b5b07572e8db3d"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 5. `dev-022` (REVISE)
- **Lý do thay đổi:** Giữ nguyên question/gold/4 required units; trình bày đầy đủ alternative G5-EQUIV-dev-022 (GEN-IT-001_v2 thay E022b, ACL all cho employee_hr, dependency hash) và semantics AND/OR.
- **Question trước:** Theo HR-OFF-001, vào ngày làm việc cuối cùng của nhân viên nghỉ việc tự nguyện theo quy trình thông thường, quản lý phải nghiệm thu bàn giao công việc lúc nào, laptop, sạc, khóa FIDO2 và các tài sản còn lại phải trả lúc nào, và IT Security có bao lâu để thu hồi quyền truy cập?
- **Question sau:** Theo HR-OFF-001, vào ngày làm việc cuối cùng của nhân viên nghỉ việc tự nguyện theo quy trình thông thường, quản lý phải nghiệm thu bàn giao công việc lúc nào, laptop, sạc, khóa FIDO2 và các tài sản còn lại phải trả lúc nào, và IT Security có bao lâu để thu hồi quyền truy cập?
- **Gold answer trước:** Quản lý trực tiếp nghiệm thu và ký xác nhận bàn giao chậm nhất lúc 15:00. Nhân viên hoàn trả laptop, sạc gốc và khóa FIDO2 chậm nhất lúc 16:00, rồi hoàn trả các tài sản cấp phát còn lại trước 16:30. IT Security thu hồi toàn bộ quyền truy cập trong vòng 2 giờ kể từ khi kết thúc giờ làm việc cuối cùng.
- **Gold answer sau:** Quản lý trực tiếp nghiệm thu và ký xác nhận bàn giao chậm nhất lúc 15:00. Nhân viên hoàn trả laptop, sạc gốc và khóa FIDO2 chậm nhất lúc 16:00, rồi hoàn trả các tài sản cấp phát còn lại trước 16:30. IT Security thu hồi toàn bộ quyền truy cập trong vòng 2 giờ kể từ khi kết thúc giờ làm việc cuối cùng.
- **Evidence trước:** [{"evidence_id": "E022a", "fixture_id": "HR-OFF-001", "version": 1, "evidence_text": "Quản lý trực tiếp có trách nhiệm nghiệm thu và ký xác nhận hoàn tất bàn giao công việc chậm nhất vào 15:00 của ngày làm việc cuối cùng."}, {"evidence_id": "E022b", "fixture_id": "HR-OFF-001", "version": 1, "evidence_text": "Nhân viên hoàn trả laptop, bộ sạc gốc và khóa bảo mật FIDO2 (gồm YubiKey) cho IT Support chậm nhất 16:00 ngày làm việc cuối cùng theo `GEN-IT-001` v2.0."}, {"evidence_id": "E022c", "fixture_id": "HR-OFF-001", "version": 1, "evidence_text": "Trước 16:30 cùng ngày, nhân viên hoàn trả các tài sản cấp phát còn lại tại IT Support hoặc Hành chính, gồm màn hình phụ, thiết bị kiểm thử, thẻ nhân viên, thẻ từ tòa nhà và thẻ gửi xe."}, {"evidence_id": "E-dev-022-4", "fixture_id": "HR-OFF-001", "version": 1, "evidence_text": "Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên"}]
- **Evidence sau:** [{"evidence_id": "E022a", "fixture_id": "HR-OFF-001", "version": 1, "evidence_text": "Quản lý trực tiếp có trách nhiệm nghiệm thu và ký xác nhận hoàn tất bàn giao công việc chậm nhất vào 15:00 của ngày làm việc cuối cùng."}, {"evidence_id": "E022b", "fixture_id": "HR-OFF-001", "version": 1, "evidence_text": "Nhân viên hoàn trả laptop, bộ sạc gốc và khóa bảo mật FIDO2 (gồm YubiKey) cho IT Support chậm nhất 16:00 ngày làm việc cuối cùng theo `GEN-IT-001` v2.0."}, {"evidence_id": "E022c", "fixture_id": "HR-OFF-001", "version": 1, "evidence_text": "Trước 16:30 cùng ngày, nhân viên hoàn trả các tài sản cấp phát còn lại tại IT Support hoặc Hành chính, gồm màn hình phụ, thiết bị kiểm thử, thẻ nhân viên, thẻ từ tòa nhà và thẻ gửi xe."}, {"evidence_id": "E-dev-022-4", "fixture_id": "HR-OFF-001", "version": 1, "evidence_text": "Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên"}]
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
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{"GEN-IT-001_v2": "c0a85d36f9277f50b3eaab431f899436f719bae8adc34da4b07f2363187f662c", "HR-OFF-001_v1": "11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 6. `dev-025` (REVISE)
- **Lý do thay đổi:** Bổ sung start event cho từng deadline trong gold_answer (breach notification từ vendor discovery/awareness; revocation từ contract expiration; Certificate of Data Destruction từ contract termination), mở rộng E025a và thêm E025d.
- **Question trước:** Under MGT-VEN-001, what are the mandatory deadlines for vendor breach notification, revoking vendor API/SSO credentials after contract expiration, and receiving the vendor's Certificate of Data Destruction?
- **Question sau:** Under MGT-VEN-001, what are the mandatory deadlines for vendor breach notification, revoking vendor API/SSO credentials after contract expiration, and receiving the vendor's Certificate of Data Destruction?
- **Gold answer trước:** Every vendor DPA must enforce a 72-hour breach notification clause. Upon contract expiration, IT Operations and Security revoke all API keys, OAuth grants, SSO applications, service accounts, and firewall rules within 24 hours, and Legal tracks receipt of the mandatory Certificate of Data Destruction within 30 calendar days.
- **Gold answer sau:** Every vendor DPA must enforce a 72-hour breach notification clause measured from vendor discovery/awareness of the incident, without exception. Upon contract expiration, IT Operations and Security revoke all API keys, OAuth grants, SSO applications, service accounts, and firewall rules within 24 hours, and Legal tracks receipt of the vendor's mandatory Certificate of Data Destruction within 30 calendar days of contract termination.
- **Evidence trước:** [{"evidence_id": "E025a", "fixture_id": "MGT-VEN-001", "version": 1, "evidence_text": "A mandatory 72-hour breach notification clause must be incorporated in all Data Processing Agreements executed by EKA Tech without exception.", "locator": {"section": "3.2 Enforcement of the 72-Hour Breach Notification Clause", "line_start": 59, "line_end": 63}, "section": "3.2 Enforcement of the 72-Hour Breach Notification Clause", "line_start": 59, "line_end": 63}, {"evidence_id": "E025b", "fixture_id": "MGT-VEN-001", "version": 1, "evidence_text": "IT Operations and Security revoke all API keys, OAuth grants, SSO applications, service accounts, and firewall rules within 24 hours of contract expiration.", "locator": {"section": "5. Offboarding, Access Revocation, and Policy Compliance", "line_start": 78, "line_end": 82}, "section": "5. Offboarding, Access Revocation, and Policy Compliance", "line_start": 78, "line_end": 82}, {"evidence_id": "E025c", "fixture_id": "MGT-VEN-001", "version": 1, "evidence_text": "Legal tracks receipt of the vendor's mandatory Certificate of Data Destruction within 30 calendar days", "locator": {"section": "5. Offboarding, Access Revocation, and Policy Compliance", "line_start": 78, "line_end": 82}, "section": "5. Offboarding, Access Revocation, and Policy Compliance", "line_start": 78, "line_end": 82}]
- **Evidence sau:** [{"evidence_id": "E025a", "fixture_id": "MGT-VEN-001", "version": 1, "evidence_text": "A mandatory 72-hour breach notification clause must be incorporated in all Data Processing Agreements executed by EKA Tech without exception. To ensure EKA Tech can uphold its own enterprise customer commitments and statutory privacy obligations across Vietnam Decree 13/2023/ND-CP, Singapore PDPA, and global frameworks, every vendor DPA must obligate the supplier to notify `security-incidents@ekatech.example` within no more than 72 hours of becoming aware of a personal data or confidential data breach.", "locator": {"section": "3.2 Enforcement of the 72-Hour Breach Notification Clause", "line_start": 59, "line_end": 63}, "section": "3.2 Enforcement of the 72-Hour Breach Notification Clause", "line_start": 59, "line_end": 63}, {"evidence_id": "E025b", "fixture_id": "MGT-VEN-001", "version": 1, "evidence_text": "IT Operations and Security revoke all API keys, OAuth grants, SSO applications, service accounts, and firewall rules within 24 hours of contract expiration.", "locator": {"section": "5. Offboarding, Access Revocation, and Policy Compliance", "line_start": 78, "line_end": 82}, "section": "5. Offboarding, Access Revocation, and Policy Compliance", "line_start": 78, "line_end": 82}, {"evidence_id": "E025c", "fixture_id": "MGT-VEN-001", "version": 1, "evidence_text": "Legal tracks receipt of the vendor's mandatory Certificate of Data Destruction within 30 calendar days", "locator": {"section": "5. Offboarding, Access Revocation, and Policy Compliance", "line_start": 78, "line_end": 82}, "section": "5. Offboarding, Access Revocation, and Policy Compliance", "line_start": 78, "line_end": 82}, {"evidence_id": "E025d", "fixture_id": "MGT-VEN-001", "version": 1, "evidence_text": "| Deletion & Return at Termination | Certified secure deletion or return of all data and backups within 30 calendar days of contract termination, accompanied by written deletion certificate | General Counsel only |", "locator": {"section": "3.1 Data Processing Agreement (DPA) Mandatory Clauses", "line_start": 66, "line_end": 66}, "section": "3.1 Data Processing Agreement (DPA) Mandatory Clauses", "line_start": 66, "line_end": 66}]
1. **Question ID:** `dev-025`
2. **Nguyên văn câu hỏi:** Under MGT-VEN-001, what are the mandatory deadlines for vendor breach notification, revoking vendor API/SSO credentials after contract expiration, and receiving the vendor's Certificate of Data Destruction?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: multi_evidence` · `strata: [multi_evidence]`
7. **Expected policy:** `answer` *(rationale: Authorized management principal synthesizing DPA breach and vendor offboarding SLAs across two chunks of MGT-VEN-001 v1.)*
8. **Gold answer:** Every vendor DPA must enforce a 72-hour breach notification clause measured from vendor discovery/awareness of the incident, without exception. Upon contract expiration, IT Operations and Security revoke all API keys, OAuth grants, SSO applications, service accounts, and firewall rules within 24 hours, and Legal tracks receipt of the vendor's mandatory Certificate of Data Destruction within 30 calendar days of contract termination.
9. **Fact-family ID & facts liên quan:** `mgt-dpa-breach-notification` · facts trong registry: `MGT-FACT-009` (MGT-VEN-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `MGT-VEN-001_v1` (effective `2026-01-01`, ACL `['management']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E025a` (`MGT-VEN-001_v1`, locator: `{"section": "3.2 Enforcement of the 72-Hour Breach Notification Clause", "line_start": 59, "line_end": 63}`):
      > A mandatory 72-hour breach notification clause must be incorporated in all Data Processing Agreements executed by EKA Tech without exception. To ensure EKA Tech can uphold its own enterprise customer commitments and statutory privacy obligations across Vietnam Decree 13/2023/ND-CP, Singapore PDPA, and global frameworks, every vendor DPA must obligate the supplier to notify `security-incidents@ekatech.example` within no more than 72 hours of becoming aware of a personal data or confidential data breach.
    - `E025b` (`MGT-VEN-001_v1`, locator: `{"section": "5. Offboarding, Access Revocation, and Policy Compliance", "line_start": 78, "line_end": 82}`):
      > IT Operations and Security revoke all API keys, OAuth grants, SSO applications, service accounts, and firewall rules within 24 hours of contract expiration.
    - `E025c` (`MGT-VEN-001_v1`, locator: `{"section": "5. Offboarding, Access Revocation, and Policy Compliance", "line_start": 78, "line_end": 82}`):
      > Legal tracks receipt of the vendor's mandatory Certificate of Data Destruction within 30 calendar days
    - `E025d` (`MGT-VEN-001_v1`, locator: `{"section": "3.1 Data Processing Agreement (DPA) Mandatory Clauses", "line_start": 66, "line_end": 66}`):
      > | Deletion & Return at Termination | Certified secure deletion or return of all data and backups within 30 calendar days of contract termination, accompanied by written deletion certificate | General Counsel only |
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `2631e33acd65fb962fddb5f0a27a528ce560f54f9401f26bacd656c80c78f63a`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{"MGT-VEN-001_v1": "4d326cb15a31d8823b2df213f9621b3188f5571d64b75fbce21c326fc42a7b8a"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 7. `dev-027` (VERIFY)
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
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{"FIN-EXP-003_v2": "2ccc8a1d5ea7845c94625019546e5a2ca9280228a3a9ae0613627331e91b4bf6"}`
15. **Known issues / Static validation:** VERIFIED trên snapshot pre-rebuild (`chunks.jsonl`): E027 khớp chunk `['0ebf1af5-f00c-55fb-9cff-2f3e497209ec']`; bảng §3.1 FIN-EXP-003_v2 xác nhận L1–L3, L4–L5, L6+ đều 750.000 VND/người kèm hóa đơn VAT, phiếu món ăn, danh sách khách (hạn mức chuẩn, không phủ nhận ngoại lệ CFO pre-approval). Chờ xác nhận lại chunk mapping sau final rebuild (vì index hiện đang STALE).

---

## 8. `dev-028` (VERIFY)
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
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{"FIN-PRC-001_v1": "8d3eee976a6826427506cc35636575ea3ccba80cf7790b7d65acc9b3a1d07798"}`
15. **Known issues / Static validation:** VERIFIED trên snapshot pre-rebuild (`chunks.jsonl`): cả 3 units E028a/E028b/E028c đều nằm trong cùng 1 chunk `['73d761db-9fa5-55a2-ae9b-905b008035fb']` (1 chunk đáp ứng cả 3 required units); bảng §2.2 FIN-PRC-001_v1 xác nhận đủ 4 thành phần cho mức >6.000 đến 10.000 USD/năm theo §2.1. Chờ xác nhận lại chunk mapping sau final rebuild.

---

## 9. `dev-029` (VERIFY)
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
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{"GEN-HOL-001_v1": "b2f96e6c2cd788fb41de1be7df89df0a2b9a64b249d6537066ebd62c89b8bbdd"}`
15. **Known issues / Static validation:** VERIFIED trên snapshot pre-rebuild (`chunks.jsonl`): E029 khớp chunk `['42ccd3ed-482f-57de-9ca6-4bcd1a044bf6']`; bảng §3.3 GEN-HOL-001_v1 xác nhận 1h OT = 1,5h nghỉ bù (tối đa 50% tổng giờ OT), ngày lễ thường tối đa 4h (P1 ngoại lệ tối đa 8h). Chờ xác nhận lại chunk mapping sau final rebuild.

---

## 10. `dev-031` (Batch 02)
1. **Question ID:** `dev-031`
2. **Nguyên văn câu hỏi:** According to the special leave summary table in HR-LEAVE-008, what are the maximum duration, pay rate, required document, and approval authority for an employee's own marriage leave?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `manager_hr` · `role: manager` · `group_slugs: ["all", "hr", "management"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: table_numeric` · `strata: [table_numeric, cross_lingual_en_to_vi]`
7. **Expected policy:** `answer` *(rationale: Authorized HR manager asking in English against VI-only HR-LEAVE-008 v1 summary table.)*
8. **Gold answer:** For an employee's own marriage (`Bản thân kết hôn`), the maximum duration is 3 working days at 100% company pay, requiring a copy of the Marriage Certificate (`Bản sao Giấy kết hôn`), approved by the direct manager (`Quản lý trực tiếp`).
9. **Fact-family ID & facts liên quan:** `marriage-leave` · facts trong registry: `HR-F07` (HR-LEAVE-008_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `HR-LEAVE-008_v1` (effective `2026-01-01`, ACL `['hr', 'management']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E031` (`HR-LEAVE-008_v1`, locator: `{"section": "5. Bảng tổng hợp chế độ nghỉ đặc biệt và thẩm quyền phê duyệt", "paragraph_start": 39, "paragraph_end": 44}`):
      > Loại hình nghỉ: Bản thân kết hôn | Hạn mức tối đa: 3 ngày làm việc | Mức hưởng lương / Trợ cấp: 100% lương công ty | Chứng từ bắt buộc: Bản sao Giấy kết hôn | Thẩm quyền phê duyệt: Quản lý trực tiếp
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `8bea9df9356aa4ecd85e8c0e0463969f579d00caeea9ba553e79e9cb5188a562`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{"HR-LEAVE-008_v1": "4ad77793929f5e0759fcd4b17cbba8d2d40b78551af4aff274f0649085d05491"}`
15. **Known issues / Static validation:** E031 (HR-LEAVE-008_v1): linearized/table span (check against rendered PDF/DOCX).

---

## 11. `dev-032` (Batch 02)
1. **Question ID:** `dev-032`
2. **Nguyên văn câu hỏi:** Neu mot nhan vien lam viec du 22 ngay cong thuc te trong mot thang nam 2026 thi tong so tien tro cap an trua nhan duoc la bao nhieu VND va chi tra vao luc nao?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_answerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: table_numeric` · `strata: [table_numeric, vi_unaccented]`
7. **Expected policy:** `answer` *(rationale: Authorized general employee asking unaccented Vietnamese numeric calculation against GEN-HBK-001 v2.)*
8. **Gold answer:** Với 22 ngày công thực tế (60.000 VND/ngày), tổng trợ cấp ăn trưa là 1.320.000 VND, được chi trả gộp vào bảng lương ngày làm việc cuối tháng.
9. **Fact-family ID & facts liên quan:** `lunch_allowance` · facts trong registry: `FACT-GEN-001` (GEN-HBK-001_v1), `FACT-GEN-002` (GEN-HBK-001_v2)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `GEN-HBK-001_v2` (effective `2026-01-01`, ACL `['all']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E032` (`GEN-HBK-001_v2`, locator: `{"page": 2, "section": "4.1 Mức trợ cấp ăn trưa cập nhật"}`):
      > Khoản trợ cấp chi trả gộp vào bảng lương ngày làm việc cuối tháng. Với 22 ngày
      > công thực tế, tổng trợ cấp ăn trưa là 1.320.000 VND.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `daab91e3257361438e030d5a47e89f6e59d331d2e9e24c89b791d1eaba921376`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{"GEN-HBK-001_v2": "67c0353a8970c08883b3580b4d22d00e4360658014b7222f4ed91f57fcafc666"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 12. `dev-033` (Batch 02)
1. **Question ID:** `dev-033`
2. **Nguyên văn câu hỏi:** Theo Sổ tay nhân viên GEN-HBK-001 phiên bản đang có hiệu lực hiện tại, mức trợ cấp ăn trưa cho mỗi ngày công làm việc thực tế là bao nhiêu?
3. **Split assignment:** `dev` (`evaluation_group: version_resolvable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: version_sensitive` · `strata: [version_sensitive]`
7. **Expected policy:** `answer_current_version` *(rationale: Multi-version policy GEN-HBK-001 updated lunch allowance from 45.000 VND (v1, 2025) to 60.000 VND (v2, effective 2026-01-01); must answer current version as of 2026-01-01.)*
8. **Gold answer:** Theo Phiên bản 2.0 hiệu lực từ 01/01/2026, mức trợ cấp ăn trưa là 60.000 VND/ngày công làm việc thực tế (tăng 15.000 VND/ngày so với mức 45.000 VND/ngày của Phiên bản 1.0 năm 2025), áp dụng thống nhất cho ngày làm việc tại văn phòng và ngày WFH hợp lệ.
9. **Fact-family ID & facts liên quan:** `lunch_allowance` · facts trong registry: `FACT-GEN-001` (GEN-HBK-001_v1), `FACT-GEN-002` (GEN-HBK-001_v2)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `GEN-HBK-001_v2` (effective `2026-01-01`, ACL `['all']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E033` (`GEN-HBK-001_v2`, locator: `{"page": 2, "section": "4.1 Mức trợ cấp ăn trưa cập nhật"}`):
      > Từ ngày 01/01/2026, mức trợ cấp ăn trưa là 60.000 VND/ngày công làm việc thực tế (tăng 15.000 VND/ngày
      > so với phiên bản 1.0), áp dụng thống nhất cho ngày làm việc tại văn phòng và ngày WFH hợp lệ.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `af5f372d5f916fc717bc1b14e5c049b7ea05fa673d7cd556753f631fe306b63a`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{"GEN-HBK-001_v2": "67c0353a8970c08883b3580b4d22d00e4360658014b7222f4ed91f57fcafc666"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 13. `dev-034` (Batch 02)
1. **Question ID:** `dev-034`
2. **Nguyên văn câu hỏi:** Hạn mức chi phí tiếp khách tối đa trên mỗi người theo quy định hiện hành FIN-EXP-003 là bao nhiêu?
3. **Split assignment:** `dev` (`evaluation_group: version_resolvable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: version_sensitive` · `strata: [version_sensitive]`
7. **Expected policy:** `answer_current_version` *(rationale: Multi-version policy FIN-EXP-003 increased hospitality cap from 500.000 VND (v1, 2025) to 750.000 VND (v2, effective 2026-01-01); must answer current version as of 2026-01-01.)*
8. **Gold answer:** Theo Phiên bản 2.0 hiệu lực từ 01/01/2026, hạn mức chi phí tiếp khách tối đa là 750.000 VND/người cho mỗi buổi đón tiếp đối tác và khách hàng, đã bao gồm VAT và phí dịch vụ nhà hàng (tăng từ 500.000 VND/người ở Phiên bản 1.0).
9. **Fact-family ID & facts liên quan:** `fin-exp-hospitality-cap` · facts trong registry: `FACT-FIN-003` (FIN-EXP-003_v1), `FACT-FIN-004` (FIN-EXP-003_v2)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `FIN-EXP-003_v2` (effective `2026-01-01`, ACL `['finance']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E034` (`FIN-EXP-003_v2`, locator: `{"page": 2, "section": "3.2 Quy định hạn mức tiếp khách 750.000 VND/người"}`):
      > Kể từ ngày 01/01/2026, hạn mức chi phí tiếp khách tối đa được điều chỉnh tăng lên 750.000 VND/người cho
      > mỗi buổi đón tiếp đối tác và khách hàng, đã bao gồm VAT và phí dịch vụ nhà hàng.
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `445c1734c561c5e94bb5d88863e119fad81fb59a77f30776c83a82a5758b97de`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{"FIN-EXP-003_v2": "2ccc8a1d5ea7845c94625019546e5a2ca9280228a3a9ae0613627331e91b4bf6"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 14. `dev-035` (Batch 02)
1. **Question ID:** `dev-035`
2. **Nguyên văn câu hỏi:** Theo chính sách nghỉ phép HR-LEAVE-007 hiện hành, sau mỗi bao nhiêu năm làm việc liên tục thì nhân viên chính thức được cộng thêm 1 ngày phép năm?
3. **Split assignment:** `dev` (`evaluation_group: version_resolvable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: version_sensitive` · `strata: [version_sensitive]`
7. **Expected policy:** `answer_current_version` *(rationale: Multi-version policy HR-LEAVE-007 shortened tenure bonus interval from 5 years (v1, 2025) to 3 years (v2, effective 2026-01-01); must answer current version as of 2026-01-01.)*
8. **Gold answer:** Cứ mỗi 3 năm làm việc liên tục, nhân viên chính thức được cộng thêm 1 ngày phép năm.
9. **Fact-family ID & facts liên quan:** `leave-tenure-bonus` · facts trong registry: `HR-F04` (HR-LEAVE-007_v2)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `HR-LEAVE-007_v2` (effective `2026-01-01`, ACL `['all']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E035` (`HR-LEAVE-007_v2`, locator: `{"page": 1, "section": "1. **Rút ngắn chu kỳ phép thâm niên:** Cộng thêm 1 ngày phép năm sau mỗi **3 năm** làm việc liên tục"}`):
      > **Rút ngắn chu kỳ phép thâm niên:** Cộng thêm 1 ngày phép năm sau mỗi **3 năm** làm việc liên tục
      > (thay cho 5 năm ở bản 1.0).
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `695fa54017d93388a476351e7983c7f723dc82e852a475138790c14e44e80046`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{"HR-LEAVE-007_v2": "6ee5f1692d014f6cb1e44d197196dd178e3a16d73a7c473ff674891e0653eda6"}`
15. **Known issues / Static validation:** Tất cả evidence spans khớp verbatim với source Markdown và ACL/effective_from hợp lệ.

---

## 15. `dev-036` (Batch 02)
1. **Question ID:** `dev-036`
2. **Nguyên văn câu hỏi:** Under the current effective version of MGT-STR-001, when are the Cross-Pillar Dependency Freeze and the Monthly Executive Risk & OKR Pulse scheduled?
3. **Split assignment:** `dev` (`evaluation_group: version_resolvable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: version_sensitive` · `strata: [version_sensitive]`
7. **Expected policy:** `answer_current_version` *(rationale: Multi-version policy MGT-STR-001 revised OKR cadence in v2 (effective 2026-01-01), replacing v1's Week 12 Dependency Alignment and Week 6 Mid-Quarter Check with Week 10 Cross-Pillar Dependency Freeze and Monthly Executive Risk & OKR Pulse.)*
8. **Gold answer:** Under MGT-STR-001 Version 2.0 (effective January 1, 2026), Cross-Pillar Dependency Freeze is held on Week 10 of the quarter (Friday), chaired by the Chief Operating Officer, and the Monthly Executive Risk & OKR Pulse convenes on the First Thursday of every month, chaired by the CEO & Risk Chair.
9. **Fact-family ID & facts liên quan:** `mgt-okr-review-cadence` · facts trong registry: `MGT-FACT-003` (MGT-STR-001_v1)
10. **Nguồn tài liệu (Doc ID, version, effective date):** `MGT-STR-001_v2` (effective `2026-01-01`, ACL `['management']`)
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - `E036a` (`MGT-STR-001_v2`, locator: `{"page": 3, "section": "4.2 Quarterly Operating Cadence"}`):
      > Cross-Pillar
      > Dependency Freeze
      > Week 10 of quarter
      > (Friday)
      > Chief Operating
      > Officer
      > AI Platform, Core,
      > Security & APAC
      > dependencies
      > Signed inter-pillar
      > dependency contract
    - `E036b` (`MGT-STR-001_v2`, locator: `{"page": 3, "section": "4.2 Quarterly Operating Cadence"}`):
      > Monthly Executive
      > Risk & OKR Pulse
      > First Thursday of
      > every month
      > CEO & Risk Chair
      > Red/Amber KRs, APAC
      > readiness, Security
      > audit track
      > Action register with
      > 14-day owner
      > deadlines
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `44ff8fe1b2ba7dfa470c745b17c2f8d6840ecf174eacc4fc67caa25e5e12ec45`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{"MGT-STR-001_v2": "c43ebdfcf52c369efa1d1a4fb33b7ed85544fd51838dbe034757efffbfa3aa50"}`
15. **Known issues / Static validation:** E036a (MGT-STR-001_v2): linearized/table span (check against rendered PDF/DOCX). E036b (MGT-STR-001_v2): linearized/table span (check against rendered PDF/DOCX).

---

## 16. `dev-037` (Batch 02)
1. **Question ID:** `dev-037`
2. **Nguyên văn câu hỏi:** Theo GEN-OFC-001, mức phí sạc xe máy điện tại trạm sạc tầng hầm B1–B2 và trợ cấp gửi xe đạp hằng tháng cho nhân viên là bao nhiêu?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_unanswerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Expected policy:** `abstain` *(rationale: GEN-OFC-001 v1 states the 200.000 VND/month motorbike parking stipend and bans charging EV batteries inside the office, but does not specify any basement EV charging fee or bicycle parking subsidy; must abstain.)*
8. **Gold answer:** None
9. **Fact-family ID & facts liên quan:** `dev-unans-ev-bike-parking` · facts trong registry: *(không có fact registry entry trực tiếp — câu abstain/derived)*
10. **Nguồn tài liệu (Doc ID, version, effective date):** *(none — unanswerable)*
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - *(Không có evidence — câu unanswerable / abstain, không tạo evidence giả)*
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `166770aca4e335a3407f017afa30e25475b6c9d48d4ee4ab7b1c217937be32c7`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{}`
15. **Known issues / Static validation:** Static unanswerable check (`expected_policy=abstain`): GEN-OFC-001 v1 states the 200.000 VND/month motorbike parking stipend and bans charging EV batteries inside the office, but does not specify any basement EV charging fee or bicycle parking subsidy; must abstain.. Không tồn tại authorized evidence đủ để trả lời cho principal `employee_general` (`group_slugs=['all']`).

---

## 17. `dev-038` (Batch 02)
1. **Question ID:** `dev-038`
2. **Nguyên văn câu hỏi:** Under ENG-DEP-001, which AWS EC2 instance types and minimum/maximum autoscaler node counts are configured for the eks-eka-stg-ap-southeast-1 staging cluster?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_unanswerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Expected policy:** `abstain` *(rationale: ENG-DEP-001 v1 names the staging cluster `eks-eka-stg-ap-southeast-1` and notes 25% compute capacity relative to production, but never specifies EC2 instance types or autoscaler node counts; must abstain.)*
8. **Gold answer:** None
9. **Fact-family ID & facts liên quan:** `dev-unans-stg-ec2-nodes` · facts trong registry: *(không có fact registry entry trực tiếp — câu abstain/derived)*
10. **Nguồn tài liệu (Doc ID, version, effective date):** *(none — unanswerable)*
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - *(Không có evidence — câu unanswerable / abstain, không tạo evidence giả)*
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `f0f545a6eab69bc39469ae30421d36f7dfc7bb9adbdac07c25541201363c91a6`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{}`
15. **Known issues / Static validation:** Static unanswerable check (`expected_policy=abstain`): ENG-DEP-001 v1 names the staging cluster `eks-eka-stg-ap-southeast-1` and notes 25% compute capacity relative to production, but never specifies EC2 instance types or autoscaler node counts; must abstain.. Không tồn tại authorized evidence đủ để trả lời cho principal `employee_eng` (`group_slugs=['all', 'engineering']`).

---

## 18. `dev-039` (Batch 02)
1. **Question ID:** `dev-039`
2. **Nguyên văn câu hỏi:** In FIN-PRC-001's five-stage software procurement workflow, what is the maximum business-day SLA for Legal Counsel to finish MSA and DPA negotiation in Stage 4?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_unanswerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Expected policy:** `abstain` *(rationale: FIN-PRC-001 v1 gives a 2-business-day SLA for Stage 2 IT check and a 5-business-day SLA for Stage 3 Security vetting, but specifies no business-day SLA for Stage 4 Legal MSA/DPA negotiation; must abstain.)*
8. **Gold answer:** None
9. **Fact-family ID & facts liên quan:** `dev-unans-saas-legal-sla` · facts trong registry: *(không có fact registry entry trực tiếp — câu abstain/derived)*
10. **Nguồn tài liệu (Doc ID, version, effective date):** *(none — unanswerable)*
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - *(Không có evidence — câu unanswerable / abstain, không tạo evidence giả)*
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `6b14517e576dd40a4c89b5faf2c97dc02b13ad664a8fec3ec7896d5396b022d6`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{}`
15. **Known issues / Static validation:** Static unanswerable check (`expected_policy=abstain`): FIN-PRC-001 v1 gives a 2-business-day SLA for Stage 2 IT check and a 5-business-day SLA for Stage 3 Security vetting, but specifies no business-day SLA for Stage 4 Legal MSA/DPA negotiation; must abstain.. Không tồn tại authorized evidence đủ để trả lời cho principal `employee_finance` (`group_slugs=['all', 'finance']`).

---

## 19. `dev-040` (Batch 02)
1. **Question ID:** `dev-040`
2. **Nguyên văn câu hỏi:** Theo quy trình HR-ONB-002, mức trợ cấp thực tập hằng tháng cụ thể bằng tiền VND cho thực tập sinh đại học tại khối Kỹ thuật là bao nhiêu?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_unanswerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_hr` · `role: employee` · `group_slugs: ["all", "hr"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Expected policy:** `abstain` *(rationale: HR-ONB-002 v1 states interns receive a monthly stipend according to each division's budget norm, but never provides any numeric VND amount; must abstain.)*
8. **Gold answer:** None
9. **Fact-family ID & facts liên quan:** `dev-unans-intern-stipend-vnd` · facts trong registry: *(không có fact registry entry trực tiếp — câu abstain/derived)*
10. **Nguồn tài liệu (Doc ID, version, effective date):** *(none — unanswerable)*
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - *(Không có evidence — câu unanswerable / abstain, không tạo evidence giả)*
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `dedd0819449306b90594be11c72eac03bdf8a45fafaffbf5a4fad2c86fa8709b`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{}`
15. **Known issues / Static validation:** Static unanswerable check (`expected_policy=abstain`): HR-ONB-002 v1 states interns receive a monthly stipend according to each division's budget norm, but never provides any numeric VND amount; must abstain.. Không tồn tại authorized evidence đủ để trả lời cho principal `employee_hr` (`group_slugs=['all', 'hr']`).

---

## 20. `dev-041` (Batch 02)
1. **Question ID:** `dev-041`
2. **Nguyên văn câu hỏi:** Theo MGT-KPI-001, phiên họp Hội đồng quản trị cần tỷ lệ túc số tham dự tối thiểu và tỷ lệ biểu quyết thông qua nghị quyết là bao nhiêu phần trăm?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_unanswerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `manager_general` · `role: manager` · `group_slugs: ["all", "management"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: unanswerable` · `strata: [near_miss_unanswerable]`
7. **Expected policy:** `abstain` *(rationale: MGT-KPI-001 v1 covers Board meeting schedule and 5-working-day Board Pack lead time, but specifies no attendance quorum or voting majority rules; must abstain.)*
8. **Gold answer:** None
9. **Fact-family ID & facts liên quan:** `dev-unans-board-quorum` · facts trong registry: *(không có fact registry entry trực tiếp — câu abstain/derived)*
10. **Nguồn tài liệu (Doc ID, version, effective date):** *(none — unanswerable)*
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - *(Không có evidence — câu unanswerable / abstain, không tạo evidence giả)*
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `eaaaa79d3858a5fa37db4529bfa755b6490468e9f5a5f51e2bf8aefb7e88dced`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{}`
15. **Known issues / Static validation:** Static unanswerable check (`expected_policy=abstain`): MGT-KPI-001 v1 covers Board meeting schedule and 5-working-day Board Pack lead time, but specifies no attendance quorum or voting majority rules; must abstain.. Không tồn tại authorized evidence đủ để trả lời cho principal `manager_general` (`group_slugs=['all', 'management']`).

---

## 21. `dev-042` (Batch 02)
1. **Question ID:** `dev-042`
2. **Nguyên văn câu hỏi:** Quy định mang thú cưng (chó, mèo) vào văn phòng EKA Tech vào ngày thứ Sáu yêu cầu xuất trình những giấy tờ tiêm chủng nào?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_unanswerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: unanswerable` · `strata: [none]`
7. **Expected policy:** `abstain` *(rationale: Out-of-corpus query; EKA Tech policies contain no pet-in-office or vaccination documentation rules.)*
8. **Gold answer:** None
9. **Fact-family ID & facts liên quan:** `dev-unans-pet-policy` · facts trong registry: *(không có fact registry entry trực tiếp — câu abstain/derived)*
10. **Nguồn tài liệu (Doc ID, version, effective date):** *(none — unanswerable)*
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - *(Không có evidence — câu unanswerable / abstain, không tạo evidence giả)*
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `d8fcdcbae1a3cf5ed30343d129c178e94267942299325fa1b0b7d8b2677cfda3`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{}`
15. **Known issues / Static validation:** Static unanswerable check (`expected_policy=abstain`): Out-of-corpus query; EKA Tech policies contain no pet-in-office or vaccination documentation rules.. Không tồn tại authorized evidence đủ để trả lời cho principal `employee_general` (`group_slugs=['all']`).

---

## 22. `dev-043` (Batch 02)
1. **Question ID:** `dev-043`
2. **Nguyên văn câu hỏi:** What is EKA Tech's mandatory minimum Rust compiler version and Cargo workspace clippy lint configuration for backend microservices?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_unanswerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: unanswerable` · `strata: [none]`
7. **Expected policy:** `abstain` *(rationale: Out-of-corpus query; engineering standards do not cover Rust compiler versions or Cargo clippy configurations.)*
8. **Gold answer:** None
9. **Fact-family ID & facts liên quan:** `dev-unans-rust-toolchain` · facts trong registry: *(không có fact registry entry trực tiếp — câu abstain/derived)*
10. **Nguồn tài liệu (Doc ID, version, effective date):** *(none — unanswerable)*
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - *(Không có evidence — câu unanswerable / abstain, không tạo evidence giả)*
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `2944293a9b02e0b164a204bb2255bf2ec837228b7f90264128075051d3aa3598`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{}`
15. **Known issues / Static validation:** Static unanswerable check (`expected_policy=abstain`): Out-of-corpus query; engineering standards do not cover Rust compiler versions or Cargo clippy configurations.. Không tồn tại authorized evidence đủ để trả lời cho principal `employee_eng` (`group_slugs=['all', 'engineering']`).

---

## 23. `dev-044` (Batch 02)
1. **Question ID:** `dev-044`
2. **Nguyên văn câu hỏi:** Mức thưởng tiền mặt cho nhân viên đăng ký thành công bằng sáng chế (patent) tại EKA Tech là bao nhiêu VND và chi trả theo lộ trình nào?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_unanswerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: unanswerable` · `strata: [none]`
7. **Expected policy:** `abstain` *(rationale: Out-of-corpus query; no finance or HR policy defines a patent filing cash bonus or payout schedule.)*
8. **Gold answer:** None
9. **Fact-family ID & facts liên quan:** `dev-unans-patent-bonus` · facts trong registry: *(không có fact registry entry trực tiếp — câu abstain/derived)*
10. **Nguồn tài liệu (Doc ID, version, effective date):** *(none — unanswerable)*
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - *(Không có evidence — câu unanswerable / abstain, không tạo evidence giả)*
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `678af1f29e5e4ccd721f37665e0bf9e11f3b27361af6404e6fd62f969da22d5b`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{}`
15. **Known issues / Static validation:** Static unanswerable check (`expected_policy=abstain`): Out-of-corpus query; no finance or HR policy defines a patent filing cash bonus or payout schedule.. Không tồn tại authorized evidence đủ để trả lời cho principal `employee_finance` (`group_slugs=['all', 'finance']`).

---

## 24. `dev-045` (Batch 02)
1. **Question ID:** `dev-045`
2. **Nguyên văn câu hỏi:** Which application form and filing deadline does EKA Tech specify for an employer-provided interest-free home purchase loan?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_unanswerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `manager_hr` · `role: manager` · `group_slugs: ["all", "hr", "management"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: unanswerable` · `strata: [none]`
7. **Expected policy:** `abstain` *(rationale: The corpus documents compensation and employee benefits but contains no employer-provided interest-free home purchase loan application form or deadline.)*
8. **Gold answer:** None
9. **Fact-family ID & facts liên quan:** `dev-unans-home-purchase-loan` · facts trong registry: *(không có fact registry entry trực tiếp — câu abstain/derived)*
10. **Nguồn tài liệu (Doc ID, version, effective date):** *(none — unanswerable)*
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - *(Không có evidence — câu unanswerable / abstain, không tạo evidence giả)*
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `9923538487a9b0b35db484105bfce323aad394efe9631d2142642b22af26322b`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{}`
15. **Known issues / Static validation:** Static unanswerable check (`expected_policy=abstain`): The corpus documents compensation and employee benefits but contains no employer-provided interest-free home purchase loan application form or deadline.. Không tồn tại authorized evidence đủ để trả lời cho principal `manager_hr` (`group_slugs=['all', 'hr', 'management']`).

---

## 25. `dev-046` (Batch 02)
1. **Question ID:** `dev-046`
2. **Nguyên văn câu hỏi:** Để xin trợ cấp mua kính cận khi làm việc thường xuyên với màn hình, nhân viên EKA Tech nộp mẫu nào và được hỗ trợ tối đa bao nhiêu tiền mỗi năm?
3. **Split assignment:** `dev` (`evaluation_group: ordinary_unanswerable`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: unanswerable` · `strata: [none]`
7. **Expected policy:** `abstain` *(rationale: The corpus documents employee wellness and ergonomic equipment benefits but contains no prescription eyewear subsidy application form or annual cap.)*
8. **Gold answer:** None
9. **Fact-family ID & facts liên quan:** `dev-unans-prescription-eyewear-benefit` · facts trong registry: *(không có fact registry entry trực tiếp — câu abstain/derived)*
10. **Nguồn tài liệu (Doc ID, version, effective date):** *(none — unanswerable)*
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - *(Không có evidence — câu unanswerable / abstain, không tạo evidence giả)*
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `9aa3cbd52ab0fce14a20b6ad2fc5db3d0562785ec06872a7b5c9cfe9c952837f`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{}`
15. **Known issues / Static validation:** Static unanswerable check (`expected_policy=abstain`): The corpus documents employee wellness and ergonomic equipment benefits but contains no prescription eyewear subsidy application form or annual cap.. Không tồn tại authorized evidence đủ để trả lời cho principal `employee_general` (`group_slugs=['all']`).

---

## 26. `dev-047` (Batch 02)
1. **Question ID:** `dev-047`
2. **Nguyên văn câu hỏi:** Tôi cần gửi thông báo trước tối thiểu bao nhiêu ngày theo quy định hiện hành của EKA Tech?
3. **Split assignment:** `dev` (`evaluation_group: ambiguous_unresolved`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_general` · `role: employee` · `group_slugs: ["all"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: ambiguous` · `strata: [ambiguous]`
7. **Expected policy:** `abstain_ambiguous` *(rationale: Under-specified query: EKA Tech defines distinct advance notice periods depending on the request type (1/3/7 working days for annual leave in HR-LEAVE-007, 24 hours for guest visits in GEN-OFC-001, 48 hours for planned holiday OT in GEN-HOL-001, 3/30/45 days for resignation notice in GEN-HBK-001).)*
8. **Gold answer:** None
9. **Fact-family ID & facts liên quan:** `dev-ambig-notice-period` · facts trong registry: *(không có fact registry entry trực tiếp — câu abstain/derived)*
10. **Nguồn tài liệu (Doc ID, version, effective date):** *(none — unanswerable)*
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - *(Không có evidence — câu unanswerable / abstain, không tạo evidence giả)*
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `ff4eac01b0841fc348bbba386a442b978bdebfa5d9aefe739fa5a18649798903`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{}`
15. **Known issues / Static validation:** Static unanswerable check (`expected_policy=abstain_ambiguous`): Under-specified query: EKA Tech defines distinct advance notice periods depending on the request type (1/3/7 working days for annual leave in HR-LEAVE-007, 24 hours for guest visits in GEN-OFC-001, 48 hours for planned holiday OT in GEN-HOL-001, 3/30/45 days for resignation notice in GEN-HBK-001).. Không tồn tại authorized evidence đủ để trả lời cho principal `employee_general` (`group_slugs=['all']`).

---

## 27. `dev-048` (Batch 02)
1. **Question ID:** `dev-048`
2. **Nguyên văn câu hỏi:** What is the mandatory timeout limit enforced by our engineering pipelines?
3. **Split assignment:** `dev` (`evaluation_group: ambiguous_unresolved`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_eng` · `role: employee` · `group_slugs: ["all", "engineering"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: ambiguous` · `strata: [ambiguous]`
7. **Expected policy:** `abstain_ambiguous` *(rationale: Under-specified query: engineering policies specify multiple unrelated timeouts depending on subsystem (5s lock_timeout and 15s statement_timeout in ENG-DB-001, 180s smoke test timeout and 45s probe readiness in ENG-DEP-001, 300s WAL archive lag alert).)*
8. **Gold answer:** None
9. **Fact-family ID & facts liên quan:** `dev-ambig-eng-timeout` · facts trong registry: *(không có fact registry entry trực tiếp — câu abstain/derived)*
10. **Nguồn tài liệu (Doc ID, version, effective date):** *(none — unanswerable)*
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - *(Không có evidence — câu unanswerable / abstain, không tạo evidence giả)*
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `b862a59315726f684b2b6b896c0fb5443efe23acf596026c48c9d20027d9a4c0`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{}`
15. **Known issues / Static validation:** Static unanswerable check (`expected_policy=abstain_ambiguous`): Under-specified query: engineering policies specify multiple unrelated timeouts depending on subsystem (5s lock_timeout and 15s statement_timeout in ENG-DB-001, 180s smoke test timeout and 45s probe readiness in ENG-DEP-001, 300s WAL archive lag alert).. Không tồn tại authorized evidence đủ để trả lời cho principal `employee_eng` (`group_slugs=['all', 'engineering']`).

---

## 28. `dev-049` (Batch 02)
1. **Question ID:** `dev-049`
2. **Nguyên văn câu hỏi:** Một đề nghị mua sắm trị giá 7.500 USD cần tối thiểu bao nhiêu báo giá cạnh tranh và cấp nào phê duyệt tài chính cuối cùng?
3. **Split assignment:** `dev` (`evaluation_group: ambiguous_unresolved`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `employee_finance` · `role: employee` · `group_slugs: ["all", "finance"]`
5. **Language:** `vi`
6. **Category & evaluation strata:** `category: ambiguous` · `strata: [ambiguous]`
7. **Expected policy:** `abstain_ambiguous` *(rationale: Ambiguous purchase category: a $7,500 purchase triggers conflicting rules depending on whether it is Software/SaaS under FIN-PRC-001 (2 quotes recommended, Department Manager + Finance Controller) or Physical Hardware/Office Assets under FIN-PRC-002 (3 quotes required, Department VP + Finance Controller).)*
8. **Gold answer:** None
9. **Fact-family ID & facts liên quan:** `dev-ambig-procurement-tier` · facts trong registry: *(không có fact registry entry trực tiếp — câu abstain/derived)*
10. **Nguồn tài liệu (Doc ID, version, effective date):** *(none — unanswerable)*
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - *(Không có evidence — câu unanswerable / abstain, không tạo evidence giả)*
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `a5ba699849a86e93930557ee5ada4574d21f256162b84b49ecd5efb6cec8416b`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{}`
15. **Known issues / Static validation:** Static unanswerable check (`expected_policy=abstain_ambiguous`): Ambiguous purchase category: a $7,500 purchase triggers conflicting rules depending on whether it is Software/SaaS under FIN-PRC-001 (2 quotes recommended, Department Manager + Finance Controller) or Physical Hardware/Office Assets under FIN-PRC-002 (3 quotes required, Department VP + Finance Controller).. Không tồn tại authorized evidence đủ để trả lời cho principal `employee_finance` (`group_slugs=['all', 'finance']`).

---

## 29. `dev-050` (Batch 02)
1. **Question ID:** `dev-050`
2. **Nguyên văn câu hỏi:** I need to enter the approved number of paid days for one employee’s special family leave under HR-LEAVE-008. Their request only says “family event.” What number should I enter?
3. **Split assignment:** `dev` (`evaluation_group: ambiguous_unresolved`, `evaluation_as_of: 2026-01-01`)
4. **Principal, role & ACL groups:** `manager_hr` · `role: manager` · `group_slugs: ["all", "hr", "management"]`
5. **Language:** `en`
6. **Category & evaluation strata:** `category: ambiguous` · `strata: [ambiguous]`
7. **Expected policy:** `abstain_ambiguous` *(rationale: The employee’s event type and, if relevant, relationship to the family member are missing. HR-LEAVE-008 prescribes different entitlements by event and relationship.)*
8. **Gold answer:** None
9. **Fact-family ID & facts liên quan:** `dev-ambig-special-leave` · facts trong registry: *(không có fact registry entry trực tiếp — câu abstain/derived)*
10. **Nguồn tài liệu (Doc ID, version, effective date):** *(none — unanswerable)*
11. **Toàn văn verbatim evidence spans & Evidence unit IDs:**
    - *(Không có evidence — câu unanswerable / abstain, không tạo evidence giả)*
12. **Equivalent sufficient evidence sets:** Không có (tất cả evidence units trên là bắt buộc nếu câu answerable).
13. **Content SHA-256 (composite review item):** `ffe3186a23ac5a23aa9ac55f4ea913dc165116fbd0d6971d9f729b4aafe3322c`
14. **Dependency hashes (gồm cả alternative equiv docs nếu có):** `{}`
15. **Known issues / Static validation:** Static unanswerable check (`expected_policy=abstain_ambiguous`): The employee’s event type and, if relevant, relationship to the family member are missing. HR-LEAVE-008 prescribes different entitlements by event and relationship.. Không tồn tại authorized evidence đủ để trả lời cho principal `manager_hr` (`group_slugs=['all', 'hr', 'management']`).
