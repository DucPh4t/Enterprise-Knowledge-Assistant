# Human Review Final Confirmation Packet (6 REVISE Conversations)

**Ngày xuất:** 2026-12-08 · **Trạng thái review_log:** 273 accepted / 6 pending (`corpus_doc`: 52/52, `dev`: 50/50, `test`: 150/150, `equiv`: 7/7, `multi_turn_dev`: 3/5, `multi_turn_test`: 11/15).

## Bảng Inventory (6 pending conversations)

| # | Conversation ID | Split | Pattern | `content_sha256` | Trạng thái |
|---:|---|---|---|---|---|
| 1 | `dev-mt-03` | `dev` | `multi_evidence_followup` | `809a28aedc3e78551588a4da70088acbcd25bbd12a0610340b7ff684bfea8b7f` | `pending` |
| 2 | `dev-mt-04` | `dev` | `multi_evidence_followup` | `18fcf4eece7fcaec25e1dfc1b749f91fce5afb9916bf0711e0cae8ea6a05a8f3` | `pending` |
| 3 | `test-mt-02` | `test` | `coreference_ellipsis` | `15f9e8ffdbd78a1031b05897cebbb3ee3954bb6798fc64949fa65679739bd9cb` | `pending` |
| 4 | `test-mt-05` | `test` | `coreference_ellipsis` | `6d229d4aff06d9131295ad220ea8a25d198188d7e786d6ace9d9a0e833360201` | `pending` |
| 5 | `test-mt-06` | `test` | `multi_evidence_followup` | `4328a57c496405a1590d2432b6de41bc51810dc5dc7e29d8c45ee8f976abaae6` | `pending` |
| 6 | `test-mt-09` | `test` | `multi_evidence_followup` | `93ba6ab63223f28210f86f849610b9edf1ff8e465b8d72641e418ef13dfc007a` | `pending` |

---

## 1. `dev-mt-03` (`DEV`)

- **Exact Item ID:** `dev-mt-03`
- **Content SHA-256 mới:** `809a28aedc3e78551588a4da70088acbcd25bbd12a0610340b7ff684bfea8b7f`
- **Principal:** `employee_finance` (`role: employee`, `ACL: ["all", "finance"]`)
- **Fact families:** `["fin-prc-saas-security-review", "fin-prc-hardware-tagging"]`
- **Dependency hashes (gồm alternative equiv nếu có):** `{"FIN-PRC-001_v1": "8d3eee976a6826427506cc35636575ea3ccba80cf7790b7d65acc9b3a1d07798", "FIN-PRC-002_v1": "cd8a53c55db1a153654b3403027ae64116db7a1d81b509365fe6e80c6329104c"}`
- **Lý do REVISE:** Turn 2: Làm rõ hợp đồng 12 tháng ($800/tháng, TCV $9,600) và bổ sung MT-D03-2c từ FIN-PRC-001 §2.1 chứng minh quy tắc max(ACV, TCV).

### Turn 1 (`dev-mt-03:t1`)
- **Question:** Under FIN-PRC-001, what monthly cost threshold triggers a mandatory Information Security and Data Privacy review for a SaaS subscription?
- **is_followup:** `False` · **requires_new_evidence:** `False` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** Any SaaS application, cloud service, or third-party API subscription costing more than $500/month requires a completed Information Security and Data Privacy review before contract signature or corporate credit card enrollment.
- **Policy rationale:** Authorized finance employee querying FIN-PRC-001 v1 InfoSec threshold.
- **Evidence & locators:**
  - `MT-D03-1` (`FIN-PRC-001_v1`, `verbatim_in_source=True`, locator: `{"section": "2.3 Mandatory Threshold Rules", "paragraph_start": 21, "paragraph_end": 22}`):
    > Any SaaS application, cloud service, or third-party API subscription costing more than $500/month requires a completed Information Security and Data Privacy review before contract signature or corporate credit card enrollment.

### Turn 2 (`dev-mt-03:t2`) — **[ĐÃ SỬA]**
- **Question trước:** For an $800/month tool ($9,600/year), how many business days does Security take for vetting, and who gives final financial approval?
- **Question sau:** For a SaaS tool with a 12-month contract at $800/month and a total committed contract value of $9,600, how many business days does Security take for vetting, and who gives final financial approval?
- **Evidence trước:** [{"evidence_id": "MT-D03-2a", "fixture_id": "FIN-PRC-001", "version": 1, "evidence_text": "For any SaaS exceeding $500/month, or handling corporate/confidential/restricted data, or integrating with SSO regardless of price (including at or below $500/month), the Security team evaluates SOC 2 Type II or ISO 27001 attestations, encryption standards, data residency, and sub-processor lists within 5 business days.", "locator": {"section": "3.1 Step-by-Step Procurement Process", "paragraph_start": 24, "paragraph_end": 25}, "section": "3.1 Step-by-Step Procurement Process", "paragraph_start": 24, "paragraph_end": 25}, {"evidence_id": "MT-D03-2b", "fixture_id": "FIN-PRC-001", "version": 1, "evidence_text": "Annualized Spend Tier (USD): Over $6,000 through $10,000 / year | Competitive Quote Requirement: Minimum 2 written vendor quotes recommended | Required Operational & Security Reviews: Mandatory InfoSec Review + IT Architecture check | Final Financial Approval Authority: Department Manager + Finance Controller | Contracting Instrument: Purchase Order + DPA", "locator": {"section": "2.2 Approval Matrix and Competitive Bidding Table", "paragraph_start": 14, "paragraph_end": 18}, "section": "2.2 Approval Matrix and Competitive Bidding Table", "paragraph_start": 14, "paragraph_end": 18}]
- **Evidence sau:** [{"evidence_id": "MT-D03-2a", "fixture_id": "FIN-PRC-001", "version": 1, "evidence_text": "For any SaaS exceeding $500/month, or handling corporate/confidential/restricted data, or integrating with SSO regardless of price (including at or below $500/month), the Security team evaluates SOC 2 Type II or ISO 27001 attestations, encryption standards, data residency, and sub-processor lists within 5 business days.", "locator": {"section": "3.1 Step-by-Step Procurement Process", "paragraph_start": 24, "paragraph_end": 25}, "section": "3.1 Step-by-Step Procurement Process", "paragraph_start": 24, "paragraph_end": 25}, {"evidence_id": "MT-D03-2b", "fixture_id": "FIN-PRC-001", "version": 1, "evidence_text": "Annualized Spend Tier (USD): Over $6,000 through $10,000 / year | Competitive Quote Requirement: Minimum 2 written vendor quotes recommended | Required Operational & Security Reviews: Mandatory InfoSec Review + IT Architecture check | Final Financial Approval Authority: Department Manager + Finance Controller | Contracting Instrument: Purchase Order + DPA", "locator": {"section": "2.2 Approval Matrix and Competitive Bidding Table", "paragraph_start": 14, "paragraph_end": 18}, "section": "2.2 Approval Matrix and Competitive Bidding Table", "paragraph_start": 14, "paragraph_end": 18}, {"evidence_id": "MT-D03-2c", "fixture_id": "FIN-PRC-001", "version": 1, "evidence_text": "For threshold determination under this policy, contract value is measured on an **Annualized Contract Value (ACV)** basis or total committed contract value for multi-year agreements, whichever is greater.", "locator": {"section": "2.1 Annualized Contract Value Calculation", "line_start": 39, "line_end": 39}, "section": "2.1 Annualized Contract Value Calculation", "line_start": 39, "line_end": 39}]
- **Question:** For a SaaS tool with a 12-month contract at $800/month and a total committed contract value of $9,600, how many business days does Security take for vetting, and who gives final financial approval?
- **is_followup:** `True` · **requires_new_evidence:** `True` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** Security completes vetting within 5 business days. At $9,600 per year, final financial approval comes from the Department Manager and Finance Controller, with a Purchase Order and DPA.
- **Policy rationale:** The monthly charge crosses the threshold discussed in turn 1. The annualized charge is in the band over $6,000 through $10,000 and below the higher financial approval thresholds.
- **Evidence & locators:**
  - `MT-D03-2a` (`FIN-PRC-001_v1`, `verbatim_in_source=True`, locator: `{"section": "3.1 Step-by-Step Procurement Process", "paragraph_start": 24, "paragraph_end": 25}`):
    > For any SaaS exceeding $500/month, or handling corporate/confidential/restricted data, or integrating with SSO regardless of price (including at or below $500/month), the Security team evaluates SOC 2 Type II or ISO 27001 attestations, encryption standards, data residency, and sub-processor lists within 5 business days.
  - `MT-D03-2b` (`FIN-PRC-001_v1`, `verbatim_in_source=False`, locator: `{"section": "2.2 Approval Matrix and Competitive Bidding Table", "paragraph_start": 14, "paragraph_end": 18}`):
    > Annualized Spend Tier (USD): Over $6,000 through $10,000 / year | Competitive Quote Requirement: Minimum 2 written vendor quotes recommended | Required Operational & Security Reviews: Mandatory InfoSec Review + IT Architecture check | Final Financial Approval Authority: Department Manager + Finance Controller | Contracting Instrument: Purchase Order + DPA
  - `MT-D03-2c` (`FIN-PRC-001_v1`, `verbatim_in_source=True`, locator: `{"section": "2.1 Annualized Contract Value Calculation", "line_start": 39, "line_end": 39}`):
    > For threshold determination under this policy, contract value is measured on an **Annualized Contract Value (ACV)** basis or total committed contract value for multi-year agreements, whichever is greater.

### Turn 3 (`dev-mt-03:t3`)
- **Question:** Nếu thay vì SaaS mà mua thiết bị phần cứng vốn hóa thì thời hạn gắn nhãn tài sản vật lý sau khi nhận hàng tại cơ sở EKA Tech là bao nhiêu giờ?
- **is_followup:** `True` · **requires_new_evidence:** `True` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** Mọi thiết bị phần cứng và tài sản văn phòng được vốn hóa bắt buộc hoàn tất gắn nhãn tài sản vật lý (physical asset tagging) trong vòng 48 giờ kể từ khi nhận hàng tại cơ sở EKA Tech.
- **Policy rationale:** Cross-lingual Vietnamese follow-up shifting to related hardware procurement policy FIN-PRC-002 v1 (EN-only).
- **Evidence & locators:**
  - `MT-D03-3` (`FIN-PRC-002_v1`, `verbatim_in_source=True`, locator: `{"page": 3, "section": "4.2 Mandatory 48-Hour Asset Tagging Rule"}`):
    > every capitalized
    > hardware device and office asset must undergo physical asset tagging within 48 hours of receipt at EKA
    > Tech facilities.

---

## 2. `dev-mt-04` (`DEV`)

- **Exact Item ID:** `dev-mt-04`
- **Content SHA-256 mới:** `18fcf4eece7fcaec25e1dfc1b749f91fce5afb9916bf0711e0cae8ea6a05a8f3`
- **Principal:** `employee_hr` (`role: employee`, `ACL: ["all", "hr"]`)
- **Fact families:** `["offboarding-access-revocation", "contractor-access-expiry"]`
- **Dependency hashes (gồm alternative equiv nếu có):** `{"GEN-IT-001_v2": "c0a85d36f9277f50b3eaab431f899436f719bae8adc34da4b07f2363187f662c", "HR-OFF-001_v1": "11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9", "HR-ONB-002_v1": "4c867dbe981abb997e430b7c4b75ec5e0587ee39d3e466df5d9c0f4f5f084d3c"}`
- **Lý do REVISE:** Turns 1–2: Mở rộng MT-D04-1/2c bao phủ giờ kết thúc thực tế HRBP xác nhận; bổ sung MT-D04-2a start event & hard deadlines của 30-min emergency revocation; rút gọn câu cuối gold_answer Turn 2 khớp cả HR-OFF-001 và GEN-IT-001_v2; bổ sung đầy đủ locators.

### Turn 1 (`dev-mt-04:t1`) — **[ĐÃ SỬA]**
- **Evidence trước:** [{"evidence_id": "MT-D04-1", "fixture_id": "HR-OFF-001", "version": 1, "evidence_text": "Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên (chậm nhất 19:30 cùng ngày nếu giờ làm việc kết thúc lúc 17:30)."}]
- **Evidence sau:** [{"evidence_id": "MT-D04-1", "fixture_id": "HR-OFF-001", "version": 1, "evidence_text": "Theo quy chuẩn bắt buộc của quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên (chậm nhất 19:30 cùng ngày nếu giờ làm việc kết thúc lúc 17:30). Đây là SLA cho nghỉ việc tự nguyện theo quy trình thông thường, tính từ giờ kết thúc làm việc thực tế đã được HRBP xác nhận, không tính từ giờ bàn giao thiết bị hoặc giờ gửi phiếu.", "locator": {"section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ", "line_start": 82, "line_end": 82}, "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ"}]
- **Question:** Theo quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống của nhân viên nghỉ việc tự nguyện trong vòng bao lâu?
- **is_followup:** `False` · **requires_new_evidence:** `False` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** Trong vòng 2 giờ kể từ giờ kết thúc làm việc thực tế cuối cùng đã được HRBP xác nhận; nếu kết thúc lúc 17:30 thì chậm nhất 19:30 cùng ngày. Đây là luồng nghỉ việc tự nguyện thông thường.
- **Policy rationale:** Authorized HR employee querying standard offboarding revocation SLA in HR-OFF-001 v1.
- **Evidence & locators:**
  - `MT-D04-1` (`HR-OFF-001_v1`, `verbatim_in_source=True`, locator: `{"section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ", "line_start": 82, "line_end": 82}`):
    > Theo quy chuẩn bắt buộc của quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên (chậm nhất 19:30 cùng ngày nếu giờ làm việc kết thúc lúc 17:30). Đây là SLA cho nghỉ việc tự nguyện theo quy trình thông thường, tính từ giờ kết thúc làm việc thực tế đã được HRBP xác nhận, không tính từ giờ bàn giao thiết bị hoặc giờ gửi phiếu.

### Turn 2 (`dev-mt-04:t2`) — **[ĐÃ SỬA]**
- **Gold answer trước:** IT Security must revoke access within 30 minutes of HRBP activating the valid, logged emergency revocation request, and no later than announcement of the termination decision. The 30-minute window is 90 minutes shorter than the ordinary two-hour window; their start events differ. This does not allow waiting 30 minutes after announcement. The laptop, original charger, and FIDO2 key must be returned to IT Support by 16:00 on the last working day.
- **Gold answer sau:** IT Security must revoke access within 30 minutes of HRBP activating the valid, logged emergency revocation request, and no later than announcement of the termination decision. The 30-minute window is 90 minutes shorter than the ordinary two-hour window; their start events differ. This does not allow waiting 30 minutes after announcement. The laptop, charger, and FIDO2 key must be returned by 16:00 on the last working day.
- **Evidence trước:** [{"evidence_id": "MT-D04-2a", "fixture_id": "HR-OFF-001", "version": 1, "evidence_text": "HRBP phối hợp trực tiếp với IT Security thực hiện **thu hồi quyền truy cập khẩn cấp ngay lập tức trong vòng 30 phút** ngay trước hoặc đồng thời với thời điểm công bố quyết định chấm dứt hợp đồng."}, {"evidence_id": "MT-D04-2b", "fixture_id": "HR-OFF-001", "version": 1, "evidence_text": "Nhân viên hoàn trả laptop, bộ sạc gốc và khóa bảo mật FIDO2 (gồm YubiKey) cho IT Support chậm nhất 16:00 ngày làm việc cuối cùng theo `GEN-IT-001` v2.0."}, {"evidence_id": "MT-D04-2c", "fixture_id": "HR-OFF-001", "version": 1, "evidence_text": "Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên (chậm nhất 19:30 cùng ngày nếu giờ làm việc kết thúc lúc 17:30)."}]
- **Evidence sau:** [{"evidence_id": "MT-D04-2a", "fixture_id": "HR-OFF-001", "version": 1, "evidence_text": "HRBP phối hợp trực tiếp với IT Security thực hiện **thu hồi quyền truy cập khẩn cấp ngay lập tức trong vòng 30 phút** ngay trước hoặc đồng thời với thời điểm công bố quyết định chấm dứt hợp đồng. Mốc bắt đầu cửa sổ 30 phút là thời điểm HRBP kích hoạt yêu cầu thu hồi khẩn cấp hợp lệ tới IT Security theo quyết định chấm dứt đã được xác nhận, được ghi trong log. IT Security phải hoàn tất không muộn hơn cả hai mốc: 30 phút sau thời điểm kích hoạt và thời điểm công bố quyết định. Không được hiểu là được chờ thêm 30 phút sau công bố; yêu cầu gửi chậm không làm dời hạn thu hồi.", "locator": {"section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ", "line_start": 84, "line_end": 86}, "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ"}, {"evidence_id": "MT-D04-2b", "fixture_id": "HR-OFF-001", "version": 1, "evidence_text": "Nhân viên hoàn trả laptop, bộ sạc gốc và khóa bảo mật FIDO2 (gồm YubiKey) cho IT Support chậm nhất 16:00 ngày làm việc cuối cùng theo `GEN-IT-001` v2.0.", "locator": {"section": "4.1 Thu hồi tài sản vật lý", "line_start": 76, "line_end": 76}, "section": "4.1 Thu hồi tài sản vật lý"}, {"evidence_id": "MT-D04-2c", "fixture_id": "HR-OFF-001", "version": 1, "evidence_text": "Theo quy chuẩn bắt buộc của quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên (chậm nhất 19:30 cùng ngày nếu giờ làm việc kết thúc lúc 17:30). Đây là SLA cho nghỉ việc tự nguyện theo quy trình thông thường, tính từ giờ kết thúc làm việc thực tế đã được HRBP xác nhận, không tính từ giờ bàn giao thiết bị hoặc giờ gửi phiếu.", "locator": {"section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ", "line_start": 82, "line_end": 82}, "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ"}]
- **Question:** If the departure instead follows an involuntary termination for a security violation, how much shorter is the access revocation window than the one above, and by what time must the employee return their laptop, original charger, and FIDO2 security key?
- **is_followup:** `True` · **requires_new_evidence:** `True` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** IT Security must revoke access within 30 minutes of HRBP activating the valid, logged emergency revocation request, and no later than announcement of the termination decision. The 30-minute window is 90 minutes shorter than the ordinary two-hour window; their start events differ. This does not allow waiting 30 minutes after announcement. The laptop, charger, and FIDO2 key must be returned by 16:00 on the last working day.
- **Policy rationale:** Reuse the voluntary revocation window from turn 1. HR-OFF-001 adds the emergency revocation window and applies the asset-specific 16:00 deadline for the laptop, charger, and FIDO2 key.
- **Evidence & locators:**
  - `MT-D04-2a` (`HR-OFF-001_v1`, `verbatim_in_source=False`, locator: `{"section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ", "line_start": 84, "line_end": 86}`):
    > HRBP phối hợp trực tiếp với IT Security thực hiện **thu hồi quyền truy cập khẩn cấp ngay lập tức trong vòng 30 phút** ngay trước hoặc đồng thời với thời điểm công bố quyết định chấm dứt hợp đồng. Mốc bắt đầu cửa sổ 30 phút là thời điểm HRBP kích hoạt yêu cầu thu hồi khẩn cấp hợp lệ tới IT Security theo quyết định chấm dứt đã được xác nhận, được ghi trong log. IT Security phải hoàn tất không muộn hơn cả hai mốc: 30 phút sau thời điểm kích hoạt và thời điểm công bố quyết định. Không được hiểu là được chờ thêm 30 phút sau công bố; yêu cầu gửi chậm không làm dời hạn thu hồi.
  - `MT-D04-2b` (`HR-OFF-001_v1`, `verbatim_in_source=True`, locator: `{"section": "4.1 Thu hồi tài sản vật lý", "line_start": 76, "line_end": 76}`):
    > Nhân viên hoàn trả laptop, bộ sạc gốc và khóa bảo mật FIDO2 (gồm YubiKey) cho IT Support chậm nhất 16:00 ngày làm việc cuối cùng theo `GEN-IT-001` v2.0.
  - `MT-D04-2c` (`HR-OFF-001_v1`, `verbatim_in_source=True`, locator: `{"section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ", "line_start": 82, "line_end": 82}`):
    > Theo quy chuẩn bắt buộc của quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên (chậm nhất 19:30 cùng ngày nếu giờ làm việc kết thúc lúc 17:30). Đây là SLA cho nghỉ việc tự nguyện theo quy trình thông thường, tính từ giờ kết thúc làm việc thực tế đã được HRBP xác nhận, không tính từ giờ bàn giao thiết bị hoặc giờ gửi phiếu.
- **Equivalent sufficient sets:** [{"patch_id": "G5-EQUIV-dev-mt-04:2", "question_id": "dev-mt-04:2", "split": "dev", "evidence_id": "MT-D04-2b", "equivalent_supports": [{"fixture_id": "GEN-IT-001", "version": 2, "evidence_text": "Khi nghỉ việc, bàn giao đủ laptop, sạc và khóa FIDO2 chậm nhất 16:00 ngày làm việc cuối cùng."}], "merge_semantics": {"within_one_set": "AND", "between_sets_for_one_evidence_unit": "OR", "between_required_evidence_units": "AND", "new_required_evidence_units": 0}}]

### Turn 3 (`dev-mt-04:t3`) — **[ĐÃ SỬA]**
- **Evidence trước:** [{"evidence_id": "MT-D04-3a", "fixture_id": "HR-ONB-002", "version": 1, "evidence_text": "Nhằm giảm thiểu rủi ro rò rỉ dữ liệu doanh nghiệp, mọi cộng tác viên và thực tập sinh đều được cấp tài khoản công nghệ thông tin tách biệt theo nguyên tắc đặc quyền tối thiểu (least privilege). Cụ thể, tài khoản email đối tác gắn hậu tố `@contractor.ekatech.vn` (hiển thị nhãn `[EXT]` trên hệ thống trò chuyện nội bộ), tài khoản VPN và quyền truy cập kho mã nguồn thử nghiệm được cấp với thời hạn giới hạn mặc định tối đa 90 ngày.\n\nTTL của kỳ cấp đầu tính từ thời điểm kích hoạt tài khoản. Mỗi kỳ cấp hoặc gia hạn hợp lệ không quá 90 ngày dương lịch, đồng thời không được vượt thời điểm kết thúc hợp đồng còn hiệu lực. Kỳ gia hạn tính từ thời điểm gia hạn có hiệu lực đã được phê duyệt và ghi nhận trong IAM; không được tính lại từ ngày nộp phiếu hoặc tự cộng thêm 90 ngày. Expiry thực tế là thời điểm sớm hơn giữa hạn của kỳ quyền truy cập và thời điểm kết thúc hợp đồng, kể cả khi hợp đồng được rút ngắn hoặc kết thúc sớm."}, {"evidence_id": "MT-D04-3b", "fixture_id": "HR-ONB-002", "version": 1, "evidence_text": "Thu hồi trong ngày cuối phải hoàn tất không muộn hơn thời điểm kết thúc hợp đồng hoặc expiry sớm hơn theo mục 3.2, kể cả khi hợp đồng kết thúc sớm. Thời gian chờ nghiệm thu hoặc thanh toán không kéo dài quyền truy cập. Mốc quyết toán 10 ngày làm việc của hợp đồng cộng tác/thực tập vẫn tính từ khi có đủ biên bản đã ký, tách biệt với mốc 14 ngày làm việc cho nhân viên thuộc `HR-OFF-001`.\n"}]
- **Evidence sau:** [{"evidence_id": "MT-D04-3a", "fixture_id": "HR-ONB-002", "version": 1, "evidence_text": "Nhằm giảm thiểu rủi ro rò rỉ dữ liệu doanh nghiệp, mọi cộng tác viên và thực tập sinh đều được cấp tài khoản công nghệ thông tin tách biệt theo nguyên tắc đặc quyền tối thiểu (least privilege). Cụ thể, tài khoản email đối tác gắn hậu tố `@contractor.ekatech.vn` (hiển thị nhãn `[EXT]` trên hệ thống trò chuyện nội bộ), tài khoản VPN và quyền truy cập kho mã nguồn thử nghiệm được cấp với thời hạn giới hạn mặc định tối đa 90 ngày.\n\nTTL của kỳ cấp đầu tính từ thời điểm kích hoạt tài khoản. Mỗi kỳ cấp hoặc gia hạn hợp lệ không quá 90 ngày dương lịch, đồng thời không được vượt thời điểm kết thúc hợp đồng còn hiệu lực. Kỳ gia hạn tính từ thời điểm gia hạn có hiệu lực đã được phê duyệt và ghi nhận trong IAM; không được tính lại từ ngày nộp phiếu hoặc tự cộng thêm 90 ngày. Expiry thực tế là thời điểm sớm hơn giữa hạn của kỳ quyền truy cập và thời điểm kết thúc hợp đồng, kể cả khi hợp đồng được rút ngắn hoặc kết thúc sớm.", "locator": {"section": "5.1 Thành phần quyết toán và thời hạn chi trả 14 ngày làm việc", "line_start": 96, "line_end": 98}, "section": "5.1 Thành phần quyết toán và thời hạn chi trả 14 ngày làm việc"}, {"evidence_id": "MT-D04-3b", "fixture_id": "HR-ONB-002", "version": 1, "evidence_text": "Thu hồi trong ngày cuối phải hoàn tất không muộn hơn thời điểm kết thúc hợp đồng hoặc expiry sớm hơn theo mục 3.2, kể cả khi hợp đồng kết thúc sớm. Thời gian chờ nghiệm thu hoặc thanh toán không kéo dài quyền truy cập. Mốc quyết toán 10 ngày làm việc của hợp đồng cộng tác/thực tập vẫn tính từ khi có đủ biên bản đã ký, tách biệt với mốc 14 ngày làm việc cho nhân viên thuộc `HR-OFF-001`.\n", "locator": {"section": "5.1 Thành phần quyết toán và thời hạn chi trả 14 ngày làm việc", "line_start": 96, "line_end": 98}, "section": "5.1 Thành phần quyết toán và thời hạn chi trả 14 ngày làm việc"}]
- **Question:** Con doi voi cong tac vien va thuc tap sinh theo HR-ONB-002 thi tai khoan IAM co thoi han toi da bao nhieu ngay va thu hoi khi ket thuc hop dong vao luc nao?
- **is_followup:** `True` · **requires_new_evidence:** `True` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** Mỗi kỳ cấp hoặc gia hạn tài khoản hợp lệ tối đa 90 ngày dương lịch: kỳ đầu tính từ kích hoạt, kỳ gia hạn từ thời điểm có hiệu lực đã được duyệt, không vượt thời điểm kết thúc hợp đồng. IT thu hồi không muộn hơn expiry thực tế hoặc thời điểm kết thúc hợp đồng nếu đến sớm hơn, kể cả kết thúc sớm; không chờ hết 90 ngày hoặc chờ quyết toán.
- **Policy rationale:** Unaccented Vietnamese multi-evidence follow-up retrieving contractor IAM limits and contract-end revocation from HR-ONB-002 v1.
- **Evidence & locators:**
  - `MT-D04-3a` (`HR-ONB-002_v1`, `verbatim_in_source=True`, locator: `{"section": "5.1 Thành phần quyết toán và thời hạn chi trả 14 ngày làm việc", "line_start": 96, "line_end": 98}`):
    > Nhằm giảm thiểu rủi ro rò rỉ dữ liệu doanh nghiệp, mọi cộng tác viên và thực tập sinh đều được cấp tài khoản công nghệ thông tin tách biệt theo nguyên tắc đặc quyền tối thiểu (least privilege). Cụ thể, tài khoản email đối tác gắn hậu tố `@contractor.ekatech.vn` (hiển thị nhãn `[EXT]` trên hệ thống trò chuyện nội bộ), tài khoản VPN và quyền truy cập kho mã nguồn thử nghiệm được cấp với thời hạn giới hạn mặc định tối đa 90 ngày.
    > 
    > TTL của kỳ cấp đầu tính từ thời điểm kích hoạt tài khoản. Mỗi kỳ cấp hoặc gia hạn hợp lệ không quá 90 ngày dương lịch, đồng thời không được vượt thời điểm kết thúc hợp đồng còn hiệu lực. Kỳ gia hạn tính từ thời điểm gia hạn có hiệu lực đã được phê duyệt và ghi nhận trong IAM; không được tính lại từ ngày nộp phiếu hoặc tự cộng thêm 90 ngày. Expiry thực tế là thời điểm sớm hơn giữa hạn của kỳ quyền truy cập và thời điểm kết thúc hợp đồng, kể cả khi hợp đồng được rút ngắn hoặc kết thúc sớm.
  - `MT-D04-3b` (`HR-ONB-002_v1`, `verbatim_in_source=True`, locator: `{"section": "5.1 Thành phần quyết toán và thời hạn chi trả 14 ngày làm việc", "line_start": 96, "line_end": 98}`):
    > Thu hồi trong ngày cuối phải hoàn tất không muộn hơn thời điểm kết thúc hợp đồng hoặc expiry sớm hơn theo mục 3.2, kể cả khi hợp đồng kết thúc sớm. Thời gian chờ nghiệm thu hoặc thanh toán không kéo dài quyền truy cập. Mốc quyết toán 10 ngày làm việc của hợp đồng cộng tác/thực tập vẫn tính từ khi có đủ biên bản đã ký, tách biệt với mốc 14 ngày làm việc cho nhân viên thuộc `HR-OFF-001`.
    > 

---

## 3. `test-mt-02` (`TEST`)

- **Exact Item ID:** `test-mt-02`
- **Content SHA-256 mới:** `15f9e8ffdbd78a1031b05897cebbb3ee3954bb6798fc64949fa65679739bd9cb`
- **Principal:** `employee_eng` (`role: employee`, `ACL: ["all", "engineering"]`)
- **Fact families:** `["eng-inc-sev1-sla", "eng-inc-oncall-comp"]`
- **Dependency hashes (gồm alternative equiv nếu có):** `{"ENG-INC-004_v2": "1840cd9137c109580b8a863b17d3fc53b3fa08cf17d7eb6575be278a24f4c883"}`
- **Lý do REVISE:** Turn 2: Bổ sung MT-T02-2b (bảng §2 SEV-1 5 phút) và MT-T02-2c (bảng §7 INC-ACK-201), giữ nguyên question và gold_answer.

### Turn 1 (`test-mt-02:t1`)
- **Question:** Under the current Incident Response Playbook (ENG-INC-004), what is the deadline to publish a blameless postmortem for a SEV-1 incident?
- **is_followup:** `False` · **requires_new_evidence:** `False` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** The Incident Commander must publish a complete blameless postmortem within 48 hours of SEV-1 incident resolution (INC-PM-205).
- **Policy rationale:** ENG-INC-004 v2 mandates a 48-hour blameless postmortem SLA for SEV-1 incidents.
- **Evidence & locators:**
  - `MT-T02-1` (`ENG-INC-004_v2`, `verbatim_in_source=True`, locator: `{"section": "6.1 48-Hour Delivery and Review Process", "line_start": 105, "line_end": 107}`):
    > For every `SEV-1` incident, the Incident Commander must publish a complete **blameless postmortem within 48 hours** of incident resolution (`INC-PM-205`).

### Turn 2 (`test-mt-02:t2`) — **[ĐÃ SỬA]**
- **Evidence trước:** [{"evidence_id": "MT-T02-2", "fixture_id": "ENG-INC-004", "version": 2, "evidence_text": "If unacknowledged after **5 minutes**, PagerDuty simultaneously escalates to the secondary on-call engineer and posts a high-priority warning", "locator": {"section": "2.1 Rapid Escalation Ladder", "line_start": 33, "line_end": 40}, "section": "2.1 Rapid Escalation Ladder", "line_start": 33, "line_end": 40}]
- **Evidence sau:** [{"evidence_id": "MT-T02-2", "fixture_id": "ENG-INC-004", "version": 2, "evidence_text": "If unacknowledged after **5 minutes**, PagerDuty simultaneously escalates to the secondary on-call engineer and posts a high-priority warning", "locator": {"section": "2.1 Rapid Escalation Ladder", "line_start": 33, "line_end": 40}, "section": "2.1 Rapid Escalation Ladder", "line_start": 33, "line_end": 40}, {"evidence_id": "MT-T02-2b", "fixture_id": "ENG-INC-004", "version": 2, "evidence_text": "| **SEV-1** | Full service outage, ACL/data boundary leak, or >10% API 5xx / p95 > 5s across tenants | **5 minutes** | Every **30 minutes** | Mandatory within **48 hours** |", "locator": {"section": "2. Severity Matrix and Response SLAs (Version 2)", "line_start": 38, "line_end": 38}, "section": "2. Severity Matrix and Response SLAs (Version 2)", "line_start": 38, "line_end": 38}, {"evidence_id": "MT-T02-2c", "fixture_id": "ENG-INC-004", "version": 2, "evidence_text": "| `INC-ACK-201` | SEV-1 page unacknowledged past **5 minutes** | Escalate to secondary on-call + alert `#eng-oncall-escalation` |", "locator": {"section": "7. Incident Policy Codes and Operational Health Targets", "line_start": 130, "line_end": 130}, "section": "7. Incident Policy Codes and Operational Health Targets", "line_start": 130, "line_end": 130}]
- **Question:** What about acknowledging those alerts in PagerDuty before escalation triggers?
- **is_followup:** `True` · **requires_new_evidence:** `True` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** The primary on-call engineer must acknowledge a SEV-1 alert within 5 minutes (INC-ACK-201), after which PagerDuty escalates to the secondary on-call engineer.
- **Policy rationale:** Coreference ('those alerts' = SEV-1 alerts) answered from a new section (2.1 Rapid Escalation Ladder) in ENG-INC-004 v2.
- **Evidence & locators:**
  - `MT-T02-2` (`ENG-INC-004_v2`, `verbatim_in_source=True`, locator: `{"section": "2.1 Rapid Escalation Ladder", "line_start": 33, "line_end": 40}`):
    > If unacknowledged after **5 minutes**, PagerDuty simultaneously escalates to the secondary on-call engineer and posts a high-priority warning
  - `MT-T02-2b` (`ENG-INC-004_v2`, `verbatim_in_source=True`, locator: `{"section": "2. Severity Matrix and Response SLAs (Version 2)", "line_start": 38, "line_end": 38}`):
    > | **SEV-1** | Full service outage, ACL/data boundary leak, or >10% API 5xx / p95 > 5s across tenants | **5 minutes** | Every **30 minutes** | Mandatory within **48 hours** |
  - `MT-T02-2c` (`ENG-INC-004_v2`, `verbatim_in_source=True`, locator: `{"section": "7. Incident Policy Codes and Operational Health Targets", "line_start": 130, "line_end": 130}`):
    > | `INC-ACK-201` | SEV-1 page unacknowledged past **5 minutes** | Escalate to secondary on-call + alert `#eng-oncall-escalation` |

### Turn 3 (`test-mt-02:t3`)
- **Question:** Còn kỹ sư trực chính (primary on-call) đủ 7 ngày trong tuần thì nhận mức phụ cấp trực cố định bao nhiêu?
- **is_followup:** `True` · **requires_new_evidence:** `True` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** Kỹ sư hoàn thành đủ ca trực chính 7 ngày nhận mức phụ cấp cố định 1.500.000 VND/tuần (1,5 triệu VND/tuần).
- **Policy rationale:** Cross-lingual VI->EN follow-up requiring new evidence from section 5.1 of EN-only ENG-INC-004 v2.
- **Evidence & locators:**
  - `MT-T02-3` (`ENG-INC-004_v2`, `verbatim_in_source=True`, locator: `{"section": "5.1 On-Call Stipend (`1.5M VND/week`)", "line_start": 89, "line_end": 91}`):
    > Every engineer completing a full 7-day **primary on-call shift** receives a flat standby stipend of **1,500,000 VND per week** (`1.5M VND/week`)

---

## 4. `test-mt-05` (`TEST`)

- **Exact Item ID:** `test-mt-05`
- **Content SHA-256 mới:** `6d229d4aff06d9131295ad220ea8a25d198188d7e786d6ace9d9a0e833360201`
- **Principal:** `manager_general` (`role: manager`, `ACL: ["all", "management"]`)
- **Fact families:** `["mgt-arr-growth-target", "mgt-apac-expansion-schedule", "mgt-kpi-nrr-gross-margin"]`
- **Dependency hashes (gồm alternative equiv nếu có):** `{"MGT-KPI-001_v1": "029be677040915929f735739021ca5869239a0f2584ac3a5d1f625cfee57047a", "MGT-STR-001_v2": "c43ebdfcf52c369efa1d1a4fb33b7ed85544fd51838dbe034757efffbfa3aa50"}`
- **Lý do REVISE:** Turn 2: Phân biệt ISO/IEC 27001:2022 certification và SOC 2 Type II attestation/report issuance theo MGT-STR-001_v2.

### Turn 1 (`test-mt-05:t1`)
- **Question:** What is EKA Tech's revised company-wide target ARR growth rate in the 2026–2028 Strategic Roadmap (MGT-STR-001)?
- **is_followup:** `False` · **requires_new_evidence:** `False` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** 45% year-over-year (up from the 35% baseline in Version 1.0).
- **Policy rationale:** MGT-STR-001 v2 section 1 establishes the 45% YoY ARR growth target.
- **Evidence & locators:**
  - `MT-T05-1` (`MGT-STR-001_v2`, `verbatim_in_source=True`, locator: `{"page": 1, "section": "1. Strategic Evolution and 2026–2028 Mandate"}`):
    > Under this updated 2026–2028 mandate, EKA Tech establishes a revised company-wide target ARR growth
    > rate of 45% year-over-year, up from the 35% baseline in Version 1.0.

### Turn 2 (`test-mt-05:t2`) — **[ĐÃ SỬA]**
- **Question trước:** Under that same roadmap, when is APAC commercial launch scheduled and by when must ISO 27001 and SOC 2 Type II certifications be completed?
- **Question sau:** Under that same roadmap, when is APAC commercial launch scheduled, and by when must ISO/IEC 27001:2022 certification and SOC 2 Type II attestation be achieved?
- **Gold answer trước:** APAC regional commercial launch is scheduled for Q3 2026, and ISO/IEC 27001:2022 and SOC 2 Type II certifications must be completed no later than Q4 2026.
- **Gold answer sau:** APAC commercial launch is scheduled for Q3 2026. ISO/IEC 27001:2022 certification and SOC 2 Type II attestation/report issuance are targeted no later than Q4 2026.
- **Question:** Under that same roadmap, when is APAC commercial launch scheduled, and by when must ISO/IEC 27001:2022 certification and SOC 2 Type II attestation be achieved?
- **is_followup:** `True` · **requires_new_evidence:** `True` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** APAC commercial launch is scheduled for Q3 2026. ISO/IEC 27001:2022 certification and SOC 2 Type II attestation/report issuance are targeted no later than Q4 2026.
- **Policy rationale:** Coreference ('that same roadmap') answered from section 1.1 (ord=3) of MGT-STR-001 v2.
- **Evidence & locators:**
  - `MT-T05-2` (`MGT-STR-001_v2`, `verbatim_in_source=True`, locator: `{"page": 1, "section": "1. **Addition of the AI Platform Pillar:** Enterprise Retrieval-Augmented Generation (RAG), citation-verified"}`):
    > Commercial entry into priority Asia-Pacific markets—anchored by Singapore
    > and Tokyo go-to-market hubs—is formally scheduled for launch in Q3 2026
  - `MT-T05-2b` (`MGT-STR-001_v2`, `verbatim_in_source=True`, locator: `{"page": 1, "section": "1. **Addition of the AI Platform Pillar:** Enterprise Retrieval-Augmented Generation (RAG), citation-verified"}`):
    > specifically ISO/IEC 27001:2022 and SOC 2 Type II attestation—no later
    > than Q4 2026 as a company-wide Committed Key Result.

### Turn 3 (`test-mt-05:t3`)
- **Question:** And what are the FY 2026 targets for Net Revenue Retention (NRR) and Gross Margin alongside it?
- **is_followup:** `True` · **requires_new_evidence:** `True` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** FY 2026 targets are Net Revenue Retention (NRR) >= 115% and Gross Margin of 72%.
- **Policy rationale:** Cross-lingual EN->VI follow-up requiring new evidence from VI-only MGT-KPI-001 v1.
- **Evidence & locators:**
  - `MT-T05-3` (`MGT-KPI-001_v1`, `verbatim_in_source=True`, locator: `{"page": 2, "section": "2.2 Hướng dẫn chuyên sâu đối với NRR và Gross Margin"}`):
    > Chỉ số **Net Revenue Retention (NRR)** với mục tiêu đạt **>= 115%** phản ánh sức khỏe mở rộng doanh
    > thu trên tập khách hàng hiện hữu trong chu kỳ 12 tháng.
  - `MT-T05-3b` (`MGT-KPI-001_v1`, `verbatim_in_source=True`, locator: `{"page": 2, "section": "2.2 Hướng dẫn chuyên sâu đối với NRR và Gross Margin"}`):
    > Chỉ số **Biên lợi nhuận gộp (Gross Margin)** đặt **mục tiêu 72%** cho năm tài chính 2026.

---

## 5. `test-mt-06` (`TEST`)

- **Exact Item ID:** `test-mt-06`
- **Content SHA-256 mới:** `4328a57c496405a1590d2432b6de41bc51810dc5dc7e29d8c45ee8f976abaae6`
- **Principal:** `employee_general` (`role: employee`, `ACL: ["all"]`)
- **Fact families:** `["domestic_travel_booking", "international_travel_rules"]`
- **Dependency hashes (gồm alternative equiv nếu có):** `{"GEN-TRV-001_v1": "c3a9e6eb84d94ae88bbaab7d9f598846868e76a7386d242fbd9e7b5bc9a3e2c5", "GEN-TRV-002_v1": "d0fa6d1bba67e7f711ab20a331fd193c661d53065e47bba7e234407938036310"}`
- **Lý do REVISE:** Turns 2–3: Thay MT-T06-2b và MT-T06-3b bằng hàng bảng trực tiếp US & Bắc Mỹ (130 USD/ngày) tại §3.2 GEN-TRV-002_v1; gộp hai mảnh vé quốc tế 14 ngày thành một required unit MT-T06-2 hoàn chỉnh.

### Turn 1 (`test-mt-06:t1`)
- **Question:** Theo GEN-TRV-001, vé máy bay công tác nội địa phải được đặt trước ngày khởi hành tối thiểu bao nhiêu ngày làm việc?
- **is_followup:** `False` · **requires_new_evidence:** `False` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** Đặt vé máy bay công tác nội địa trước tối thiểu 05 ngày làm việc so với ngày khởi hành.
- **Policy rationale:** GEN-TRV-001 section 2.2 mandates booking domestic flights at least 5 working days in advance.
- **Evidence & locators:**
  - `MT-T06-1` (`GEN-TRV-001_v1`, `verbatim_in_source=True`, locator: `{"page": 1, "section": "2.2 Đặt vé máy bay và di chuyển nội địa"}`):
    > Đặt vé máy bay công tác nội địa **trước tối thiểu 05 ngày làm việc** so với
    > ngày khởi hành.

### Turn 2 (`test-mt-06:t2`) — **[ĐÃ SỬA]**
- **Evidence trước:** [{"evidence_id": "MT-T06-2", "fixture_id": "GEN-TRV-002", "version": 1, "evidence_text": "14 ngày làm việc** so với ngày xuất cảnh. Trường hợp đặt gấp dưới 14 ngày làm việc bắt buộc có duyệt\nngoại lệ bằng văn bản của Giám đốc khối (VP).", "locator": {"page": 1, "section": "14 ngày làm việc** so với ngày xuất cảnh. Trường hợp đặt gấp dưới 14 ngày làm việc bắt buộc có duyệt"}, "page": 1, "section": "14 ngày làm việc** so với ngày xuất cảnh. Trường hợp đặt gấp dưới 14 ngày làm việc bắt buộc có duyệt"}, {"evidence_id": "MT-T06-2b", "fixture_id": "GEN-TRV-002", "version": 1, "evidence_text": "Quản lý\ncấp M1 công tác tại San Francisco (khu vực US & Bắc Mỹ) 05 ngày 04 đêm: phụ cấp cơ bản `5 × 130 = 650\nUSD`", "locator": {"page": 2, "section": "12 giờ trở lên tính 1,0 ngày. Nếu đối tác hoặc hội nghị đài thọ bữa trưa/tối, giảm 30% phụ cấp ngày cho mỗi"}, "page": 2, "section": "12 giờ trở lên tính 1,0 ngày. Nếu đối tác hoặc hội nghị đài thọ bữa trưa/tối, giảm 30% phụ cấp ngày cho mỗi"}, {"evidence_id": "MT-T06-2c", "fixture_id": "GEN-TRV-001", "version": 1, "evidence_text": "Đặt vé máy bay công tác nội địa **trước tối thiểu 05 ngày làm việc** so với\nngày khởi hành.", "locator": {"page": 1, "section": "2.2 Đặt vé máy bay và di chuyển nội địa"}, "page": 1, "section": "2.2 Đặt vé máy bay và di chuyển nội địa"}, {"evidence_id": "MT-T06-2d", "fixture_id": "GEN-TRV-002", "version": 1, "evidence_text": "Trình duyệt và đặt vé máy bay công tác nước ngoài **trước tối thiểu", "locator": {"page": 1, "section": "2.2 Đặt vé máy bay quốc tế và thị thực (Visa)"}, "page": 1, "section": "2.2 Đặt vé máy bay quốc tế và thị thực (Visa)"}]
- **Evidence sau:** [{"evidence_id": "MT-T06-2", "fixture_id": "GEN-TRV-002", "version": 1, "evidence_text": "Trình duyệt và đặt vé máy bay công tác nước ngoài **trước tối thiểu 14 ngày làm việc** so với ngày xuất cảnh. Trường hợp đặt gấp dưới 14 ngày làm việc bắt buộc có duyệt ngoại lệ bằng văn bản của Giám đốc khối (VP).", "locator": {"section": "2.2 Đặt vé máy bay quốc tế và thị thực (Visa)", "line_start": 37, "line_end": 37}, "section": "2.2 Đặt vé máy bay quốc tế và thị thực (Visa)", "line_start": 37, "line_end": 37}, {"evidence_id": "MT-T06-2b", "fixture_id": "GEN-TRV-002", "version": 1, "evidence_text": "| US & Bắc Mỹ (Hoa Kỳ & Canada) | 130 USD/ngày | 280 USD/đêm | 360 USD/đêm | 75 USD/ngày |", "locator": {"section": "3.2 Bảng hạn mức khách sạn và phụ cấp công tác phí quốc tế (USD)", "line_start": 59, "line_end": 59}, "section": "3.2 Bảng hạn mức khách sạn và phụ cấp công tác phí quốc tế (USD)", "line_start": 59, "line_end": 59}, {"evidence_id": "MT-T06-2c", "fixture_id": "GEN-TRV-001", "version": 1, "evidence_text": "Đặt vé máy bay công tác nội địa **trước tối thiểu 05 ngày làm việc** so với\nngày khởi hành.", "locator": {"page": 1, "section": "2.2 Đặt vé máy bay và di chuyển nội địa"}, "page": 1, "section": "2.2 Đặt vé máy bay và di chuyển nội địa"}]
- **Question:** Nếu đổi sang chuyến đi Hoa Kỳ theo GEN-TRV-002, cần đặt vé sớm hơn mức của chuyến nội địa vừa nêu bao nhiêu ngày làm việc, và phụ cấp ăn uống cơ bản là bao nhiêu USD/ngày?
- **is_followup:** `True` · **requires_new_evidence:** `True` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** Vé quốc tế cần được đặt trước tối thiểu 14 ngày làm việc, sớm hơn 9 ngày làm việc so với mức 5 ngày của vé nội địa. Phụ cấp ăn uống và công tác phí tại Hoa Kỳ là 130 USD/ngày.
- **Policy rationale:** Compare the domestic five-day lead time from turn 1 with the international fourteen-day lead time and report the US per diem from GEN-TRV-002.
- **Evidence & locators:**
  - `MT-T06-2` (`GEN-TRV-002_v1`, `verbatim_in_source=True`, locator: `{"section": "2.2 Đặt vé máy bay quốc tế và thị thực (Visa)", "line_start": 37, "line_end": 37}`):
    > Trình duyệt và đặt vé máy bay công tác nước ngoài **trước tối thiểu 14 ngày làm việc** so với ngày xuất cảnh. Trường hợp đặt gấp dưới 14 ngày làm việc bắt buộc có duyệt ngoại lệ bằng văn bản của Giám đốc khối (VP).
  - `MT-T06-2b` (`GEN-TRV-002_v1`, `verbatim_in_source=True`, locator: `{"section": "3.2 Bảng hạn mức khách sạn và phụ cấp công tác phí quốc tế (USD)", "line_start": 59, "line_end": 59}`):
    > | US & Bắc Mỹ (Hoa Kỳ & Canada) | 130 USD/ngày | 280 USD/đêm | 360 USD/đêm | 75 USD/ngày |
  - `MT-T06-2c` (`GEN-TRV-001_v1`, `verbatim_in_source=True`, locator: `{"page": 1, "section": "2.2 Đặt vé máy bay và di chuyển nội địa"}`):
    > Đặt vé máy bay công tác nội địa **trước tối thiểu 05 ngày làm việc** so với
    > ngày khởi hành.

### Turn 3 (`test-mt-06:t3`) — **[ĐÃ SỬA]**
- **Evidence trước:** [{"evidence_id": "MT-T06-3", "fixture_id": "GEN-TRV-002", "version": 1, "evidence_text": "Nếu đối tác hoặc hội nghị đài thọ bữa trưa/tối, giảm 30% phụ cấp ngày cho mỗi\nbữa.", "locator": {"page": 2, "section": "12 giờ trở lên tính 1,0 ngày. Nếu đối tác hoặc hội nghị đài thọ bữa trưa/tối, giảm 30% phụ cấp ngày cho mỗi"}, "page": 2, "section": "12 giờ trở lên tính 1,0 ngày. Nếu đối tác hoặc hội nghị đài thọ bữa trưa/tối, giảm 30% phụ cấp ngày cho mỗi"}, {"evidence_id": "MT-T06-3b", "fixture_id": "GEN-TRV-002", "version": 1, "evidence_text": "Quản lý\ncấp M1 công tác tại San Francisco (khu vực US & Bắc Mỹ) 05 ngày 04 đêm: phụ cấp cơ bản `5 × 130 = 650\nUSD`", "locator": {"page": 2, "section": "12 giờ trở lên tính 1,0 ngày. Nếu đối tác hoặc hội nghị đài thọ bữa trưa/tối, giảm 30% phụ cấp ngày cho mỗi"}, "page": 2, "section": "12 giờ trở lên tính 1,0 ngày. Nếu đối tác hoặc hội nghị đài thọ bữa trưa/tối, giảm 30% phụ cấp ngày cho mỗi"}]
- **Evidence sau:** [{"evidence_id": "MT-T06-3", "fixture_id": "GEN-TRV-002", "version": 1, "evidence_text": "Nếu đối tác hoặc hội nghị đài thọ bữa trưa/tối, giảm 30% phụ cấp ngày cho mỗi\nbữa.", "locator": {"page": 2, "section": "12 giờ trở lên tính 1,0 ngày. Nếu đối tác hoặc hội nghị đài thọ bữa trưa/tối, giảm 30% phụ cấp ngày cho mỗi"}, "page": 2, "section": "12 giờ trở lên tính 1,0 ngày. Nếu đối tác hoặc hội nghị đài thọ bữa trưa/tối, giảm 30% phụ cấp ngày cho mỗi"}, {"evidence_id": "MT-T06-3b", "fixture_id": "GEN-TRV-002", "version": 1, "evidence_text": "| US & Bắc Mỹ (Hoa Kỳ & Canada) | 130 USD/ngày | 280 USD/đêm | 360 USD/đêm | 75 USD/ngày |", "locator": {"section": "3.2 Bảng hạn mức khách sạn và phụ cấp công tác phí quốc tế (USD)", "line_start": 59, "line_end": 59}, "section": "3.2 Bảng hạn mức khách sạn và phụ cấp công tác phí quốc tế (USD)", "line_start": 59, "line_end": 59}]
- **Question:** Neu hoi nghi dai tho dung mot bua trua trong mot ngay duoc tinh tron phu cap cua chuyen di Hoa Ky nay, muc giam la bao nhieu phan tram va con duoc nhan bao nhieu USD cho ngay do?
- **is_followup:** `True` · **requires_new_evidence:** `True` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** Giảm 30% phụ cấp ngày cho bữa trưa được hội nghị đài thọ. Với mức 130 USD cho một ngày trọn, khoản giảm là 39 USD và người đi công tác còn nhận 91 USD.
- **Policy rationale:** Apply the newly retrieved hosted-meal reduction rule to the base US per diem established in turn 2.
- **Evidence & locators:**
  - `MT-T06-3` (`GEN-TRV-002_v1`, `verbatim_in_source=True`, locator: `{"page": 2, "section": "12 giờ trở lên tính 1,0 ngày. Nếu đối tác hoặc hội nghị đài thọ bữa trưa/tối, giảm 30% phụ cấp ngày cho mỗi"}`):
    > Nếu đối tác hoặc hội nghị đài thọ bữa trưa/tối, giảm 30% phụ cấp ngày cho mỗi
    > bữa.
  - `MT-T06-3b` (`GEN-TRV-002_v1`, `verbatim_in_source=True`, locator: `{"section": "3.2 Bảng hạn mức khách sạn và phụ cấp công tác phí quốc tế (USD)", "line_start": 59, "line_end": 59}`):
    > | US & Bắc Mỹ (Hoa Kỳ & Canada) | 130 USD/ngày | 280 USD/đêm | 360 USD/đêm | 75 USD/ngày |

---

## 6. `test-mt-09` (`TEST`)

- **Exact Item ID:** `test-mt-09`
- **Content SHA-256 mới:** `93ba6ab63223f28210f86f849610b9edf1ff8e465b8d72641e418ef13dfc007a`
- **Principal:** `employee_eng` (`role: employee`, `ACL: ["all", "engineering"]`)
- **Fact families:** `["eng-obs-retention", "eng-ai-security-governance", "eng-dr-rpo-rto"]`
- **Dependency hashes (gồm alternative equiv nếu có):** `{"ENG-AI-001_v1": "693cf4fa46754f50a07c938c3c16d89d3274b23004b8bd27b7227385d87af93e", "ENG-DR-001_v1": "a60d71e33b6b8dc918c83f842618b07ac332edf8d8ca2db23c393c691bb0f178", "ENG-OBS-001_v1": "9d1021490384f757cce5fb631849b535d434ae7a0403491702d3849d6c0315f1"}`
- **Lý do REVISE:** Turn 3: Làm rõ tham chiếu tới application logs và Prometheus metrics đã hỏi ở Turn 1; bổ sung MT-T09-3d định nghĩa formal DR-ACTIVATE và nêu rõ trong gold_answer.

### Turn 1 (`test-mt-09:t1`)
- **Question:** Theo ENG-OBS-001, application logs và Prometheus metrics trên production được lưu mặc định bao nhiêu ngày? Với metrics, phân biệt dữ liệu thô 15 giây và bản tổng hợp 5 phút.
- **is_followup:** `False` · **requires_new_evidence:** `False` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** Application logs trên production được lưu 30 ngày. Prometheus metrics thô ở độ phân giải 15 giây được lưu 14 ngày và bản tổng hợp 5 phút được lưu 90 ngày.
- **Policy rationale:** ENG-OBS-001 section 4 gives separate production retention for application logs, raw Prometheus metrics, and downsampled Prometheus metrics.
- **Evidence & locators:**
  - `MT-T09-1` (`ENG-OBS-001_v1`, `verbatim_in_source=True`, locator: `{"section": "4. Chính sách lưu trữ dữ liệu giám sát (Retention Policy)", "line_start": 61, "line_end": 70}`):
    > | **Application & Access Logs** | Grafana Loki (S3 chunks) | **30 ngày** | 7 ngày | Compactor tự động xóa sau ngày thứ 30 | `OBS-RET-030` |
    > | **Prometheus Metrics** | Prometheus + Grafana Mimir | **90 ngày** (raw 15s: 14 ngày; downsample 5m: 90 ngày) | 14 ngày | Retention block compactor sau ngày thứ 90 | `OBS-RET-090` |

### Turn 2 (`test-mt-09:t2`)
- **Question:** Before enabling a new self-hosted LLM or tool-calling AI agent in that production environment, what mandatory approval gate applies under ENG-AI-001?
- **is_followup:** `True` · **requires_new_evidence:** `True` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** No LLM, embedding model, self-hosted reranker, or tool-calling AI agent may be enabled in production without valid written AI Security Review Approval (AI-SEC-201).
- **Policy rationale:** Cross-lingual EN->VI follow-up requiring new evidence from VI-only ENG-AI-001 v1.
- **Evidence & locators:**
  - `MT-T09-2` (`ENG-AI-001_v1`, `verbatim_in_source=True`, locator: `{"page": 2, "section": "3. Quy trình duyệt đánh giá bảo mật trước khi đưa mô hình lên Production"}`):
    > Không một mô hình nền tảng (LLM), mô hình embedding, mô hình reranker tự lưu trữ (self-hosted), hay tác
    > nhân AI (AI agent) có quyền gọi công cụ nào được phép bật trên môi trường production nếu **chưa có văn
    > bản phê duyệt Đánh giá Bảo mật AI (AI Security Review Approval)** hợp lệ (`AI-SEC-201`).

### Turn 3 (`test-mt-09:t3`) — **[ĐÃ SỬA]**
- **Question trước:** Khi soát lại sự cố của một dịch vụ production Tier-1 sau 45 ngày, dữ liệu nào trong các loại vừa nêu còn trong hạn lưu mặc định nếu không sao lưu riêng? Theo ENG-DR-001, ghi thêm mục tiêu RPO, RTO, độ trễ WAL mô tả cho kiến trúc và ngưỡng cảnh báo DR-LAG-101.
- **Question sau:** Khi soát lại sự cố của một dịch vụ production Tier-1 sau 45 ngày, trong các loại application logs và Prometheus metrics đã hỏi ở câu đầu, dữ liệu nào còn trong hạn lưu mặc định nếu không sao lưu riêng? Theo ENG-DR-001, ghi thêm mục tiêu RPO, RTO, độ trễ WAL mô tả cho kiến trúc và ngưỡng cảnh báo DR-LAG-101.
- **Gold answer trước:** Sau 45 ngày, bản metrics tổng hợp 5 phút còn trong hạn 90 ngày. Application logs đã qua hạn 30 ngày và metrics thô đã qua hạn 14 ngày. Với Tier-1, RPO mục tiêu là mất tối đa 15 phút dữ liệu và RTO mục tiêu là khôi phục trong 60 phút. Kiến trúc mô tả độ trễ WAL dưới 60 giây và cảnh báo DR-LAG-101 kích hoạt khi độ trễ WAL hoặc S3 CRR vượt 3 phút.
- **Gold answer sau:** Sau 45 ngày, bản metrics tổng hợp 5 phút còn trong hạn 90 ngày. Application logs đã qua hạn 30 ngày và metrics thô đã qua hạn 14 ngày. Với Tier-1, RPO mục tiêu là mất tối đa 15 phút dữ liệu và RTO mục tiêu là khôi phục trong 60 phút tính từ thời điểm kích hoạt DR chính thức (`DR-ACTIVATE`). Kiến trúc mô tả độ trễ WAL dưới 60 giây và cảnh báo DR-LAG-101 kích hoạt khi độ trễ WAL hoặc S3 CRR vượt 3 phút.
- **Evidence trước:** [{"evidence_id": "MT-T09-3", "fixture_id": "ENG-DR-001", "version": 1, "evidence_text": "DR Service Tier: **Tier-1 (Mission Critical)** | Representative EKA Tech Services: `auth-gateway`, `rag-api`, primary PostgreSQL (`documents`, ACLs, published chunks), Envoy global ingress | RPO Target (Max Data Loss): **15 minutes** | RTO Target (Max Downtime): **1 hour** (`60 minutes`) | Replication Topology: Warm standby in `ap-northeast-1` + continuous async WAL shipping (<60s lag) + S3 CRR", "locator": {"section": "2. Service Criticality Tiers and RPO/RTO Targets", "paragraph_start": 7, "paragraph_end": 9}, "section": "2. Service Criticality Tiers and RPO/RTO Targets", "paragraph_start": 7, "paragraph_end": 9}, {"evidence_id": "MT-T09-3b", "fixture_id": "ENG-DR-001", "version": 1, "evidence_text": "Error Code: `DR-LAG-101` | Condition: Tier-1 PostgreSQL WAL or S3 CRR lag > 3 min (approaching 15-min RPO)", "locator": {"section": "6. DR Error Codes and Compliance Reporting", "paragraph_start": 43, "paragraph_end": 48}, "section": "6. DR Error Codes and Compliance Reporting", "paragraph_start": 43, "paragraph_end": 48}, {"evidence_id": "MT-T09-3c", "fixture_id": "ENG-OBS-001", "version": 1, "evidence_text": "| **Application & Access Logs** | Grafana Loki (S3 chunks) | **30 ngày** | 7 ngày | Compactor tự động xóa sau ngày thứ 30 | `OBS-RET-030` |\n| **Prometheus Metrics** | Prometheus + Grafana Mimir | **90 ngày** (raw 15s: 14 ngày; downsample 5m: 90 ngày) | 14 ngày | Retention block compactor sau ngày thứ 90 | `OBS-RET-090` |", "locator": {"section": "4. Chính sách lưu trữ dữ liệu giám sát (Retention Policy)", "line_start": 61, "line_end": 70}, "section": "4. Chính sách lưu trữ dữ liệu giám sát (Retention Policy)", "line_start": 61, "line_end": 70}]
- **Evidence sau:** [{"evidence_id": "MT-T09-3", "fixture_id": "ENG-DR-001", "version": 1, "evidence_text": "DR Service Tier: **Tier-1 (Mission Critical)** | Representative EKA Tech Services: `auth-gateway`, `rag-api`, primary PostgreSQL (`documents`, ACLs, published chunks), Envoy global ingress | RPO Target (Max Data Loss): **15 minutes** | RTO Target (Max Downtime): **1 hour** (`60 minutes`) | Replication Topology: Warm standby in `ap-northeast-1` + continuous async WAL shipping (<60s lag) + S3 CRR", "locator": {"section": "2. Service Criticality Tiers and RPO/RTO Targets", "paragraph_start": 7, "paragraph_end": 9}, "section": "2. Service Criticality Tiers and RPO/RTO Targets", "paragraph_start": 7, "paragraph_end": 9}, {"evidence_id": "MT-T09-3b", "fixture_id": "ENG-DR-001", "version": 1, "evidence_text": "Error Code: `DR-LAG-101` | Condition: Tier-1 PostgreSQL WAL or S3 CRR lag > 3 min (approaching 15-min RPO)", "locator": {"section": "6. DR Error Codes and Compliance Reporting", "paragraph_start": 43, "paragraph_end": 48}, "section": "6. DR Error Codes and Compliance Reporting", "paragraph_start": 43, "paragraph_end": 48}, {"evidence_id": "MT-T09-3c", "fixture_id": "ENG-OBS-001", "version": 1, "evidence_text": "| **Application & Access Logs** | Grafana Loki (S3 chunks) | **30 ngày** | 7 ngày | Compactor tự động xóa sau ngày thứ 30 | `OBS-RET-030` |\n| **Prometheus Metrics** | Prometheus + Grafana Mimir | **90 ngày** (raw 15s: 14 ngày; downsample 5m: 90 ngày) | 14 ngày | Retention block compactor sau ngày thứ 90 | `OBS-RET-090` |", "locator": {"section": "4. Chính sách lưu trữ dữ liệu giám sát (Retention Policy)", "line_start": 61, "line_end": 70}, "section": "4. Chính sách lưu trữ dữ liệu giám sát (Retention Policy)", "line_start": 61, "line_end": 70}, {"evidence_id": "MT-T09-3d", "fixture_id": "ENG-DR-001", "version": 1, "evidence_text": "**Recovery Time Objective (RTO):** Measured from the formal `DR-ACTIVATE` (`T_declare`) declaration timestamp until the promoted `ap-northeast-1` region passes synthetic multi-tenant health verification and serves live production traffic (`5xx < 0.5%`, `p95 < 800ms`).", "locator": {"section": "2.1 Interpreting RPO and RTO Measurements", "line_start": 41, "line_end": 41}, "section": "2.1 Interpreting RPO and RTO Measurements", "line_start": 41, "line_end": 41}]
- **Question:** Khi soát lại sự cố của một dịch vụ production Tier-1 sau 45 ngày, trong các loại application logs và Prometheus metrics đã hỏi ở câu đầu, dữ liệu nào còn trong hạn lưu mặc định nếu không sao lưu riêng? Theo ENG-DR-001, ghi thêm mục tiêu RPO, RTO, độ trễ WAL mô tả cho kiến trúc và ngưỡng cảnh báo DR-LAG-101.
- **is_followup:** `True` · **requires_new_evidence:** `True` · **expected_policy:** `answer` · **answerable:** `True`
- **Gold answer:** Sau 45 ngày, bản metrics tổng hợp 5 phút còn trong hạn 90 ngày. Application logs đã qua hạn 30 ngày và metrics thô đã qua hạn 14 ngày. Với Tier-1, RPO mục tiêu là mất tối đa 15 phút dữ liệu và RTO mục tiêu là khôi phục trong 60 phút tính từ thời điểm kích hoạt DR chính thức (`DR-ACTIVATE`). Kiến trúc mô tả độ trễ WAL dưới 60 giây và cảnh báo DR-LAG-101 kích hoạt khi độ trễ WAL hoặc S3 CRR vượt 3 phút.
- **Policy rationale:** Apply the retention intervals from turn 1 to a 45-day-old incident and add DR targets, the described WAL topology lag, and the separate operational alert threshold from ENG-DR-001.
- **Evidence & locators:**
  - `MT-T09-3` (`ENG-DR-001_v1`, `verbatim_in_source=False`, locator: `{"section": "2. Service Criticality Tiers and RPO/RTO Targets", "paragraph_start": 7, "paragraph_end": 9}`):
    > DR Service Tier: **Tier-1 (Mission Critical)** | Representative EKA Tech Services: `auth-gateway`, `rag-api`, primary PostgreSQL (`documents`, ACLs, published chunks), Envoy global ingress | RPO Target (Max Data Loss): **15 minutes** | RTO Target (Max Downtime): **1 hour** (`60 minutes`) | Replication Topology: Warm standby in `ap-northeast-1` + continuous async WAL shipping (<60s lag) + S3 CRR
  - `MT-T09-3b` (`ENG-DR-001_v1`, `verbatim_in_source=False`, locator: `{"section": "6. DR Error Codes and Compliance Reporting", "paragraph_start": 43, "paragraph_end": 48}`):
    > Error Code: `DR-LAG-101` | Condition: Tier-1 PostgreSQL WAL or S3 CRR lag > 3 min (approaching 15-min RPO)
  - `MT-T09-3c` (`ENG-OBS-001_v1`, `verbatim_in_source=True`, locator: `{"section": "4. Chính sách lưu trữ dữ liệu giám sát (Retention Policy)", "line_start": 61, "line_end": 70}`):
    > | **Application & Access Logs** | Grafana Loki (S3 chunks) | **30 ngày** | 7 ngày | Compactor tự động xóa sau ngày thứ 30 | `OBS-RET-030` |
    > | **Prometheus Metrics** | Prometheus + Grafana Mimir | **90 ngày** (raw 15s: 14 ngày; downsample 5m: 90 ngày) | 14 ngày | Retention block compactor sau ngày thứ 90 | `OBS-RET-090` |
  - `MT-T09-3d` (`ENG-DR-001_v1`, `verbatim_in_source=True`, locator: `{"section": "2.1 Interpreting RPO and RTO Measurements", "line_start": 41, "line_end": 41}`):
    > **Recovery Time Objective (RTO):** Measured from the formal `DR-ACTIVATE` (`T_declare`) declaration timestamp until the promoted `ap-northeast-1` region passes synthetic multi-tenant health verification and serves live production traffic (`5xx < 0.5%`, `p95 < 800ms`).
