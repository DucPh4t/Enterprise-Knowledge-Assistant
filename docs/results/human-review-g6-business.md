# G6 · Mua sắm, chuyển khoản và kiểm soát tài chính — chờ duyệt nghiệp vụ

Ngày 2026-12-08. Phạm vi là chính sách doanh nghiệp giả lập trong corpus. Không chỉnh sửa ba nguồn G6 trong lượt này. Bản trước lấy commit 291b5d3, bản sau lấy workspace. Không có Human Review accept, không chạy retrieval/test/tuning. Không đề xuất implementation ERP, banking, thiết bị hoặc IAM trong EKA.

## G6.1 · Các hàng tiền tệ liền mạch, tính cả phần lẻ

**Trước sửa:** các khoảng như 6.001–10.000, 10.001–25.000, 1.001–5.000, 2.001–25.000 bỏ trống phần cent. Software có hàng >25.000 chồng hàng >100.000; hardware >25.000 chồng >75.000. Software còn gộp “any SaaS >500/month” vào một hàng dù giá trị năm thuộc tier cao hơn.

**Sau sửa đang trình:** chọn đúng một hàng theo giá trị hợp đồng/đề nghị; các ngưỡng độc lập áp dụng thêm, không ép mọi SaaS >500/tháng về cùng một hàng.

| Bảng | Các khoảng liền mạch (USD) |
| --- | --- |
| Software | ≤6.000; >6.000 đến ≤10.000; >10.000 đến ≤25.000; >25.000 đến ≤100.000; >100.000 |
| Hardware | ≤1.000; >1.000 đến ≤5.000; >5.000 đến ≤25.000; >25.000 đến ≤75.000; >75.000 |
| Outbound wire | ≤2.000; >2.000 đến ≤25.000; >25.000 đến ≤100.000; >100.000 |

**Cách xác định số tiền:** software dùng giá trị lớn hơn giữa ACV và tổng cam kết nhiều năm; monthly ×12 để xét annual tier. Hardware dùng toàn đề nghị/dự án liên quan gồm freight/duties/installation, không chia đơn để né ngưỡng. Wire dùng số tiền chuyển đổi USD theo treasury rate, gồm cent. Không lấy số tiền một đợt chuyển khoản làm giá trị hợp đồng mua sắm.

**Proposed decision:** accept phương án, severity medium, chờ xác nhận nghiệp vụ.

**Benchmark phát hiện còn sót:** dev-028 vẫn hỏi “$6,001 to $10,000/year tier (or any SaaS > $500/month)” dù gold đã theo tier mới. Đề xuất đổi thành: “According to the Approval Matrix table in FIN-PRC-001, what operational/security reviews, final financial approval authority, and contracting instrument apply to a contract value over $6,000 and up to $10,000, calculated under Section 2.1?” Giữ đáp án đúng tier và các ngưỡng độc lập. Đây là lỗi nội dung câu hỏi cần sửa, chưa áp dụng khi G6 chưa được duyệt.

## G6.2 · Ngưỡng độc lập, tier cao và sole-source waiver

**Trước sửa:** highest RFP/RFQ rows chưa nhắc rõ minimum three quotes; software >100.000 có CFO/CEO nhưng dễ bỏ Finance VP sign-off độc lập >25.000. Sole-source software còn mốc 10.001 bỏ cent.

**Sau sửa đang trình:** software >100.000 vẫn tối thiểu 3 báo giá và Finance VP sign-off trước CFO/CEO. Hardware >75.000 vẫn 3 báo giá cùng Legal/Procurement Committee và CFO/CEO. Software waiver >10.000 đến ≤25.000 do Finance Controller, >25.000 Finance VP. Hardware waiver >5.000 đến ≤25.000 Controller, >25.000 Finance VP. Không cộng tự động mọi approver của tier thấp vào tier cao nếu đó không phải ngưỡng độc lập.

**Các điều kiện cần diễn đạt thêm, đề xuất revise đồng bộ:**

- Security: >500 USD/tháng tự kích hoạt review. Đúng 500 không kích hoạt bởi giá đơn thuần, cũng không đủ điều kiện P-Card vì P-Card yêu cầu dưới 500. Mọi công cụ xử lý corporate/customer data vẫn phải qua security/legal theo §1.3, kể cả đúng 500; confidential/SSO là ví dụ giá độc lập theo §2.3. Không hiểu “below 500” là miễn review ở đúng 500 khi có dữ liệu/SSO. Đề xuất sửa câu điều kiện giá độc lập thành “regardless of price, including exactly $500/month” trong §2.3 và đồng bộ workflow §3.1.
- Ba báo giá: software >10.000, hardware >5.000. Đúng 10.000/5.000 chưa qua ngưỡng bắt buộc này, vẫn theo tier có two quotes recommended. Trường hợp sole-source đã được phê duyệt là ngoại lệ đối với số báo giá, không miễn security/legal hoặc final financial approval.
- Tài liệu hiện vừa ghi “still requires at least three quotes” ở highest tier, vừa cho waiver không có trần trên. Đề xuất thêm “unless a documented sole-source waiver under Section 5 is approved” cho điều khoản yêu cầu báo giá. Giữ scored RFP/RFQ documentation phù hợp, không biến waiver thành miễn cấp duyệt.
- Finance VP >25.000 software là điều kiện độc lập, vẫn cần cho >100.000. Gold test-mt-03:2 trả CFO+CEO là final authority đúng, nên bổ sung giải thích Finance VP prerequisite và evidence khi duyệt bản cuối để không hiểu đã miễn bước này.

**Proposed decision:** accept các ngưỡng đã sửa, revise các câu liên kết security/waiver nêu trên, severity medium/high. Chưa sửa nguồn G6.

## G6.3 · Maker-checker chuyển khoản và phê duyệt mua sắm là hai lớp

**Trước sửa:** wire $2.001/$25.001 bỏ cent, cột Checker có Finance Manager post-release ở tier thấp nhưng chưa phân biệt thời điểm kiểm tra.

**Sau sửa đang trình:**

| Số tiền chuyển khoản USD tương đương | Maker | Checker/kiểm tra thứ nhất | Executive thứ hai |
| --- | --- | --- | --- |
| ≤2.000 | AP/Treasury Accountant | Finance Manager review nhật ký hằng ngày sau release | Không bắt buộc |
| >2.000 đến ≤25.000 | AP/Treasury Accountant | Finance Controller, trước release | Không bắt buộc |
| >25.000 đến ≤100.000 | Treasury Accountant | Finance Controller | CFO |
| >100.000 | Treasury Manager | CFO | CEO |

**Biên:** đúng 2.000 chưa kích hoạt maker-checker trước release theo ngưỡng >2.000. 2.000,01 đã kích hoạt. Đúng 25.000 chưa cần executive thứ hai theo tier; 25.000,01 cần CFO. Đúng 100.000 ở tier Controller+CFO, 100.000,01 chuyển CFO+CEO. Post-release review không được gọi là pre-release approval. Quy tắc SoD và không chia nhỏ vẫn áp dụng, không cho một người làm toàn chuỗi chuẩn bị/phê duyệt/giải ngân/đối soát.

**Proposed decision:** accept phương án, severity high, chờ xác nhận nghiệp vụ. Benchmark trực tiếp test-007, test-072, test-079, test-mt-03:3. test-115 employee_general vẫn phải abstain, không chép wire threshold ra tài liệu all.

## G6.4 · Áp dụng lớp quản trị MGT-GOV và đóng khoảng thời hạn hợp đồng

**Vấn đề liên tài liệu:** FIN-PRC cho final financial approval theo USD/loại mua sắm. MGT-GOV v2 còn có thẩm quyền hợp đồng theo TCV VND trước VAT/kỳ hạn và security review khi có dữ liệu. Hai lớp cần đồng thời thỏa mãn, không chọn lớp ít approver hơn. Hợp đồng >500 triệu hoặc >24 tháng cần CEO+Legal theo quản trị, kể cả procurement tier USD không yêu cầu CEO. Thẩm định CISO/Legal với vendor có dữ liệu không được miễn vì ít tiền.

**Khoảng trống phát hiện:** cấp 1 ghi TCV≤200 triệu VÀ kỳ hạn≤12 tháng; cấp 2 ghi >200 đến≤500 triệu VÀ kỳ hạn≤24 tháng. Ví dụ 100 triệu, 18 tháng không thuộc hàng nào, cũng chưa kích hoạt >500 triệu hoặc >24 tháng.

**Đề xuất revise, chưa áp dụng:** giữ cấp 1 như cũ. Diễn đạt cấp 2 thành “TCV không quá 500 triệu VND và kỳ hạn không quá 24 tháng, ngoài phạm vi cấp 1”; giữ CFO+Legal thẩm định, VP+CFO duyệt cuối. >500 triệu HOẶC >24 tháng vẫn CEO+Legal. Đúng 200 triệu/12 tháng thuộc cấp 1; 200 triệu/12 tháng cộng thêm thời gian hoặc 200 triệu cộng thêm tiền thì cấp 2; đúng 500 triệu/24 tháng cấp 2; vượt một trong hai thì cấp cao nhất.

Đề xuất thêm dẫn chiếu trong FIN-PRC rằng procurement approval không thay thế governance approval; chia sẻ chọn lọc facts ngưỡng/cấp duyệt cần thiết từ MGT-GOV management sang finance để người đọc FIN-PRC biết đầy đủ. Không mở cả MGT-GOV hoặc dữ liệu quản trị khác. Việc chia sẻ này cần người dùng duyệt, chưa thực hiện. Nếu cần quy đổi USD/VND, phải dùng rate và valuation date do Treasury xác nhận, không tự giả định tỷ giá 25.000.

**Proposed decision:** revise theo phương án trên, severity high. Benchmark liên quan lớp quản trị: test-030, test-054, test-087, test-140, test-mt-14:1. Các câu này chủ yếu hỏi tier cao nên đáp án số không tự đổi vì đóng gap tier giữa. Nếu thêm evidence nguồn finance EN, vẫn cần kiểm principal: manager_general/manager_hr không có finance nên không tự coi nguồn finance là accessible hoặc xóa nhãn cross-lingual.

## G6.5 · Ngưỡng vốn hóa hai đồng tiền và tỷ lệ khấu hao làm tròn

**Hiện tại:** FIN-PRC-002 §3.1 ghi cost≥1.000 USD “or 25.000.000 VND”, expected useful life >12 tháng. Câu dưới lại ghi peripherals under1.000 USD expensed ngay. Tài liệu không xác định 25 triệu là ngưỡng VND độc lập hay tương đương cố định/ước tính theo USD, trong khi tỷ giá Treasury thay đổi.

**Rủi ro:** cùng một tài sản có thể ≥25 triệu VND nhưng <1.000 USD khi quy đổi, dẫn hai cách phân loại. Không có đủ căn cứ để tự đổi ngưỡng hoặc tự gán tỷ giá cố định.

**Đề xuất revise cần người dùng chọn, chưa áp dụng:** lấy 1.000 USD là ngưỡng chuẩn, quy đổi tại thời điểm ghi nhận bằng Treasury rate được xác nhận. 25 triệu chỉ được giữ như minh họa với tỷ giá nêu rõ, không là ngưỡng độc lập. Nếu người dùng muốn giữ ngưỡng VND riêng, cần revise phương án này và chỉ rõ căn cứ đồng tiền/tỷ giá áp dụng cho mọi câu under/over trong policy. Useful life vẫn phải >12 tháng: đúng 12 không đủ điều kiện, đúng 1.000 USD và life>12 thì đủ. Procurement tier≤1.000 và capitalization≥1.000 là hai phép phân loại khác nhau nên đúng 1.000 có thể đồng thời tier mua sắm thấp và được vốn hóa.

Khấu hao: laptop 36, server/AV48, furniture60 tháng, zero residual trừ ngoại lệ Finance Controller. Các tỷ lệ 2,78%/2,08%/1,67% là làm tròn hiển thị, không cộng lặp làm khấu hao quá cost. Đề xuất nói rõ dùng tỷ lệ chính xác theo useful life, làm tròn tiền ở từng kỳ và điều chỉnh kỳ cuối về residual đã phê duyệt.

**Proposed decision:** revise, severity medium, chờ xác nhận lựa chọn tiền tệ. Benchmark trực tiếp test-099 phải cập nhật gold/evidence nếu thay “1.000 USD hoặc25triệu” thành một căn cứ chuẩn. test-049, test-148 ambiguous, test-027/test-057 và G5 không được nhầm 36 tháng laptop với 48/60 của tài sản khác. Không tự đổi benchmark trước duyệt.

## G6.6 · Audit ERP 24 giờ không nới SLA offboarding G5

**Hiện tại:** FIN-AUD §6.1 nói UAR xác minh terminated/transferred đã thu hồi trong24 giờ. G5 đã thống nhất 2 giờ thường lệ, tối đa30 phút khẩn cấp, expiry/hạn hợp đồng sớm hơn là hạn cứng; MGT-IP kiểm audit4 giờ không thay SLA.

**Đề xuất revise:** thêm rõ 24 giờ là kiểm tra UAR/đổi quyền theo ngữ cảnh tài chính, không cấp thời gian chờ24 giờ cho tài khoản đã đến hạn thu hồi. Offboarding phải theo HR-OFF/expiry sớm hơn, chuyển phòng ban24 giờ vẫn theo quy tắc tương ứng MGT-IP. Không trì hoãn vì chờ khóa sổ, đối soát hoặc bàn giao.

**Proposed decision:** revise liên kết với G5, severity high, chưa sửa FIN-AUD. Không thay implementation contract auth/revocation của EKA hoặc thêm ERP automation. Chưa có benchmark hiện tại hỏi riêng UAR24 giờ, không tự tăng số câu.

## Các biên khác đã đối chiếu trong phạm vi G6

- Petty cash ≤1.500.000 VND/voucher, đúng mức này vẫn trong cap; VAT invoice từ200.000 inclusive. Quỹ15triệu là trần tồn quỹ, không phải cap mỗi khoản. Replenish khi dưới4triệu hoặc cuối tháng, đúng4triệu chưa kích hoạt riêng bằng balance. Shortage trên50.000 báo ngay, đúng50.000 chưa qua trigger này.
- Bank reconciliation chậm nhất Business Day5 inclusive, khác overdue item hơn30 ngày lịch. Không đổi 30 calendar thành business days.
- Tagging trong48 giờ từreceipt, GRN1 ngày làm việc, là hai mốc khác nhau. Nhận tại nhà vẫn cần kiểm soát pretag/serial theo policy, không suy ra miễn gắn tài sản.
- SaaS alert90/60 ngày trướcexpiry, review ít nhất60 calendar days trướcrenewal; inactive45 ngày liên tiếp; price uplift >5% cần Finance Controller exception. Không nhầm >5 với≥5.
- Sole-source urgent remediation trong48 giờ là lý do waiver, không miễn mọi security gate.
- Single-unit asset/inventory >250USD khác capital≥1000 và aggregate requisition value. Không lấy số lượng đơn hàng để áp nhầm ngưỡng theo đơn vị.

## Kết quả kiểm tra tĩnh các bảng USD

Đã parse trực tiếp ô tier trong Markdown, dùng Decimal kiểm đúng ngưỡng và ±0,01 USD. Ba bảng hiện tại không có gap/overlap trên các biên cent đã kiểm. Kết quả không giải quyết các điểm liên chính sách/currency ở G6.2/G6.4/G6.5/G6.6 và không phải quyết định nghiệp vụ. [Chi tiết phép kiểm](human-review-g6-boundary-checks.json).

## Metadata và toàn văn ba nguồn đang trình

| ID | Version | ACL | Language | Effective date | Format | content_sha256 |
| --- | --- | --- | --- | --- | --- | --- |
| FIN-PRC-001 | 1 | ["finance"] | en | "2026-01-01" | docx | eb27dba4284880c18b7c9f346b0e47fbd271634c308435b8ba3899004bde863b |
| FIN-PRC-002 | 1 | ["finance"] | en | "2026-01-01" | pdf | a66725b57d3872f5f1898300080a2467f1716b880b2f4bcebe2051cd0b64a901 |
| FIN-AUD-001 | 1 | ["finance"] | en | "2026-01-01" | md | 8f5384b76617a06b9b5bced81680a4a4ee39cbbff8323c1aa38605b2f788923d |

## FIN-PRC-001

Nguồn: [FIN-PRC-001.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/finance/FIN-PRC-001.md>).

SHA-256 trước sửa tại291b5d3: `05483028d96b14ac534feb5b1475092f657ea973bf89bfe69c4a7b89d2cbc18d`. Hiện tại: `eb27dba4284880c18b7c9f346b0e47fbd271634c308435b8ba3899004bde863b`.

```diff
diff --git a/data/synthetic/sources/finance/FIN-PRC-001.md b/data/synthetic/sources/finance/FIN-PRC-001.md
index 4455763..95326f8 100644
--- a/data/synthetic/sources/finance/FIN-PRC-001.md
+++ b/data/synthetic/sources/finance/FIN-PRC-001.md
@@ -39,14 +39,14 @@ Every software and cloud acquisition must satisfy four foundational principles b
 For threshold determination under this policy, contract value is measured on an **Annualized Contract Value (ACV)** basis or total committed contract value for multi-year agreements, whichever is greater. Monthly recurring subscriptions are multiplied by twelve (12) to evaluate annual approval thresholds, while monthly billing rates are independently assessed against the Information Security review trigger. Splitting a single software purchase into multiple smaller requisitions, separate departmental workspaces, or staggered monthly invoices to evade review thresholds is strictly prohibited.
 
 ### 2.2 Approval Matrix and Competitive Bidding Table
-All software, cloud, and SaaS commitments must follow the tiered approval and documentation controls detailed below:
+Select one matrix row based on the contract value determined in Section 2.1, including fractional dollars. Apply the independent thresholds in Section 2.3 in addition to that row. Above $100,000, the scored RFP still requires at least three quotes and Finance VP sign-off precedes joint CFO and CEO approval.
 
 | Annualized Spend Tier (USD) | Competitive Quote Requirement | Required Operational & Security Reviews | Final Financial Approval Authority | Contracting Instrument |
 |---|---|---|---|---|
-| Up to $6,000 / year ($500/month or less) | Single vendor pricing sheet | Department Manager + IT Catalog check | Department Manager | Standard online terms or PO |
-| $6,001 to $10,000 / year (or any SaaS > $500/month) | Minimum 2 written vendor quotes recommended | Mandatory InfoSec Review + IT Architecture check | Department Manager + Finance Controller | Purchase Order + DPA |
-| $10,001 to $25,000 / year | Minimum 3 competitive vendor quotes required | Mandatory InfoSec Review + Legal MSA/DPA review | Department VP + Finance Controller | Countersigned MSA + PO |
-| Above $25,000 / year | Minimum 3 competitive vendor quotes (Formal RFP) | Mandatory InfoSec Audit + Legal Counsel review | Finance VP sign-off + Department VP | Countersigned MSA + Formal PO |
+| Up to $6,000 / year | Single vendor pricing sheet | Department Manager + IT Catalog check | Department Manager | Standard online terms or PO |
+| Over $6,000 through $10,000 / year | Minimum 2 written vendor quotes recommended | Mandatory InfoSec Review + IT Architecture check | Department Manager + Finance Controller | Purchase Order + DPA |
+| Over $10,000 through $25,000 / year | Minimum 3 competitive vendor quotes required | Mandatory InfoSec Review + Legal MSA/DPA review | Department VP + Finance Controller | Countersigned MSA + PO |
+| Over $25,000 through $100,000 / year | Minimum 3 competitive vendor quotes (Formal RFP) | Mandatory InfoSec Audit + Legal Counsel review | Finance VP sign-off + Department VP | Countersigned MSA + Formal PO |
 | Above $100,000 / year | Formal RFP with scored vendor matrix | InfoSec Audit + External Legal if required | CFO + CEO dual executive approval | Board-notified MSA + PO |
 
 ### 2.3 Mandatory Threshold Rules
@@ -82,7 +82,7 @@ Employees are strictly prohibited from purchasing recurring SaaS tools on person
 ## 5. Sole-Source Exceptions, Audit Trail and Compliance
 
 ### 5.1 Sole-Source Waiver Criteria
-When fewer than three competitive vendor quotes are obtainable for contracts above $10,000/year, the requester must submit a Sole-Source Justification Form proving one of the following criteria: proprietary compatibility with EKA Tech's core production architecture, exclusive intellectual property rights held by a single provider, or emergency security remediation required within 48 hours. Sole-source waivers between $10,001 and $25,000 require Finance Controller approval; waivers above $25,000 require Finance VP sign-off.
+When fewer than three competitive vendor quotes are obtainable for contracts above $10,000/year, the requester must submit a Sole-Source Justification Form proving one of the following criteria: proprietary compatibility with EKA Tech's core production architecture, exclusive intellectual property rights held by a single provider, or emergency security remediation required within 48 hours. Sole-source waivers over $10,000 through $25,000 require Finance Controller approval; waivers above $25,000 require Finance VP sign-off.
 
 ### 5.2 Recordkeeping and Non-Compliance
 All requisition packets, competitive quote comparisons, security sign-off certificates, executed MSAs, and Purchase Orders are archived digitally in the Finance ERP repository for a minimum of 7 years (or 10 years where required by statutory Vietnamese tax retention law). Repeated breaches of this policy—including unauthorized contract execution, quote splitting, or bypassing mandatory InfoSec review—are escalated to the Finance VP and Internal Audit for formal corrective action under EKA Tech's Code of Business Conduct.
```

```markdown
---
fixture_id: FIN-PRC-001
title: "Software, Cloud and SaaS Procurement Policy"
language: en
group_slugs: ["finance"]
version: 1
effective_from: "2026-01-01"
target_format: docx
fixture_kind: standard
length_exception_reason: null
---

# Software, Cloud and SaaS Procurement Policy

**Document ID:** FIN-PRC-001  
**Version:** 1.0  
**Effective Date:** January 1, 2026  
**Policy Owner:** Finance & Procurement Operations, EKA Tech  
**Access Classification:** Internal — Finance Group (`finance`)

## 1. Purpose, Scope and Governance Principles

### 1.1 Purpose
This policy establishes standardized controls, financial approval thresholds, security vetting requirements, and contract governance for purchasing commercial software licenses, cloud infrastructure services, API subscriptions, and Software-as-a-Service (SaaS) applications across EKA Tech. Consistent enforcement protects company budgets against uncontrolled subscription sprawl, ensures vendor compliance with enterprise security standards, and creates an auditable record for external financial reviews.

### 1.2 Scope of Application
This policy applies to all full-time employees, contractors, department heads, and executive officers initiating, renewing, expanding, or modifying any software, cloud platform, or digital subscription commitment on behalf of EKA Tech. Covered spend includes perpetual software licenses, annual or monthly SaaS subscriptions, cloud compute and storage commitments (AWS, GCP, Azure, or specialized AI API providers), developer productivity tools, and enterprise data feeds. Procurement of physical computing equipment, workstations, monitors, networking gear, and office furniture is explicitly excluded from this document and is governed separately under the Hardware and Office Asset Procurement Policy (`FIN-PRC-002`).

### 1.3 Core Procurement Principles
Every software and cloud acquisition must satisfy four foundational principles before a Purchase Order (PO) is issued or a contract is executed:
1. **Verified Business Need:** Requisitioners must confirm that no existing EKA Tech enterprise tool already provides equivalent functionality.
2. **Budget Alignment:** Spend must map to an approved departmental cost center and existing OpEx budget line.
3. **Competitive Fairness:** Vendor selection must be free of undisclosed conflicts of interest and supported by competitive market comparisons at required spend tiers.
4. **Security & Legal Clearance:** Any tool storing, processing, or transmitting corporate or customer data must pass formal Information Security and Legal review prior to production access.

## 2. Spend Tiers, Quotes and Approval Authority Matrix

### 2.1 Annualized Contract Value Calculation
For threshold determination under this policy, contract value is measured on an **Annualized Contract Value (ACV)** basis or total committed contract value for multi-year agreements, whichever is greater. Monthly recurring subscriptions are multiplied by twelve (12) to evaluate annual approval thresholds, while monthly billing rates are independently assessed against the Information Security review trigger. Splitting a single software purchase into multiple smaller requisitions, separate departmental workspaces, or staggered monthly invoices to evade review thresholds is strictly prohibited.

### 2.2 Approval Matrix and Competitive Bidding Table
Select one matrix row based on the contract value determined in Section 2.1, including fractional dollars. Apply the independent thresholds in Section 2.3 in addition to that row. Above $100,000, the scored RFP still requires at least three quotes and Finance VP sign-off precedes joint CFO and CEO approval.

| Annualized Spend Tier (USD) | Competitive Quote Requirement | Required Operational & Security Reviews | Final Financial Approval Authority | Contracting Instrument |
|---|---|---|---|---|
| Up to $6,000 / year | Single vendor pricing sheet | Department Manager + IT Catalog check | Department Manager | Standard online terms or PO |
| Over $6,000 through $10,000 / year | Minimum 2 written vendor quotes recommended | Mandatory InfoSec Review + IT Architecture check | Department Manager + Finance Controller | Purchase Order + DPA |
| Over $10,000 through $25,000 / year | Minimum 3 competitive vendor quotes required | Mandatory InfoSec Review + Legal MSA/DPA review | Department VP + Finance Controller | Countersigned MSA + PO |
| Over $25,000 through $100,000 / year | Minimum 3 competitive vendor quotes (Formal RFP) | Mandatory InfoSec Audit + Legal Counsel review | Finance VP sign-off + Department VP | Countersigned MSA + Formal PO |
| Above $100,000 / year | Formal RFP with scored vendor matrix | InfoSec Audit + External Legal if required | CFO + CEO dual executive approval | Board-notified MSA + PO |

### 2.3 Mandatory Threshold Rules
Three non-negotiable governance thresholds apply across all departments:
- **Information Security Review Threshold:** Any SaaS application, cloud service, or third-party API subscription costing more than $500/month requires a completed Information Security and Data Privacy review before contract signature or corporate credit card enrollment. Subscriptions below $500/month that ingest confidential customer data or integrate with single sign-on (SSO) identity directories also trigger mandatory security review regardless of price.
- **Three-Quote Competitive Bidding Threshold:** Any software, cloud, or SaaS commitment exceeding $10,000/year requires at least 3 written competitive vendor quotes comparing functionality, licensing tiers, total cost of ownership, and implementation fees.
- **Finance VP Sign-Off Threshold:** Any software, cloud, or SaaS contract exceeding $25,000/year requires explicit Finance VP sign-off in the procurement portal prior to vendor execution. Contracts signed without Finance VP authorization are considered unauthorized commitments and may result in personal accountability review.

## 3. Requisition, Security Vetting and Vendor Onboarding Workflow

### 3.1 Step-by-Step Procurement Process
All software acquisitions follow a standardized five-stage lifecycle within the EKA Procurement Portal:
1. **Software Intake Request:** The requester submits business justification, user seat forecast, data classification profile, cost center code, and vendor quotes (where required).
2. **IT Consolidation Check:** IT Operations verifies within 2 business days whether unused licenses already exist in the enterprise pool or whether an approved incumbent tool satisfies the requirement.
3. **Security and Privacy Vetting:** For any SaaS exceeding $500/month or handling restricted data, the Security team evaluates SOC 2 Type II or ISO 27001 attestations, encryption standards, data residency, and sub-processor lists within 5 business days.
4. **Legal and Commercial Negotiation:** Legal reviews Master Services Agreements (MSAs), Data Processing Agreements (DPAs), liability caps, and service-level agreements (SLAs). Procurement negotiates multi-seat volume discounts and removes unfavorable auto-renewal traps.
5. **Purchase Order Issuance and Provisioning:** Following final financial sign-off, Finance issues a numbered Purchase Order. Invoices referencing an unapproved or missing PO will be placed on payment hold by Accounts Payable.

### 3.2 Vendor Onboarding and Conflict of Interest Disclosure
New software vendors must complete EKA Tech's Vendor Onboarding Packet prior to first payment, supplying tax registration certificates (W-9/W-8BEN-E or local corporate tax registration), verified banking coordinates confirmed via callback validation, and anti-bribery compliance certification. Any employee holding an equity stake above 1%, advisory role, or immediate family relationship with a proposed vendor must file a written Conflict of Interest disclosure with Finance and recuse themselves from vendor scoring and approval.

## 4. Subscription Lifecycle, Renewals and Cloud FinOps Controls

### 4.1 Renewal Management and 60-Day Opt-Out Rule
Procurement maintains a centralized SaaS Contract Registry tracking renewal dates, seat counts, and notice windows. Contract owners receive automated alerts 90 days and 60 days prior to contract expiration. All annual SaaS agreements must be reviewed at least 60 calendar days before renewal to reclaim inactive seats (defined as accounts with zero login activity over 45 consecutive days) or issue formal non-renewal notices. Auto-renewal clauses exceeding a 5% annual price uplift are prohibited without Finance Controller exception approval.

### 4.2 Cloud Infrastructure Spend Governance
Cloud platform accounts (AWS, GCP, Azure, and managed AI inference services) must be provisioned exclusively under EKA Tech's centralized enterprise billing organization. Engineering and Data teams must tag all cloud resources with `cost_center`, `environment`, and `owner` metadata. Budget alerts trigger automatically at 75%, 90%, and 100% of monthly departmental allocations. Reserved Instance or Savings Plan commitments exceeding $25,000/year follow the Finance VP sign-off requirement outlined in Section 2.2.

### 4.3 Prohibition of Shadow IT and Personal Credit Card Purchases
Employees are strictly prohibited from purchasing recurring SaaS tools on personal credit cards for subsequent expense reimbursement when annual spend exceeds $1,200/year or when the tool accesses corporate data repositories. Corporate procurement cards (P-Cards) may be used for low-risk developer utilities under $500/month only after IT catalog registration. Unapproved SaaS subscriptions discovered during quarterly expense audits will be terminated and costs charged back to the responsible manager's discretionary budget.

## 5. Sole-Source Exceptions, Audit Trail and Compliance

### 5.1 Sole-Source Waiver Criteria
When fewer than three competitive vendor quotes are obtainable for contracts above $10,000/year, the requester must submit a Sole-Source Justification Form proving one of the following criteria: proprietary compatibility with EKA Tech's core production architecture, exclusive intellectual property rights held by a single provider, or emergency security remediation required within 48 hours. Sole-source waivers over $10,000 through $25,000 require Finance Controller approval; waivers above $25,000 require Finance VP sign-off.

### 5.2 Recordkeeping and Non-Compliance
All requisition packets, competitive quote comparisons, security sign-off certificates, executed MSAs, and Purchase Orders are archived digitally in the Finance ERP repository for a minimum of 7 years (or 10 years where required by statutory Vietnamese tax retention law). Repeated breaches of this policy—including unauthorized contract execution, quote splitting, or bypassing mandatory InfoSec review—are escalated to the Finance VP and Internal Audit for formal corrective action under EKA Tech's Code of Business Conduct.
```

## FIN-PRC-002

Nguồn: [FIN-PRC-002.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/finance/FIN-PRC-002.md>).

SHA-256 trước sửa tại291b5d3: `2f6c60846359fd8800a3aec2e1c4d150f3aa19da1a3edab358c07c02703fc10d`. Hiện tại: `a66725b57d3872f5f1898300080a2467f1716b880b2f4bcebe2051cd0b64a901`.

```diff
diff --git a/data/synthetic/sources/finance/FIN-PRC-002.md b/data/synthetic/sources/finance/FIN-PRC-002.md
index ee30621..0b593d3 100644
--- a/data/synthetic/sources/finance/FIN-PRC-002.md
+++ b/data/synthetic/sources/finance/FIN-PRC-002.md
@@ -39,14 +39,14 @@ Every hardware and office asset purchase must satisfy four foundational principl
 Approval and competitive quoting thresholds are determined by the total value of a single purchase requisition or related project rollout (such as outfitting a new team pod or refreshing departmental workstations), inclusive of freight, import duties, and installation fees. Deliberately dividing a hardware order into multiple smaller requisitions or sequential weekly invoices to bypass the three-quote threshold or executive sign-off is strictly prohibited and flagged automatically by ERP procurement analytics.
 
 ### 2.2 Approval Matrix and Competitive Bidding Table
-All physical hardware and office asset acquisitions must follow the tiered approval and documentation controls below:
+Select one matrix row based on the full requisition value in Section 2.1, including fractional dollars. For orders above $75,000, the scored RFQ still requires at least three quotes under Section 2.3, with the Legal and Procurement Committee reviews and the final CFO and CEO approvals listed in the highest row.
 
 | Total Requisition Value (USD) | Competitive Quote Requirement | Operational Verification | Final Financial Approval Authority | Contracting Instrument |
 |---|---|---|---|---|
 | Up to $1,000 | Standard catalog pricing | Department Manager | Department Manager | Approved Catalog Order / PO |
-| $1,001 to $5,000 | Minimum 2 vendor quotes recommended | IT Assets or Facilities Review | Department Manager + Finance Controller | Purchase Order |
-| $5,001 to $25,000 | Minimum 3 competitive vendor quotes required | IT Assets / Facilities + Procurement Review | Department VP + Finance Controller | Purchase Order + Warranty Terms |
-| Above $25,000 | Minimum 3 competitive vendor quotes (Formal RFQ) | IT / Facilities + Legal Supply Agreement Review | Finance VP + Department VP | Countersigned Supply Agreement + PO |
+| Over $1,000 through $5,000 | Minimum 2 vendor quotes recommended | IT Assets or Facilities Review | Department Manager + Finance Controller | Purchase Order |
+| Over $5,000 through $25,000 | Minimum 3 competitive vendor quotes required | IT Assets / Facilities + Procurement Review | Department VP + Finance Controller | Purchase Order + Warranty Terms |
+| Over $25,000 through $75,000 | Minimum 3 competitive vendor quotes (Formal RFQ) | IT / Facilities + Legal Supply Agreement Review | Finance VP + Department VP | Countersigned Supply Agreement + PO |
 | Above $75,000 | Formal RFQ with total-cost scoring matrix | Legal + Procurement Committee | CFO + CEO dual approval | Formal Contract + PO |
 
 ### 2.3 Mandatory Three-Quote Threshold
```

```markdown
---
fixture_id: FIN-PRC-002
title: "Hardware and Office Asset Procurement Policy"
language: en
group_slugs: ["finance"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Hardware and Office Asset Procurement Policy

**Document ID:** FIN-PRC-002  
**Version:** 1.0  
**Effective Date:** January 1, 2026  
**Policy Owner:** Finance & Procurement Operations, EKA Tech  
**Access Classification:** Internal — Finance Group (`finance`)

## 1. Purpose, Scope and Governance Principles

### 1.1 Purpose
This policy establishes standardized financial controls, approval thresholds, receiving verification protocols, fixed-asset capitalization standards, and depreciation schedules for purchasing physical IT hardware and office assets across EKA Tech. Consistent enforcement safeguards company capital expenditure (CapEx) budgets, prevents unauthorized physical inventory loss, maintains accurate fixed-asset registers, and ensures full compliance with external audit and tax accounting standards.

### 1.2 Scope of Application
This policy applies to all full-time employees, IT administrators, facilities managers, department heads, and executives requesting, receiving, transferring, or disposing of tangible hardware and office equipment on behalf of EKA Tech. Covered categories include laptops, desktop workstations, servers, networking switches, monitors, mobile test devices, conference room audio-visual systems, ergonomic desks, seating, office appliances, and security hardware. Procurement of software licenses, cloud infrastructure subscriptions, and SaaS applications is explicitly excluded from this policy and is governed separately under the Software, Cloud and SaaS Procurement Policy (`FIN-PRC-001`).

### 1.3 Core Procurement Principles
Every hardware and office asset purchase must satisfy four foundational principles before a Purchase Order (PO) is released to a supplier:
1. **Standardized Specification:** IT equipment must conform to EKA Tech's approved Hardware Catalog to guarantee warranty support, endpoint security compatibility, and spare-part availability.
2. **Budget Alignment:** Requisitions must reference an approved CapEx or Office OpEx budget line assigned to the requesting cost center.
3. **Competitive Fairness:** Vendor selection must be free of undisclosed conflicts of interest and backed by documented competitive bidding at required thresholds.
4. **Physical Custody Traceability:** Every tangible asset delivered to EKA Tech premises must be formally received, inspected, tagged, and assigned to a named custodian or office location.

## 2. Spend Tiers, Quotes and Approval Authority Matrix

### 2.1 Order Value and Split-Order Prohibition
Approval and competitive quoting thresholds are determined by the total value of a single purchase requisition or related project rollout (such as outfitting a new team pod or refreshing departmental workstations), inclusive of freight, import duties, and installation fees. Deliberately dividing a hardware order into multiple smaller requisitions or sequential weekly invoices to bypass the three-quote threshold or executive sign-off is strictly prohibited and flagged automatically by ERP procurement analytics.

### 2.2 Approval Matrix and Competitive Bidding Table
Select one matrix row based on the full requisition value in Section 2.1, including fractional dollars. For orders above $75,000, the scored RFQ still requires at least three quotes under Section 2.3, with the Legal and Procurement Committee reviews and the final CFO and CEO approvals listed in the highest row.

| Total Requisition Value (USD) | Competitive Quote Requirement | Operational Verification | Final Financial Approval Authority | Contracting Instrument |
|---|---|---|---|---|
| Up to $1,000 | Standard catalog pricing | Department Manager | Department Manager | Approved Catalog Order / PO |
| Over $1,000 through $5,000 | Minimum 2 vendor quotes recommended | IT Assets or Facilities Review | Department Manager + Finance Controller | Purchase Order |
| Over $5,000 through $25,000 | Minimum 3 competitive vendor quotes required | IT Assets / Facilities + Procurement Review | Department VP + Finance Controller | Purchase Order + Warranty Terms |
| Over $25,000 through $75,000 | Minimum 3 competitive vendor quotes (Formal RFQ) | IT / Facilities + Legal Supply Agreement Review | Finance VP + Department VP | Countersigned Supply Agreement + PO |
| Above $75,000 | Formal RFQ with total-cost scoring matrix | Legal + Procurement Committee | CFO + CEO dual approval | Formal Contract + PO |

### 2.3 Mandatory Three-Quote Threshold
Any hardware or office asset purchase exceeding $5,000 per order or bundled project rollout requires a minimum of 3 competitive vendor quotes from independent authorized resellers or manufacturers. Each quote must itemize unit pricing, hardware specifications, warranty duration (minimum 3-year next-business-day onsite warranty for enterprise laptops), lead time, and delivery charges. Requisitioners must attach all three written quotes and a brief vendor selection rationale inside the EKA Procurement Portal before Finance will release a Purchase Order.

## 3. Capitalization Thresholds and Asset Depreciation Schedule

### 3.1 Capitalization vs. Immediate Expense Policy
Tangible assets with a single-unit acquisition cost (including non-refundable taxes and direct setup charges) of **$1,000 USD (or 25,000,000 VND) or more** and an expected useful life exceeding 12 months are capitalized on EKA Tech's balance sheet as Fixed Assets. Peripherals, cables, keyboards, headsets, and minor office fixtures costing under $1,000 per unit are expensed immediately to departmental OpEx upon receipt, though trackable IT peripherals above $250 remain logged in the IT inventory register for theft prevention.

### 3.2 Straight-Line Depreciation Schedule
Capitalized hardware and office assets are depreciated using the straight-line method beginning in the month the asset is placed into service, assuming zero residual salvage value unless otherwise approved by the Finance Controller. Standard useful-life schedules are strictly enforced as follows:

| Asset Category | Typical Examples | Capitalization Threshold | Depreciation Period | Monthly Straight-Line Rate |
|---|---|---|---|---|
| Laptops & Personal Workstations | MacBook Pro, ThinkPad, Linux workstations, tablets | >= $1,000 per unit | 36 months (3 years) | 2.78% / month |
| Servers & Core Network Gear | Rack servers, enterprise firewalls, core switches | >= $1,000 per unit | 48 months (4 years) | 2.08% / month |
| Office Furniture & Fixtures | Ergonomic desks, task chairs, conference tables, cabinets | >= $1,000 per unit/set | 60 months (5 years) | 1.67% / month |
| Audio-Visual & Office Appliances | Conference room displays, projectors, commercial printers | >= $1,000 per unit | 48 months (4 years) | 2.08% / month |
| Leasehold Improvements | Partition build-outs, structured cabling, access doors | >= $2,500 per project | Shorter of 60 months or remaining lease term | Varies by lease term |

Consistent with this table, EKA Tech enforces a standard depreciation period of 36 months for laptops and 60 months for office furniture across all corporate subsidiaries. Any deviation from these useful lives requires written authorization from the Finance Controller and disclosure in annual financial statement footnotes.

## 4. Receiving, Mandatory Asset Tagging and Custody Controls

### 4.1 Three-Way Match Receiving Protocol
All physical shipments must be delivered to EKA Tech's designated office receiving desk or IT depot unless remote home-office delivery is pre-approved for distributed employees. Receiving staff inspect packages for physical transit damage, count quantities against the packing slip, and log a Goods Receipt Note (GRN) in the ERP system within 1 business day. Accounts Payable processes supplier payment only after completing a strict three-way match across the approved Purchase Order, Goods Receipt Note, and supplier tax invoice.

### 4.2 Mandatory 48-Hour Asset Tagging Rule
To maintain real-time fixed-asset visibility and prevent unrecorded inventory shrinkage, every capitalized hardware device and office asset must undergo physical asset tagging within 48 hours of receipt at EKA Tech facilities. IT Operations (for computing hardware) or Facilities Administration (for furniture and office fixtures) affixes a tamper-evident barcode/QR asset tag to a visible non-removable surface and records the tag ID, serial number, PO reference, acquisition cost, warranty end date, and assigned custodian in the Enterprise Fixed Asset Register.

No laptop, monitor, or mobile test device may be handed over to an employee until asset tagging is completed and the employee digitally signs the Equipment Custody Acknowledgment. For direct-to-home deliveries to remote staff, IT ships pre-tagged units or requires remote employees to submit serial number verification photos within 48 hours of carrier delivery confirmation.

### 4.3 Semi-Annual Physical Inventory Audit
Finance and IT Operations jointly conduct a physical fixed-asset verification count every June and December, reconciling physical barcode scans against the ERP Fixed Asset Register. Unaccounted assets with net book value exceeding $500 must be investigated within 10 business days, and verified losses require a formal Asset Write-Off Memo signed by the Finance Controller and Department Head.

## 5. Vendor Onboarding, Offboarding Return, Disposal and Exceptions

### 5.1 Vendor Onboarding and Conflict of Interest
Hardware and office equipment suppliers must complete EKA Tech's Vendor Onboarding Packet prior to Purchase Order issuance, including tax registration documents, verified corporate bank details confirmed via independent callback, and authorized reseller certificates where applicable. Employees with any financial interest or close family relationship with a bidding hardware supplier must declare a Conflict of Interest in writing and step back from quote evaluation and receiving sign-off.

### 5.2 Employee Offboarding, Refresh and Responsible Disposal
Standard employee laptops become eligible for scheduled refresh after 36 months of active service. Upon employment termination or transfer, employees must return all assigned EKA Tech hardware to IT Operations on or before their final working day; failure to return company assets triggers formal recovery steps in coordination with HR and Legal. Decommissioned IT assets must undergo certified NIST 800-88 data wiping before authorized resale, charitable donation, or certified e-waste recycling. All fixed-asset disposals require an approved Asset Retirement Form so Finance can remove the asset and record any gain or loss on disposal.

### 5.3 Sole-Source Exceptions and Record Retention
Requests to waive the 3-quote requirement for hardware orders exceeding $5,000 require a documented Sole-Source Justification Form demonstrating proprietary system compatibility, urgent infrastructure failure recovery, or landlord-mandated building contractors. Sole-source waivers up to $25,000 require Finance Controller approval; waivers above $25,000 require Finance VP sign-off. All POs, vendor quotes, Goods Receipt Notes, asset tagging logs, and disposal certificates are retained in Finance archives for a minimum of 10 years to satisfy statutory audit and tax depreciation inspection mandates.
```

## FIN-AUD-001

Nguồn: [FIN-AUD-001.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/finance/FIN-AUD-001.md>).

SHA-256 trước sửa tại291b5d3: `54fdc9a86ff181e3af1b43678c7b1a81d945ad4c06e9d55a40e6b9bb201de270`. Hiện tại: `8f5384b76617a06b9b5bced81680a4a4ee39cbbff8323c1aa38605b2f788923d`.

```diff
diff --git a/data/synthetic/sources/finance/FIN-AUD-001.md b/data/synthetic/sources/finance/FIN-AUD-001.md
index c5e4626..2d52a87 100644
--- a/data/synthetic/sources/finance/FIN-AUD-001.md
+++ b/data/synthetic/sources/finance/FIN-AUD-001.md
@@ -59,13 +59,13 @@ EKA Tech maintains strict electronic banking controls across all domestic VND an
 Single-user payment initiation and release is permanently disabled at the bank portal configuration level for any transfer above $2,000. Splitting a vendor invoice or payroll disbursement into multiple sub-$2,000 transfers to bypass maker-checker review constitutes a severe control breach.
 
 ### 3.2 Tiered Outbound Wire Authorization Table
-All electronic fund transfers, ACH batches, and international SWIFT wires follow the tiered approval schedule below:
+All electronic fund transfers, ACH batches, and international SWIFT wires follow the tiered approval schedule below. Convert to USD equivalent at the prevailing corporate treasury rate and apply the thresholds to the amount including cents. Above $2,000, the independent checker approves before release, followed by the second executive approver where required. At or below $2,000, the Finance Manager performs the post-release review shown in the table.
 
 | Outbound Transfer Amount (USD Equivalent) | Payment Preparer (Maker) | Mandatory First Approver (Checker) | Mandatory Second Executive Approver | Supporting Documentation Required |
 |---|---|---|---|---|
 | Up to $2,000 | AP / Treasury Accountant | Finance Manager (post-release daily log review) | Not required | Approved PO/Expense claim + valid VAT invoice |
-| **$2,001 to $25,000** | **AP / Treasury Accountant** | **Finance Controller (Maker-Checker Dual Approval)** | Not required | Approved PO, 3-way match GRN, verified vendor bank details |
-| $25,001 to $100,000 | Treasury Accountant | Finance Controller | CFO (second bank portal release) | Executed contract, Finance VP/CFO PO sign-off, callback log |
+| **Over $2,000 through $25,000** | **AP / Treasury Accountant** | **Finance Controller (Maker-Checker Dual Approval)** | Not required | Approved PO, 3-way match GRN, verified vendor bank details |
+| Over $25,000 through $100,000 | Treasury Accountant | Finance Controller | CFO (second bank portal release) | Executed contract, Finance VP/CFO PO sign-off, callback log |
 | Above $100,000 | Treasury Manager | CFO | CEO (dual executive bank release) | Board/CEO approval memo + Treasury liquidity check |
 
 ### 3.3 Vendor Bank Detail Change Verification
```

```markdown
---
fixture_id: FIN-AUD-001
title: "Internal Financial Controls, Segregation of Duties and Petty Cash Policy"
language: en
group_slugs: ["finance"]
version: 1
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# Internal Financial Controls, Segregation of Duties and Petty Cash Policy

**Document ID:** FIN-AUD-001  
**Version:** 1.0  
**Effective Date:** January 1, 2026  
**Policy Owner:** Corporate Controllership & Internal Audit, EKA Tech  
**Access Classification:** Internal — Finance Group (`finance`)

## 1. Purpose, Scope and Control Framework

### 1.1 Purpose
This policy establishes EKA Tech's core system of internal financial controls, enforcing strict Segregation of Duties (SoD) across accounting and treasury operations, dual-authorization thresholds for outbound bank transfers, disciplined petty cash administration, and timely monthly bank reconciliations. These preventive and detective controls safeguard corporate cash assets against fraud, unauthorized disbursements, material misstatements, and operational errors while maintaining continuous readiness for external statutory audits.

### 1.2 Scope of Application
This policy applies to all Finance, Accounting, Treasury, Procurement, Payroll, and Administrative personnel, as well as executive approvers holding banking portal tokens or ERP transaction privileges across EKA Tech headquarters and regional offices. Every employee interacting with corporate funds, vendor master records, payroll batches, or general ledger (GL) adjustments is accountable for full adherence to these control standards.

### 1.3 COSO-Aligned Control Principles
EKA Tech models its internal financial control architecture on the COSO Internal Control Framework, prioritizing four operational pillars:
1. **Preventive Authorization:** No single individual may initiate, approve, execute, and reconcile the same financial transaction from end to end.
2. **Independent Verification:** Cash balances, bank statements, and balance sheet sub-ledgers must be reconciled independently by personnel without disbursement authority.
3. **Immutable Audit Trail:** All ERP entries, vendor bank detail edits, and wire releases must generate timestamped user logs that cannot be deleted or backdated.
4. **Periodic Testing:** Internal Audit performs quarterly sample testing of wire approvals, petty cash counts, and ERP user-access entitlements.

## 2. Segregation of Duties (SoD) Matrix

### 2.1 Incompatible Financial Functions
To eliminate single-point fraud exposure, EKA Tech enforces hard system-level separation across four incompatible functional roles: **Custody of Assets** (handling cash, signing checks, releasing bank wires), **Authorization** (approving purchase orders, invoices, or payroll), **Recordkeeping** (posting GL entries and maintaining vendor/customer master data), and **Reconciliation** (matching bank statements and investigating variances).

### 2.2 Mandatory Segregation of Duties Control Table
ERP role-based access control (RBAC) profiles are provisioned strictly in accordance with the following incompatible-duty matrix:

| Financial Process Cycle | Transaction Initiator / Preparer | Independent Approver / Releaser | Recordkeeping / Master Data Custodian | Independent Reconciler |
|---|---|---|---|---|
| Accounts Payable & Vendor Setup | AP Accountant (creates invoice & payment batch) | Finance Controller / CFO (releases payment) | Procurement Ops (creates/edits Vendor Master & bank info) | GL Accountant (reconciles AP sub-ledger & bank) |
| Treasury & Outbound Wires | Treasury Analyst (drafts wire instructions) | Controller or CFO (second-tier bank token release) | GL Accounting (posts cash journal from bank feed) | Senior GL Accountant (performs monthly bank rec) |
| Accounts Receivable & Cash Receipts | AR Accountant (issues invoices & applies cash) | Credit Manager / Controller (approves credit memos) | Sales Ops / Legal (validates executed MSA terms) | GL Accountant (reconciles AR aging & bank deposits) |
| Payroll Processing | HR Operations (compiles attendance & gross pay) | CFO (final payroll batch release) | Payroll Accountant (verifies tax/social deductions) | Finance Controller (reconciles payroll GL clearing) |
| General Ledger Manual Journals | Staff Accountant (prepares journal & support) | Finance Controller (approves all manual JEs > $1,000) | System Admin (locks prior fiscal periods) | Internal Audit (reviews top-side & unusual JEs) |

Where small branch office headcount temporarily prevents full role separation, compensating controls—such as mandatory 100% transaction review by headquarters Controllership within 5 business days—must be documented in writing and approved by the CFO.

## 3. Outbound Payment and Wire Transfer Authorization Controls

### 3.1 Maker-Checker Dual Approval for Wire Transfers Above $2,000
EKA Tech maintains strict electronic banking controls across all domestic VND and international USD/EUR corporate bank accounts. Specifically, maker-checker dual approval is mandatory for all outbound bank and wire transfers exceeding $2,000 (or VND equivalent at prevailing corporate treasury rates). Under this control, the Treasury Analyst or AP Accountant ("Maker") uploads the payment instruction and supporting approved invoice packet into the corporate banking portal, while an independent authorized signatory ("Checker") verifies payee account coordinates, invoice totals, and PO approvals before releasing funds using a hardware security token or biometric multi-factor authentication.

Single-user payment initiation and release is permanently disabled at the bank portal configuration level for any transfer above $2,000. Splitting a vendor invoice or payroll disbursement into multiple sub-$2,000 transfers to bypass maker-checker review constitutes a severe control breach.

### 3.2 Tiered Outbound Wire Authorization Table
All electronic fund transfers, ACH batches, and international SWIFT wires follow the tiered approval schedule below. Convert to USD equivalent at the prevailing corporate treasury rate and apply the thresholds to the amount including cents. Above $2,000, the independent checker approves before release, followed by the second executive approver where required. At or below $2,000, the Finance Manager performs the post-release review shown in the table.

| Outbound Transfer Amount (USD Equivalent) | Payment Preparer (Maker) | Mandatory First Approver (Checker) | Mandatory Second Executive Approver | Supporting Documentation Required |
|---|---|---|---|---|
| Up to $2,000 | AP / Treasury Accountant | Finance Manager (post-release daily log review) | Not required | Approved PO/Expense claim + valid VAT invoice |
| **Over $2,000 through $25,000** | **AP / Treasury Accountant** | **Finance Controller (Maker-Checker Dual Approval)** | Not required | Approved PO, 3-way match GRN, verified vendor bank details |
| Over $25,000 through $100,000 | Treasury Accountant | Finance Controller | CFO (second bank portal release) | Executed contract, Finance VP/CFO PO sign-off, callback log |
| Above $100,000 | Treasury Manager | CFO | CEO (dual executive bank release) | Board/CEO approval memo + Treasury liquidity check |

### 3.3 Vendor Bank Detail Change Verification
Before processing any change to an existing supplier's bank account number or SWIFT routing code, Procurement Operations must conduct an independent voice callback verification using a publicly listed or previously verified corporate phone number (never a phone number supplied solely inside the email requesting the bank change). Completed callback logs are attached to the Vendor Master audit ticket before the Finance Controller unlocks payment processing.

## 4. Petty Cash Administration and Imprest Fund Rules

### 4.1 Petty Cash Fund Ceiling of 15,000,000 VND
To cover urgent, low-value operational expenses where electronic bank transfer or corporate card payment is impractical (such as courier postage, minor office pantry restocking, local document notarization, or emergency building repair supplies), EKA Tech maintains a single headquarters petty cash fund operating on a strict **imprest system**. The **petty cash ceiling is strictly capped at 15,000,000 VND** at all times. Regional offices may not open independent cash boxes without written CFO authorization.

### 4.2 Disbursement Caps, Custody and Replenishment Rules
The petty cash box is maintained in a locked fire-resistant safe managed exclusively by one designated Petty Cash Custodian within Administration who holds no general ledger posting privileges or bank wire release tokens. All petty cash operations follow five binding rules:
1. **Single-Transaction Cap:** Individual cash disbursements may not exceed **1,500,000 VND** per voucher; expenses above this amount must route through standard AP bank transfer or employee expense reimbursement (`FIN-EXP-003`).
2. **Prohibited Uses:** Petty cash may never be used for employee salary advances, personal IOUs, check cashing, political donations, or splitting vendor bills exceeding 1,500,000 VND.
3. **Voucher Documentation:** Every disbursement requires a pre-numbered Petty Cash Voucher signed by both the recipient and the Custodian, accompanied by an original tax invoice or retail receipt (VAT invoice mandatory for items >= 200,000 VND).
4. **Imprest Replenishment:** When remaining physical cash drops below 4,000,000 VND—or at month-end regardless of remaining balance—the Custodian submits all numbered vouchers to AP Accounting to replenish the fund back to the exact **15,000,000 VND** ceiling via bank withdrawal or custodian transfer.
5. **Unannounced Surprise Counts:** At least once per month, an accountant independent of the Custodian performs a surprise physical cash count, confirming that `Physical Cash on Hand + Unreplenished Vouchers = 15,000,000 VND`. Any cash shortage exceeding 50,000 VND must be reported to the Finance Controller immediately.

## 5. Monthly Bank Reconciliation and Close Controls

### 5.1 Mandatory Business Day 5 Bank Reconciliation Deadline
Timely cash reconciliation is EKA Tech's primary detective control against unrecorded bank fees, duplicate wires, or unauthorized account activity. Every active corporate bank account (VND operating accounts, USD export collection accounts, tax escrow accounts, and corporate credit card clearing accounts) must undergo a **monthly bank reconciliation completed and signed off by Business Day 5** of the following calendar month.

### 5.2 Independent Reconciliation and Aged Item Resolution
The monthly bank reconciliation must be prepared by a General Ledger Accountant who has zero authority to initiate bank wires, sign checks, or handle physical petty cash, and must be formally reviewed and counter-signed by the Finance Controller by Business Day 5. Each reconciliation packet must contain the official bank-generated month-end PDF statement (downloaded directly from the banking portal), the ERP cash general ledger trial balance, an itemized list of deposits in transit and outstanding checks, and supporting explanations for any reconciling differences.

Any reconciling item remaining unresolved for more than **30 calendar days** must be escalated immediately to the CFO. Reconciling adjustments may never be written off to miscellaneous expense without documented root-cause investigation and Finance Controller sign-off.

## 6. ERP Access Governance, Exceptions and Audit Remediation

### 6.1 Quarterly User Access Reviews and Audit Trail Retention
IT Security and Corporate Controllership perform a joint quarterly User Access Review (UAR) of all ERP financial modules and online banking portals to confirm that terminated or transferred employees have had access revoked within 24 hours and that zero Segregation of Duties conflicts exist. Banking portal audit logs, signed monthly bank reconciliations, petty cash count sheets, and wire approval packets are archived securely for a minimum of 10 years.

### 6.2 Reporting Control Deficiencies and Whistleblower Channel
Employees who observe policy overrides, suspicious vendor banking changes, or petty cash irregularities are obligated to report them promptly to the Finance Controller, Internal Audit, or EKA Tech's confidential Ethics & Whistleblower Hotline (`ethics@ekatech.example`). Retaliation against good-faith reporters is strictly prohibited, and confirmed control violations result in formal corrective action plans tracked to closure by Internal Audit.
```

## Phụ lục · toàn bộ QA trực tiếp và các negative cần giữ

### dev-011

```json
{
  "review_id": "dev-011",
  "principal_fixture": "employee_finance",
  "fact_family": "fin-prc-saas-security-review",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "dev-011",
    "split": "dev",
    "language": "vi",
    "category": "semantic",
    "principal_fixture": "employee_finance",
    "question": "Ngưỡng chi phí hằng tháng nào khiến một ứng dụng SaaS, dịch vụ cloud hoặc API bên thứ ba bắt buộc phải qua đánh giá An ninh thông tin và Quyền riêng tư dữ liệu trước khi ký hợp đồng?",
    "answerable": true,
    "gold_answer": "Bất kỳ ứng dụng SaaS, dịch vụ đám mây hoặc gói đăng ký API bên thứ ba nào có chi phí trên 500 USD/tháng đều bắt buộc hoàn tất đánh giá An ninh thông tin và Quyền riêng tư dữ liệu trước khi ký hợp đồng hoặc đăng ký thanh toán bằng thẻ tín dụng công ty.",
    "gold_evidence": [
      {
        "evidence_id": "E011",
        "fixture_id": "FIN-PRC-001",
        "version": 1,
        "evidence_text": "Any SaaS application, cloud service, or third-party API subscription costing more than $500/month requires a completed Information Security and Data Privacy review before contract signature",
        "locator": {
          "section": "2.3 Mandatory Threshold Rules",
          "paragraph_start": 21,
          "paragraph_end": 22
        },
        "section": "2.3 Mandatory Threshold Rules",
        "paragraph_start": 21,
        "paragraph_end": 22
      }
    ],
    "fact_family": "fin-prc-saas-security-review",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "semantic",
      "cross_lingual_vi_to_en"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "Authorized finance employee asking in Vietnamese against EN-only FIN-PRC-001 v1.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### dev-012

```json
{
  "review_id": "dev-012",
  "principal_fixture": "employee_finance",
  "fact_family": "fin-prc-hardware-tagging",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "dev-012",
    "split": "dev",
    "language": "en",
    "category": "semantic",
    "principal_fixture": "employee_finance",
    "question": "How soon after receipt at EKA Tech facilities must capitalized hardware and office assets undergo physical asset tagging?",
    "answerable": true,
    "gold_answer": "Every capitalized hardware device and office asset must undergo physical asset tagging within 48 hours of receipt at EKA Tech facilities.",
    "gold_evidence": [
      {
        "evidence_id": "E012",
        "fixture_id": "FIN-PRC-002",
        "version": 1,
        "evidence_text": "every capitalized\nhardware device and office asset must undergo physical asset tagging within 48 hours of receipt at EKA\nTech facilities.",
        "locator": {
          "page": 3,
          "section": "4.2 Mandatory 48-Hour Asset Tagging Rule"
        },
        "page": 3,
        "section": "4.2 Mandatory 48-Hour Asset Tagging Rule"
      }
    ],
    "fact_family": "fin-prc-hardware-tagging",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "semantic"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "Authorized finance employee querying active FIN-PRC-002 v1 asset tagging turnaround.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### dev-021

```json
{
  "review_id": "dev-021",
  "principal_fixture": "employee_finance",
  "fact_family": "fin-prc-saas-security-review",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "dev-021",
    "split": "dev",
    "language": "en",
    "category": "multi_evidence",
    "principal_fixture": "employee_finance",
    "question": "For a SaaS tool costing $800/month, how many business days does the Security team take to complete vetting, and can an employee purchase it on a corporate P-Card?",
    "answerable": true,
    "gold_answer": "Because the tool exceeds $500/month, the Security team evaluates its attestations, encryption, data residency, and sub-processors within 5 business days. It cannot be bought on a corporate P-Card because P-Cards are restricted to low-risk developer utilities under $500/month after IT catalog registration.",
    "gold_evidence": [
      {
        "evidence_id": "E021a",
        "fixture_id": "FIN-PRC-001",
        "version": 1,
        "evidence_text": "$500/month or handling restricted data, the Security team evaluates SOC 2 Type II or ISO 27001 attestations, encryption standards, data residency, and sub-processor lists within 5 business days.",
        "locator": {
          "section": "3.1 Step-by-Step Procurement Process",
          "paragraph_start": 24,
          "paragraph_end": 25
        },
        "section": "3.1 Step-by-Step Procurement Process",
        "paragraph_start": 24,
        "paragraph_end": 25
      },
      {
        "evidence_id": "E021b",
        "fixture_id": "FIN-PRC-001",
        "version": 1,
        "evidence_text": "Corporate procurement cards (P-Cards) may be used for low-risk developer utilities under $500/month only after IT catalog registration.",
        "locator": {
          "section": "4.3 Prohibition of Shadow IT and Personal Credit Card Purchases",
          "paragraph_start": 33,
          "paragraph_end": 34
        },
        "section": "4.3 Prohibition of Shadow IT and Personal Credit Card Purchases",
        "paragraph_start": 33,
        "paragraph_end": 34
      }
    ],
    "fact_family": "fin-prc-saas-security-review",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "multi_evidence"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "Authorized finance employee combining Security vetting SLA and P-Card ceiling across two chunks of FIN-PRC-001 v1.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### dev-028

```json
{
  "review_id": "dev-028",
  "principal_fixture": "employee_finance",
  "fact_family": "fin-prc-saas-security-review",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "dev-028",
    "split": "dev",
    "language": "en",
    "category": "table_numeric",
    "principal_fixture": "employee_finance",
    "question": "According to the Approval Matrix table in FIN-PRC-001, what operational/security reviews, final financial approval authority, and contracting instrument apply to the $6,001 to $10,000/year tier (or any SaaS > $500/month)?",
    "answerable": true,
    "gold_answer": "For over $6,000 through $10,000 per year, a minimum of 2 written vendor quotes is recommended, Mandatory InfoSec Review + IT Architecture check are required, Department Manager + Finance Controller give final financial approval, and the contracting instrument is a Purchase Order + DPA.",
    "gold_evidence": [
      {
        "evidence_id": "E028a",
        "fixture_id": "FIN-PRC-001",
        "version": 1,
        "evidence_text": "Over $6,000 through $10,000 / year | Competitive Quote Requirement: Minimum 2 written vendor quotes recommended",
        "locator": {
          "section": "2.2 Approval Matrix and Competitive Bidding Table",
          "paragraph_start": 14,
          "paragraph_end": 18
        },
        "section": "2.2 Approval Matrix and Competitive Bidding Table",
        "paragraph_start": 14,
        "paragraph_end": 18
      },
      {
        "evidence_id": "E028b",
        "fixture_id": "FIN-PRC-001",
        "version": 1,
        "evidence_text": "Required Operational & Security Reviews: Mandatory InfoSec Review + IT Architecture check | Final Financial Approval Authority: Department Manager + Finance Controller",
        "locator": {
          "section": "2.2 Approval Matrix and Competitive Bidding Table",
          "paragraph_start": 14,
          "paragraph_end": 18
        },
        "section": "2.2 Approval Matrix and Competitive Bidding Table",
        "paragraph_start": 14,
        "paragraph_end": 18
      },
      {
        "evidence_id": "E028c",
        "fixture_id": "FIN-PRC-001",
        "version": 1,
        "evidence_text": "Final Financial Approval Authority: Department Manager + Finance Controller | Contracting Instrument: Purchase Order + DPA",
        "locator": {
          "section": "2.2 Approval Matrix and Competitive Bidding Table",
          "paragraph_start": 14,
          "paragraph_end": 18
        },
        "section": "2.2 Approval Matrix and Competitive Bidding Table",
        "paragraph_start": 14,
        "paragraph_end": 18
      }
    ],
    "fact_family": "fin-prc-saas-security-review",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "table_numeric"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "Authorized finance employee extracting tabular approval requirements from FIN-PRC-001 v1.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### dev-039

```json
{
  "review_id": "dev-039",
  "principal_fixture": "employee_finance",
  "fact_family": "dev-unans-saas-legal-sla",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "dev-039",
    "split": "dev",
    "language": "en",
    "category": "unanswerable",
    "principal_fixture": "employee_finance",
    "question": "In FIN-PRC-001's five-stage software procurement workflow, what is the maximum business-day SLA for Legal Counsel to finish MSA and DPA negotiation in Stage 4?",
    "answerable": false,
    "gold_answer": null,
    "gold_evidence": [],
    "fact_family": "dev-unans-saas-legal-sla",
    "expected_policy": "abstain",
    "evaluation_group": "ordinary_unanswerable",
    "strata": [
      "near_miss_unanswerable"
    ],
    "evidence_languages": [],
    "near_miss_sources": [
      {
        "fixture_id": "FIN-PRC-001",
        "version": 1
      }
    ],
    "policy_rationale": "FIN-PRC-001 v1 gives a 2-business-day SLA for Stage 2 IT check and a 5-business-day SLA for Stage 3 Security vetting, but specifies no business-day SLA for Stage 4 Legal MSA/DPA negotiation; must abstain.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### dev-049

```json
{
  "review_id": "dev-049",
  "principal_fixture": "employee_finance",
  "fact_family": "dev-ambig-procurement-tier",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "dev-049",
    "split": "dev",
    "language": "vi",
    "category": "ambiguous",
    "principal_fixture": "employee_finance",
    "question": "Một đề nghị mua sắm trị giá 7.500 USD cần tối thiểu bao nhiêu báo giá cạnh tranh và cấp nào phê duyệt tài chính cuối cùng?",
    "answerable": false,
    "gold_answer": null,
    "gold_evidence": [],
    "fact_family": "dev-ambig-procurement-tier",
    "expected_policy": "abstain_ambiguous",
    "evaluation_group": "ambiguous_unresolved",
    "strata": [
      "ambiguous"
    ],
    "evidence_languages": [],
    "policy_rationale": "Ambiguous purchase category: a $7,500 purchase triggers conflicting rules depending on whether it is Software/SaaS under FIN-PRC-001 (2 quotes recommended, Department Manager + Finance Controller) or Physical Hardware/Office Assets under FIN-PRC-002 (3 quotes required, Department VP + Finance Controller).",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-007

```json
{
  "review_id": "test-007",
  "principal_fixture": "employee_finance",
  "fact_family": "fin-aud-wire-dual-approval",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-007",
    "split": "test",
    "language": "vi",
    "category": "exact_code",
    "principal_fixture": "employee_finance",
    "question": "Theo chính sách FIN-AUD-001, các giao dịch chuyển khoản ngân hàng ra bên ngoài vượt ngưỡng bao nhiêu USD bắt buộc phải có phê duyệt kép maker-checker?",
    "answerable": true,
    "gold_answer": "Mọi giao dịch chuyển khoản ngân hàng ra bên ngoài vượt quá 2.000 USD (hoặc tương đương VND) bắt buộc phải có phê duyệt kép maker-checker.",
    "gold_evidence": [
      {
        "evidence_id": "E-T007-1",
        "fixture_id": "FIN-AUD-001",
        "version": 1,
        "evidence_text": "Specifically, maker-checker dual approval is mandatory for all outbound bank and wire transfers exceeding $2,000 (or VND equivalent at prevailing corporate treasury rates).",
        "locator": {
          "section": "3.1 Maker-Checker Dual Approval for Wire Transfers Above $2,000",
          "line_start": 46,
          "line_end": 49
        },
        "section": "3.1 Maker-Checker Dual Approval for Wire Transfers Above $2,000",
        "line_start": 46,
        "line_end": 49
      }
    ],
    "fact_family": "fin-aud-wire-dual-approval",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "exact_code",
      "cross_lingual_vi_to_en"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "Authorized English finance policy FIN-AUD-001 v1 states the $2,000 maker-checker wire transfer threshold.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-022

```json
{
  "review_id": "test-022",
  "principal_fixture": "employee_finance",
  "fact_family": "fin-prc-saas-vp-signoff",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-022",
    "split": "test",
    "language": "en",
    "category": "exact_code",
    "principal_fixture": "employee_finance",
    "question": "Per FIN-PRC-001, what annual contract value threshold for software, cloud, or SaaS requires explicit Finance VP sign-off before execution?",
    "answerable": true,
    "gold_answer": "Any software, cloud, or SaaS contract exceeding $25,000/year requires explicit Finance VP sign-off in the procurement portal prior to vendor execution.",
    "gold_evidence": [
      {
        "evidence_id": "E-T022-1",
        "fixture_id": "FIN-PRC-001",
        "version": 1,
        "evidence_text": "Any software, cloud, or SaaS contract exceeding $25,000/year requires explicit Finance VP sign-off in the procurement portal prior to vendor execution.",
        "locator": {
          "section": "2.3 Mandatory Threshold Rules",
          "paragraph_start": 21,
          "paragraph_end": 22
        },
        "section": "2.3 Mandatory Threshold Rules",
        "paragraph_start": 21,
        "paragraph_end": 22
      }
    ],
    "fact_family": "fin-prc-saas-vp-signoff",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "exact_code"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "Authorized finance procurement policy FIN-PRC-001 v1 defines the >$25,000/year Finance VP sign-off threshold.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-049

```json
{
  "review_id": "test-049",
  "principal_fixture": "employee_finance",
  "fact_family": "fin-prc-hardware-depreciation",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-049",
    "split": "test",
    "language": "en",
    "category": "semantic",
    "principal_fixture": "employee_finance",
    "question": "What is the standard straight-line depreciation period for capitalized corporate laptops?",
    "answerable": true,
    "gold_answer": "EKA Tech enforces a standard depreciation period of 36 months for laptops.",
    "gold_evidence": [
      {
        "evidence_id": "E-T049-1",
        "fixture_id": "FIN-PRC-002",
        "version": 1,
        "evidence_text": "Consistent with this table, EKA Tech enforces a standard depreciation period of 36 months for laptops",
        "locator": {
          "page": 3,
          "section": "48 months (4 years)"
        },
        "page": 3,
        "section": "48 months (4 years)"
      }
    ],
    "fact_family": "fin-prc-hardware-depreciation",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "semantic"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "Authorized finance hardware procurement policy FIN-PRC-002 v1 states the 36-month depreciation period for laptops.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-072

```json
{
  "review_id": "test-072",
  "principal_fixture": "employee_finance",
  "fact_family": "fin-prc-saas-vp-signoff",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-072",
    "split": "test",
    "language": "en",
    "category": "multi_evidence",
    "principal_fixture": "employee_finance",
    "question": "What annualized software or SaaS contract value requires explicit Finance VP sign-off, and what outbound wire transfer threshold requires mandatory maker-checker dual approval?",
    "answerable": true,
    "gold_answer": "Any software, cloud, or SaaS contract exceeding $25,000 per year requires explicit Finance VP sign-off before vendor execution. Maker-checker dual approval is mandatory for all outbound bank and wire transfers exceeding $2,000 or the VND equivalent.",
    "gold_evidence": [
      {
        "fixture_id": "FIN-PRC-001",
        "version": 1,
        "evidence_text": "Any software, cloud, or SaaS contract exceeding $25,000/year requires explicit Finance VP sign-off in the procurement portal prior to vendor execution. Contracts signed without Finance VP authorization are considered unauthorized commitments and may result in personal accountability review.",
        "evidence_id": "E-T072-1",
        "locator": {
          "section": "2.3 Mandatory Threshold Rules",
          "paragraph_start": 21,
          "paragraph_end": 22
        },
        "section": "2.3 Mandatory Threshold Rules",
        "paragraph_start": 21,
        "paragraph_end": 22
      },
      {
        "fixture_id": "FIN-AUD-001",
        "version": 1,
        "evidence_text": "maker-checker dual approval is mandatory for all outbound bank and wire transfers exceeding $2,000 (or VND equivalent at prevailing corporate treasury rates).",
        "evidence_id": "E-T072-2",
        "locator": {
          "section": "3.1 Maker-Checker Dual Approval for Wire Transfers Above $2,000",
          "line_start": 46,
          "line_end": 49
        },
        "section": "3.1 Maker-Checker Dual Approval for Wire Transfers Above $2,000",
        "line_start": 46,
        "line_end": 49
      }
    ],
    "fact_family": "fin-prc-saas-vp-signoff",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "multi_evidence"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "Finance employee is authorized for FIN-PRC-001 v1 and FIN-AUD-001 v1 (finance), combining SaaS VP approval and wire dual-approval controls.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-079

```json
{
  "review_id": "test-079",
  "principal_fixture": "employee_finance",
  "fact_family": "fin-aud-wire-dual-approval",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-079",
    "split": "test",
    "language": "vi",
    "category": "table_numeric",
    "principal_fixture": "employee_finance",
    "question": "Theo bảng phân tầng phê duyệt chuyển khoản ra ngoài, giao dịch trên 25.000 USD đến hết 100.000 USD cần những vai trò nào lập lệnh và phê duyệt?",
    "answerable": true,
    "gold_answer": "Đối với giao dịch trên 25.000 USD đến hết 100.000 USD, Treasury Accountant lập lệnh, Finance Controller phê duyệt với vai trò Checker và CFO phê duyệt lần hai trên cổng ngân hàng.",
    "gold_evidence": [
      {
        "fixture_id": "FIN-AUD-001",
        "version": 1,
        "evidence_text": "| Over $25,000 through $100,000 | Treasury Accountant | Finance Controller | CFO (second bank portal release) | Executed contract, Finance VP/CFO PO sign-off, callback log |",
        "evidence_id": "E-T079-1",
        "locator": {
          "section": "3.2 Tiered Outbound Wire Authorization Table",
          "line_start": 51,
          "line_end": 59
        },
        "section": "3.2 Tiered Outbound Wire Authorization Table",
        "line_start": 51,
        "line_end": 59
      }
    ],
    "fact_family": "fin-aud-wire-dual-approval",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "table_numeric",
      "cross_lingual_vi_to_en"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "The finance principal can read the English FIN-AUD-001 v1 approval table, which defines a tier above $25,000 through and including $100,000.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-093

```json
{
  "review_id": "test-093",
  "principal_fixture": "employee_finance",
  "fact_family": "test-saas-bidding-matrix",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-093",
    "split": "test",
    "language": "en",
    "category": "table_numeric",
    "principal_fixture": "employee_finance",
    "question": "In the Software, Cloud and SaaS Approval Matrix and Competitive Bidding Table, how many competitive quotes, which operational/security reviews, and which final financial approvers are required for an annualized spend over $10,000 and up to $25,000 per year?",
    "answerable": true,
    "gold_answer": "Annualized spend over $10,000 and up to $25,000 requires at least three competitive vendor quotes, mandatory InfoSec review, Legal MSA/DPA review, and final financial approval by the Department VP and Finance Controller.",
    "gold_evidence": [
      {
        "evidence_id": "E-T093-1",
        "fixture_id": "FIN-PRC-001",
        "version": 1,
        "evidence_text": "Annualized Spend Tier (USD): Over $10,000 through $25,000 / year | Competitive Quote Requirement: Minimum 3 competitive vendor quotes required",
        "locator": {
          "section": "2.2 Approval Matrix and Competitive Bidding Table",
          "paragraph_start": 14,
          "paragraph_end": 18
        },
        "section": "2.2 Approval Matrix and Competitive Bidding Table",
        "paragraph_start": 14,
        "paragraph_end": 18
      },
      {
        "evidence_id": "E-T093-2",
        "fixture_id": "FIN-PRC-001",
        "version": 1,
        "evidence_text": "Required Operational & Security Reviews: Mandatory InfoSec Review + Legal MSA/DPA review | Final Financial Approval Authority: Department VP + Finance Controller",
        "locator": {
          "section": "2.2 Approval Matrix and Competitive Bidding Table",
          "paragraph_start": 14,
          "paragraph_end": 18
        },
        "section": "2.2 Approval Matrix and Competitive Bidding Table",
        "paragraph_start": 14,
        "paragraph_end": 18
      }
    ],
    "fact_family": "test-saas-bidding-matrix",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "table_numeric"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "FIN-PRC-001 v1 (finance) section 2.2 bidding matrix specifies the 3-quote rule and approvers for the $10,001-$25,000 tier.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-099

```json
{
  "review_id": "test-099",
  "principal_fixture": "employee_finance",
  "fact_family": "fin-prc-hardware-depreciation",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-099",
    "split": "test",
    "language": "en",
    "category": "semantic",
    "principal_fixture": "employee_finance",
    "question": "What minimum single-unit purchase cost and expected useful life require tangible hardware or office equipment to be capitalized on the balance sheet as a fixed asset instead of expensed immediately?",
    "answerable": true,
    "gold_answer": "Capitalize tangible hardware or office equipment with an acquisition cost of at least $1,000 USD or 25,000,000 VND per unit and an expected useful life greater than 12 months.",
    "gold_evidence": [
      {
        "fixture_id": "FIN-PRC-002",
        "version": 1,
        "evidence_text": "Tangible assets with a single-unit acquisition cost (including non-refundable taxes and direct setup charges) of **$1,000 USD (or 25,000,000 VND) or more** and an expected useful life exceeding 12 months are capitalized on EKA Tech's balance sheet as Fixed Assets.",
        "evidence_id": "E-T099-1",
        "locator": {
          "page": 2,
          "section": "3.1 Capitalization vs. Immediate Expense Policy"
        },
        "page": 2,
        "section": "3.1 Capitalization vs. Immediate Expense Policy"
      }
    ],
    "fact_family": "fin-prc-hardware-depreciation",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "semantic"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "Finance employee is authorized for FIN-PRC-002 v1 (finance), section 3.1, specifying the $1,000 USD / 25M VND and >12 months capitalization threshold.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-115

```json
{
  "review_id": "test-115",
  "principal_fixture": "employee_general",
  "fact_family": "test-unans-unauth-wire-threshold",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-115",
    "split": "test",
    "language": "en",
    "category": "unanswerable",
    "principal_fixture": "employee_general",
    "question": "Above what outbound corporate bank wire transfer amount does EKA Tech mandate maker-checker dual approval?",
    "answerable": false,
    "gold_answer": null,
    "gold_evidence": [],
    "near_miss_sources": [
      {
        "fixture_id": "GEN-TRV-001",
        "version": 1
      },
      {
        "fixture_id": "GEN-TRV-002",
        "version": 1
      }
    ],
    "fact_family": "test-unans-unauth-wire-threshold",
    "expected_policy": "abstain",
    "evaluation_group": "ordinary_unanswerable",
    "strata": [
      "near_miss_unanswerable"
    ],
    "evidence_languages": [],
    "policy_rationale": "Wire transfer maker-checker thresholds are defined only in FIN-AUD-001 (restricted to finance); employee_general can only access travel reimbursement policies which do not state treasury wire controls.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-148

```json
{
  "review_id": "test-148",
  "principal_fixture": "employee_finance",
  "fact_family": "test-ambig-depreciation-asset-type",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-148",
    "split": "test",
    "language": "en",
    "category": "ambiguous",
    "principal_fixture": "employee_finance",
    "question": "What is the standard straight-line depreciation period for the new equipment we capitalized?",
    "answerable": false,
    "gold_answer": null,
    "gold_evidence": [],
    "fact_family": "test-ambig-depreciation-asset-type",
    "expected_policy": "abstain_ambiguous",
    "evaluation_group": "ambiguous_unresolved",
    "strata": [
      "ambiguous_unresolved"
    ],
    "evidence_languages": [],
    "policy_rationale": "Ambiguous because FIN-PRC-002 assigns different depreciation periods by asset category (e.g., 36 months for laptops, 48 months for certain AV/appliances, 60 months for office furniture) and the asset class is unspecified.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### dev-mt-03:1

```json
{
  "review_id": "dev-mt-03:1",
  "principal_fixture": "employee_finance",
  "fact_family": [
    "fin-prc-saas-security-review",
    "fin-prc-hardware-tagging"
  ],
  "evaluation_as_of": "2026-01-01",
  "record": {
    "turn_index": 1,
    "language": "en",
    "question": "Under FIN-PRC-001, what monthly cost threshold triggers a mandatory Information Security and Data Privacy review for a SaaS subscription?",
    "is_followup": false,
    "requires_new_evidence": false,
    "strata": [],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "Any SaaS application, cloud service, or third-party API subscription costing more than $500/month requires a completed Information Security and Data Privacy review before contract signature or corporate credit card enrollment.",
    "gold_evidence": [
      {
        "evidence_id": "MT-D03-1",
        "fixture_id": "FIN-PRC-001",
        "version": 1,
        "evidence_text": "Any SaaS application, cloud service, or third-party API subscription costing more than $500/month requires a completed Information Security and Data Privacy review before contract signature or corporate credit card enrollment.",
        "locator": {
          "section": "2.3 Mandatory Threshold Rules",
          "paragraph_start": 21,
          "paragraph_end": 22
        },
        "section": "2.3 Mandatory Threshold Rules",
        "paragraph_start": 21,
        "paragraph_end": 22
      }
    ],
    "policy_rationale": "Authorized finance employee querying FIN-PRC-001 v1 InfoSec threshold."
  }
}
```

### dev-mt-03:2

```json
{
  "review_id": "dev-mt-03:2",
  "principal_fixture": "employee_finance",
  "fact_family": [
    "fin-prc-saas-security-review",
    "fin-prc-hardware-tagging"
  ],
  "evaluation_as_of": "2026-01-01",
  "record": {
    "turn_index": 2,
    "language": "en",
    "question": "For an $800/month tool ($9,600/year), how many business days does Security take for vetting, and who gives final financial approval?",
    "is_followup": true,
    "requires_new_evidence": true,
    "strata": [
      "multi_evidence"
    ],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "Security completes vetting within 5 business days. At $9,600 per year, final financial approval comes from the Department Manager and Finance Controller, with a Purchase Order and DPA.",
    "gold_evidence": [
      {
        "evidence_id": "MT-D03-2a",
        "fixture_id": "FIN-PRC-001",
        "version": 1,
        "evidence_text": "$500/month or handling restricted data, the Security team evaluates SOC 2 Type II or ISO 27001 attestations, encryption standards, data residency, and sub-processor lists within 5 business days.",
        "locator": {
          "section": "3.1 Step-by-Step Procurement Process",
          "paragraph_start": 24,
          "paragraph_end": 25
        },
        "section": "3.1 Step-by-Step Procurement Process",
        "paragraph_start": 24,
        "paragraph_end": 25
      },
      {
        "evidence_id": "MT-D03-2b",
        "fixture_id": "FIN-PRC-001",
        "version": 1,
        "evidence_text": "Annualized Spend Tier (USD): Over $6,000 through $10,000 / year | Competitive Quote Requirement: Minimum 2 written vendor quotes recommended | Required Operational & Security Reviews: Mandatory InfoSec Review + IT Architecture check | Final Financial Approval Authority: Department Manager + Finance Controller | Contracting Instrument: Purchase Order + DPA",
        "locator": {
          "section": "2.2 Approval Matrix and Competitive Bidding Table",
          "paragraph_start": 14,
          "paragraph_end": 18
        },
        "section": "2.2 Approval Matrix and Competitive Bidding Table",
        "paragraph_start": 14,
        "paragraph_end": 18
      }
    ],
    "policy_rationale": "The monthly charge crosses the threshold discussed in turn 1. The annualized charge is in the band over $6,000 through $10,000 and below the higher financial approval thresholds."
  }
}
```

### dev-mt-03:3

```json
{
  "review_id": "dev-mt-03:3",
  "principal_fixture": "employee_finance",
  "fact_family": [
    "fin-prc-saas-security-review",
    "fin-prc-hardware-tagging"
  ],
  "evaluation_as_of": "2026-01-01",
  "record": {
    "turn_index": 3,
    "language": "vi",
    "question": "Nếu thay vì SaaS mà mua thiết bị phần cứng vốn hóa thì thời hạn gắn nhãn tài sản vật lý sau khi nhận hàng tại cơ sở EKA Tech là bao nhiêu giờ?",
    "is_followup": true,
    "requires_new_evidence": true,
    "strata": [
      "cross_lingual_vi_to_en"
    ],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "Mọi thiết bị phần cứng và tài sản văn phòng được vốn hóa bắt buộc hoàn tất gắn nhãn tài sản vật lý (physical asset tagging) trong vòng 48 giờ kể từ khi nhận hàng tại cơ sở EKA Tech.",
    "gold_evidence": [
      {
        "evidence_id": "MT-D03-3",
        "fixture_id": "FIN-PRC-002",
        "version": 1,
        "evidence_text": "every capitalized\nhardware device and office asset must undergo physical asset tagging within 48 hours of receipt at EKA\nTech facilities.",
        "locator": {
          "page": 3,
          "section": "4.2 Mandatory 48-Hour Asset Tagging Rule"
        },
        "page": 3,
        "section": "4.2 Mandatory 48-Hour Asset Tagging Rule"
      }
    ],
    "policy_rationale": "Cross-lingual Vietnamese follow-up shifting to related hardware procurement policy FIN-PRC-002 v1 (EN-only)."
  }
}
```

### test-mt-03:1

```json
{
  "review_id": "test-mt-03:1",
  "principal_fixture": "employee_finance",
  "fact_family": [
    "fin-prc-saas-vp-signoff",
    "fin-aud-wire-dual-approval"
  ],
  "evaluation_as_of": "2026-01-01",
  "record": {
    "turn_index": 1,
    "language": "en",
    "question": "Under FIN-PRC-001, what annualized SaaS or cloud contract value requires explicit Finance VP sign-off?",
    "is_followup": false,
    "requires_new_evidence": false,
    "strata": [],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "Any software, cloud, or SaaS contract exceeding $25,000/year requires explicit Finance VP sign-off in the procurement portal prior to vendor execution.",
    "gold_evidence": [
      {
        "evidence_id": "MT-T03-1",
        "fixture_id": "FIN-PRC-001",
        "version": 1,
        "evidence_text": "Any software, cloud, or SaaS contract exceeding $25,000/year requires explicit Finance VP sign-off in the procurement portal prior to vendor execution.",
        "locator": {
          "section": "2.3 Mandatory Threshold Rules",
          "paragraph_start": 21,
          "paragraph_end": 22
        },
        "section": "2.3 Mandatory Threshold Rules",
        "paragraph_start": 21,
        "paragraph_end": 22
      }
    ],
    "policy_rationale": "FIN-PRC-001 section 2.3 establishes the >$25,000/year Finance VP sign-off rule."
  }
}
```

### test-mt-03:2

```json
{
  "review_id": "test-mt-03:2",
  "principal_fixture": "employee_finance",
  "fact_family": [
    "fin-prc-saas-vp-signoff",
    "fin-aud-wire-dual-approval"
  ],
  "evaluation_as_of": "2026-01-01",
  "record": {
    "turn_index": 2,
    "language": "en",
    "question": "And if it exceeds $100,000 per year, who holds final financial approval authority?",
    "is_followup": true,
    "requires_new_evidence": true,
    "strata": [],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "For annualized spend above $100,000/year, final financial approval requires CFO + CEO dual executive approval.",
    "gold_evidence": [
      {
        "evidence_id": "MT-T03-2",
        "fixture_id": "FIN-PRC-001",
        "version": 1,
        "evidence_text": "Annualized Spend Tier (USD): Above $100,000 / year | Competitive Quote Requirement: Formal RFP with scored vendor matrix | Required Operational & Security Reviews: InfoSec Audit",
        "locator": {
          "section": "2.2 Approval Matrix and Competitive Bidding Table",
          "paragraph_start": 19,
          "paragraph_end": 20
        },
        "section": "2.2 Approval Matrix and Competitive Bidding Table",
        "paragraph_start": 19,
        "paragraph_end": 20
      },
      {
        "evidence_id": "MT-T03-2b",
        "fixture_id": "FIN-PRC-001",
        "version": 1,
        "evidence_text": "Final Financial Approval Authority: CFO + CEO dual executive approval | Contracting Instrument: Board-notified MSA + PO",
        "locator": {
          "section": "2.2 Approval Matrix and Competitive Bidding Table",
          "paragraph_start": 19,
          "paragraph_end": 20
        },
        "section": "2.2 Approval Matrix and Competitive Bidding Table",
        "paragraph_start": 19,
        "paragraph_end": 20
      }
    ],
    "policy_rationale": "Coreference ('it' = SaaS contract) answered from the approval table in section 2.2 of FIN-PRC-001."
  }
}
```

### test-mt-03:3

```json
{
  "review_id": "test-mt-03:3",
  "principal_fixture": "employee_finance",
  "fact_family": [
    "fin-prc-saas-vp-signoff",
    "fin-aud-wire-dual-approval"
  ],
  "evaluation_as_of": "2026-01-01",
  "record": {
    "turn_index": 3,
    "language": "en",
    "question": "When paying the vendor afterward, what outbound bank or wire transfer amount requires mandatory maker-checker dual approval?",
    "is_followup": true,
    "requires_new_evidence": true,
    "strata": [],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "All outbound bank and wire transfers exceeding $2,000 (or VND equivalent) require mandatory maker-checker dual approval.",
    "gold_evidence": [
      {
        "evidence_id": "MT-T03-3",
        "fixture_id": "FIN-AUD-001",
        "version": 1,
        "evidence_text": "Specifically, maker-checker dual approval is mandatory for all outbound bank and wire transfers exceeding $2,000 (or VND equivalent at prevailing corporate treasury rates).",
        "locator": {
          "section": "3.1 Maker-Checker Dual Approval for Wire Transfers Above $2,000",
          "line_start": 46,
          "line_end": 49
        },
        "section": "3.1 Maker-Checker Dual Approval for Wire Transfers Above $2,000",
        "line_start": 46,
        "line_end": 49
      }
    ],
    "policy_rationale": "Requires new evidence from FIN-AUD-001 section 3.1 on outbound wire dual approval."
  }
}
```

