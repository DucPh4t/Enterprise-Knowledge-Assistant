# TEST judge–human disagreements

Full exact disagreements. AI-assisted review packet; human labels remain unchanged.

## BLIND-ST-055 · R0 · faithfulness · test-099

Human raw=2 (normalized=1.0); judge=0.5; absolute difference=0.500000.

Question: What minimum single-unit purchase cost and expected useful life require tangible hardware or office equipment to be capitalized on the balance sheet as a fixed asset instead of expensed immediately?

Frozen reference: Capitalize tangible hardware or office equipment with a single-unit acquisition cost of at least $1,000 USD (converted at the Treasury rate on the recognition date using the unrounded decimal amount; 25,000,000 VND is illustrative only at 25,000 VND/USD) and an expected useful life greater than 12 months.

Original model answer: Tangible assets must be capitalized as Fixed Assets when the single-unit acquisition cost (including non-refundable taxes and direct setup charges) is $1,000 USD or more and the expected useful life exceeds 12 months [S1]. Peripherals, cables, keyboards, headsets, and minor office fixtures costing under $1,000 per unit (or with a useful life of 12 months or less) are expensed immediately to departmental OpEx upon receipt [S1].

As-of: 2026-01-01; principal groups: ['all', 'finance'].

Native judge evidence/reasoning:
```json
[
  {
    "attempt": 1,
    "events": [
      {
        "output": {
          "statements": [
            "Tangible assets must be capitalized as fixed assets when the acquisition cost per unit, including non-refundable taxes and direct setup charges, is at least $1,000 USD.",
            "Tangible assets must be capitalized as fixed assets when the expected useful life exceeds 12 months.",
            "Peripherals, cables, keyboards, headsets, and minor office fixtures costing less than $1,000 per unit are expensed immediately to departmental operating expenses upon receipt.",
            "Peripherals, cables, keyboards, headsets, and minor office fixtures with a useful life of 12 months or less are expensed immediately to departmental operating expenses upon receipt."
          ]
        },
        "schema": "StatementGeneratorOutput"
      },
      {
        "output": {
          "statements": [
            {
              "reason": "The policy requires both an acquisition cost of at least $1,000 and an expected useful life exceeding 12 months for capitalization; the statement omits the useful-life condition.",
              "statement": "Tangible assets must be capitalized as fixed assets when the acquisition cost per unit, including non-refundable taxes and direct setup charges, is at least $1,000 USD.",
              "verdict": 0
            },
            {
              "reason": "The policy also requires a single-unit acquisition cost of at least $1,000, so useful life exceeding 12 months alone is insufficient.",
              "statement": "Tangible assets must be capitalized as fixed assets when the expected useful life exceeds 12 months.",
              "verdict": 0
            },
            {
              "reason": "The policy explicitly says these items costing under $1,000 per unit are expensed immediately to departmental OpEx upon receipt.",
              "statement": "Peripherals, cables, keyboards, headsets, and minor office fixtures costing less than $1,000 per unit are expensed immediately to departmental operating expenses upon receipt.",
              "verdict": 1
            },
            {
              "reason": "The policy explicitly says these items with a useful life of 12 months or less are expensed immediately to departmental OpEx upon receipt.",
              "statement": "Peripherals, cables, keyboards, headsets, and minor office fixtures with a useful life of 12 months or less are expensed immediately to departmental operating expenses upon receipt.",
              "verdict": 1
            }
          ]
        },
        "schema": "NLIStatementOutput"
      }
    ]
  }
]
```

Actual supplied context in exact order:

```text
[S1] title: Hardware and Office Asset Procurement Policy | fixture_id: FIN-PRC-002 | version: v1 | effective_from: 2026-01-01 | locator: page=2, section=3.1 Capitalization vs. Immediate Expense Policy
3.1 Capitalization vs. Immediate Expense Policy
Tangible assets with a single-unit acquisition cost (including non-refundable taxes and direct setup charges)
of **$1,000 USD or more** and an expected useful life exceeding 12 months are capitalized on EKA Tech's
balance sheet as Fixed Assets. For purchases denominated in VND or other currencies, convert to USD at the
corporate Treasury rate effective on the asset recognition date using exact decimal arithmetic (avoiding
binary floating-point rounding) and compare the **unrounded** converted USD amount against the $1,000
threshold (exactly $1,000.00 qualifies if useful life exceeds 12 months; 25,000,000 VND is only an illustrative
equivalent at 25,000 VND/USD, not an independent threshold). Rounding to two decimal places
(`ROUND_HALF_UP`) applies only for display in policies and financial reports and never changes
capitalization classification. Peripherals, cables, keyboards, headsets, and minor office fixtures costing
under $1,000 per unit (or with a useful life of 12 months or less) are expensed immediately to departmental
OpEx upon receipt, though trackable IT peripherals above $250 remain logged in the IT inventory register
for theft prevention.
```

```text
[S2] title: Hardware and Office Asset Procurement Policy | fixture_id: FIN-PRC-002 | version: v1 | effective_from: 2026-01-01 | locator: page=2, section=3.2 Straight-Line Depreciation Schedule
3.2 Straight-Line Depreciation Schedule
Capitalized hardware and office assets are depreciated using the straight-line method beginning in the
month the asset is placed into service, assuming zero residual salvage value unless otherwise approved by
the Finance Controller. Standard useful-life schedules are strictly enforced as follows:
Asset Category
Typical Examples
Capitalization
Threshold
Depreciation Period
Monthly
Straight-Line Rate
Laptops & Personal
Workstations
MacBook Pro,
ThinkPad, Linux
workstations, tablets
>= $1,000 per unit
36 months (3 years)
2.78% / month
Servers & Core
Network Gear
Rack servers,
enterprise firewalls,
core switches
>= $1,000 per unit
48 months (4 years)
2.08% / month
```

```text
[S3] title: Hardware and Office Asset Procurement Policy | fixture_id: FIN-PRC-002 | version: v1 | effective_from: 2026-01-01 | locator: page=3, section=3.2 Straight-Line Depreciation Schedule
3.2 Straight-Line Depreciation Schedule
Asset Category
Typical Examples
Capitalization
Threshold
Depreciation Period
Monthly
Straight-Line Rate
Office Furniture &
Fixtures
Ergonomic desks,
task chairs,
conference tables,
cabinets
>= $1,000 per unit/set
60 months (5 years)
1.67% / month
Audio-Visual & Office
Appliances
Conference room
displays, projectors,
commercial printers
>= $1,000 per unit
48 months (4 years)
2.08% / month
Leasehold
Improvements
Partition build-outs,
structured cabling,
access doors
>= $2,500 per project
Shorter of 60 months
or remaining lease
term
Varies by lease term
Consistent with this table, EKA Tech enforces a standard depreciation period of 36 months for laptops and
60 months for office furniture across all corporate subsidiaries. The monthly rates shown in the table
(2.78%, 2.08%, and 1.67%) are rounded two-decimal display figures only (illustrative of the default
zero-residual case); actual depreciation is computed from the exact straight-line formula `(acquisition_cost -
approved_residual_value) / useful_life_months` (which simplifies to `acquisition_cost / useful_life_months`
when `approved_residual_value = 0`) rather than using the rounded display percentage as an authoritative
multiplier. The $2,500 per-project threshold in the table applies specifically to Leasehold Improvements, not
as a general capitalization threshold across other asset categories. Any deviation from these useful lives
requires written authorization from the Finance Controller and disclosure in annual financial statement
footnotes.
```

```text
[S4] title: Hardware and Office Asset Procurement Policy | fixture_id: FIN-PRC-002 | version: v1 | effective_from: 2026-01-01 | locator: page=3, section=4.2 Mandatory 48-Hour Asset Tagging Rule
4.2 Mandatory 48-Hour Asset Tagging Rule
To maintain real-time fixed-asset visibility and prevent unrecorded inventory shrinkage, every capitalized
hardware device and office asset must undergo physical asset tagging within 48 hours of receipt at EKA
Tech facilities. IT Operations (for computing hardware) or Facilities Administration (for furniture and office
fixtures) affixes a tamper-evident barcode/QR asset tag to a visible non-removable surface and records the
tag ID, serial number, PO reference, acquisition cost, warranty end date, and assigned custodian in the
Enterprise Fixed Asset Register.
No laptop, monitor, or mobile test device may be handed over to an employee until asset tagging is
completed and the employee digitally signs the Equipment Custody Acknowledgment. For direct-to-home
deliveries to remote staff, IT ships pre-tagged units or requires remote employees to submit serial number
verification photos within 48 hours of carrier delivery confirmation.
```

```text
[S5] title: Hardware and Office Asset Procurement Policy | fixture_id: FIN-PRC-002 | version: v1 | effective_from: 2026-01-01 | locator: page=1, section=1.1 Purpose
1.1 Purpose
This policy establishes standardized financial controls, approval thresholds, receiving verification protocols,
fixed-asset capitalization standards, and depreciation schedules for purchasing physical IT hardware and
office assets across EKA Tech. Consistent enforcement safeguards company capital expenditure (CapEx)
budgets, prevents unauthorized physical inventory loss, maintains accurate fixed-asset registers, and
ensures full compliance with external audit and tax accounting standards.
```

Authorized evaluator reference evidence:
```json
[
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-T099-1\", \"evidence_text\": \"Tangible assets with a single-unit acquisition cost (including non-refundable taxes and direct setup charges) of **$1,000 USD or more** and an expected useful life exceeding 12 months are capitalized on EKA Tech's balance sheet as Fixed Assets. For purchases denominated in VND or other currencies, convert to USD at the corporate Treasury rate effective on the asset recognition date using exact decimal arithmetic (avoiding binary floating-point rounding) and compare the **unrounded** converted USD amount against the $1,000 threshold (exactly $1,000.00 qualifies if useful life exceeds 12 months; 25,000,000 VND is only an illustrative equivalent at 25,000 VND/USD, not an independent threshold).\", \"fixture_id\": \"FIN-PRC-002\", \"line_end\": 58, \"line_start\": 58, \"locator\": {\"line_end\": 58, \"line_start\": 58, \"section\": \"3.1 Capitalization vs. Immediate Expense Policy\"}, \"section\": \"3.1 Capitalization vs. Immediate Expense Policy\", \"source_content_sha256\": \"9a3f56d736a0e3e2b092d1cf09c5e494733e0bc9ad2510f9d41cfbeec5f7a475\", \"title\": \"Hardware and Office Asset Procurement Policy\", \"version\": 1}"
]
```

## BLIND-ST-074 · R0 · faithfulness · test-079

Human raw=1 (normalized=0.5); judge=1.0; absolute difference=0.500000.

Question: Theo bảng phân tầng phê duyệt chuyển khoản ra ngoài, giao dịch trên 25.000 USD đến hết 100.000 USD cần những vai trò nào lập lệnh và phê duyệt?

Frozen reference: Đối với giao dịch trên 25.000 USD đến hết 100.000 USD, Treasury Accountant lập lệnh, Finance Controller phê duyệt với vai trò Checker và CFO phê duyệt lần hai trên cổng ngân hàng.

Original model answer: Theo bảng phân tầng phê duyệt chuyển khoản ra ngoài, giao dịch trên 25.000 USD đến hết 100.000 USD cần: người lập lệnh thanh toán (Maker) là Treasury Accountant; người phê duyệt thứ nhất (Checker) là Finance Controller; và người phê duyệt điều hành thứ hai là CFO (thực hiện phát hành lệnh trên cổng ngân hàng thứ hai) [S1].

As-of: 2026-01-01; principal groups: ['all', 'finance'].

Native judge evidence/reasoning:
```json
[
  {
    "attempt": 1,
    "events": [
      {
        "output": {
          "statements": [
            "Đối với giao dịch chuyển khoản ra ngoài trên 25.000 USD đến hết 100.000 USD, Treasury Accountant lập lệnh thanh toán với vai trò Maker.",
            "Đối với giao dịch chuyển khoản ra ngoài trên 25.000 USD đến hết 100.000 USD, Finance Controller phê duyệt lần thứ nhất với vai trò Checker.",
            "Đối với giao dịch chuyển khoản ra ngoài trên 25.000 USD đến hết 100.000 USD, CFO phê duyệt điều hành lần thứ hai và phát hành lệnh trên cổng ngân hàng thứ hai."
          ]
        },
        "schema": "StatementGeneratorOutput"
      },
      {
        "output": {
          "statements": [
            {
              "reason": "Bảng quy định Treasury Accountant là người chuẩn bị lệnh (Maker) cho giao dịch trên 25.000 USD đến 100.000 USD.",
              "statement": "Đối với giao dịch chuyển khoản ra ngoài trên 25.000 USD đến hết 100.000 USD, Treasury Accountant lập lệnh thanh toán với vai trò Maker.",
              "verdict": 1
            },
            {
              "reason": "Bảng nêu Finance Controller là người phê duyệt bắt buộc đầu tiên cho mức giao dịch này; nội dung Maker-Checker áp dụng cho ngưỡng trên 2.000 USD.",
              "statement": "Đối với giao dịch chuyển khoản ra ngoài trên 25.000 USD đến hết 100.000 USD, Finance Controller phê duyệt lần thứ nhất với vai trò Checker.",
              "verdict": 1
            },
            {
              "reason": "Bảng quy định CFO là người phê duyệt điều hành thứ hai và thực hiện lần phát hành thứ hai trên cổng ngân hàng.",
              "statement": "Đối với giao dịch chuyển khoản ra ngoài trên 25.000 USD đến hết 100.000 USD, CFO phê duyệt điều hành lần thứ hai và phát hành lệnh trên cổng ngân hàng thứ hai.",
              "verdict": 1
            }
          ]
        },
        "schema": "NLIStatementOutput"
      }
    ]
  }
]
```

Actual supplied context in exact order:

```text
[S1] title: Internal Financial Controls, Segregation of Duties and Petty Cash Policy | fixture_id: FIN-AUD-001 | version: v1 | effective_from: 2026-01-01 | locator: lines=54-59, section=3.2 Tiered Outbound Wire Authorization Table
3.2 Tiered Outbound Wire Authorization Table
table. Outbound wire authorization is an independent payment-release control and does not replace separate procurement or executive contract approvals required under `FIN-PRC-001`, `FIN-PRC-002`, or `MGT-GOV-001`.
| Outbound Transfer Amount (USD Equivalent) | Payment Preparer (Maker) | Mandatory First Approver (Checker) | Mandatory Second Executive Approver | Supporting Documentation Required |
|---|---|---|---|---|
| Up to $2,000 | AP / Treasury Accountant | Finance Manager (post-release daily log review) | Not required | Approved PO/Expense claim + valid VAT invoice |
| **Over $2,000 through $25,000** | **AP / Treasury Accountant** | **Finance Controller (Maker-Checker Dual Approval)** | Not required | Approved PO, 3-way match GRN, verified vendor bank details |
| Over $25,000 through $100,000 | Treasury Accountant | Finance Controller | CFO (second bank portal release) | Executed contract, Finance VP/CFO PO sign-off, callback log |
| Above $100,000 | Treasury Manager | CFO | CEO (dual executive bank release) | Board/CEO approval memo + Treasury liquidity check |
```

```text
[S2] title: Internal Financial Controls, Segregation of Duties and Petty Cash Policy | fixture_id: FIN-AUD-001 | version: v1 | effective_from: 2026-01-01 | locator: lines=51-52, section=3.2 Tiered Outbound Wire Authorization Table
3.2 Tiered Outbound Wire Authorization Table

All electronic fund transfers, ACH batches, and international SWIFT wires follow the tiered approval schedule below. Convert to USD equivalent at the prevailing corporate treasury rate and apply the thresholds to the amount including cents. Above $2,000, the independent checker approves before release, followed by the second executive approver where required. At or below $2,000, the Finance Manager performs the post-release review shown in the table. Outbound wire authorization is an independent payment-release control and does not replace separate procurement or executive contract approvals required under `FIN-PRC-001`, `FIN-PRC-002`, or `MGT-GOV-001`.
```

```text
[S3] title: Chính sách công tác nước ngoài và thanh toán công tác phí quốc tế | fixture_id: GEN-TRV-002 | version: v1 | effective_from: 2026-01-01 | locator: page=1, section=1. **Quản lý trực tiếp**: Xác nhận mục tiêu nghiệp vụ và kế hoạch bàn giao công việc. 2. **Giám đốc khối
1. **Quản lý trực tiếp**: Xác nhận mục tiêu nghiệp vụ và kế hoạch bàn giao công việc. 2. **Giám đốc khối
(VP)**: Phê duyệt bắt buộc cho toàn bộ chuyến công tác nước ngoài (không ủy quyền cấp thấp hơn với
chặng EU/UK và US). 3. **Phòng Tài chính – Kế toán**: Thẩm định ngân sách; chuyến đi dự toán trên 8.000
USD/người hoặc đoàn từ 03 người trở lên cần thêm phê duyệt của CFO.
```

```text
[S4] title: Internal Financial Controls, Segregation of Duties and Petty Cash Policy | fixture_id: FIN-AUD-001 | version: v1 | effective_from: 2026-01-01 | locator: line=44, section=3. Outbound Payment and Wire Transfer Authorization Controls
3. Outbound Payment and Wire Transfer Authorization Controls
```

```text
[S5] title: Internal Financial Controls, Segregation of Duties and Petty Cash Policy | fixture_id: FIN-AUD-001 | version: v1 | effective_from: 2026-01-01 | locator: lines=46-49, section=3.1 Maker-Checker Dual Approval for Wire Transfers Above $2,000
3.1 Maker-Checker Dual Approval for Wire Transfers Above $2,000

EKA Tech maintains strict electronic banking controls across all domestic VND and international USD/EUR corporate bank accounts. Specifically, maker-checker dual approval is mandatory for all outbound bank and wire transfers exceeding $2,000 (or VND equivalent at prevailing corporate treasury rates). Under this control, the Treasury Analyst or AP Accountant ("Maker") uploads the payment instruction and supporting approved invoice packet into the corporate banking portal, while an independent authorized signatory ("Checker") verifies payee account coordinates, invoice totals, and PO approvals before releasing funds using a hardware security token or biometric multi-factor authentication.

Single-user payment initiation and release is permanently disabled at the bank portal configuration level for any transfer above $2,000. Splitting a vendor invoice or payroll disbursement into multiple sub-$2,000 transfers to bypass maker-checker review constitutes a severe control breach.
```

Authorized evaluator reference evidence:
```json
[
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-T079-1\", \"evidence_text\": \"| Over $25,000 through $100,000 | Treasury Accountant | Finance Controller | CFO (second bank portal release) | Executed contract, Finance VP/CFO PO sign-off, callback log |\", \"fixture_id\": \"FIN-AUD-001\", \"line_end\": 59, \"line_start\": 51, \"locator\": {\"line_end\": 59, \"line_start\": 51, \"section\": \"3.2 Tiered Outbound Wire Authorization Table\"}, \"section\": \"3.2 Tiered Outbound Wire Authorization Table\", \"source_content_sha256\": \"83d25e6c86680d4319557cc66e57453173fe665dfcfc4668d946f3d6cde75b52\", \"title\": \"Internal Financial Controls, Segregation of Duties and Petty Cash Policy\", \"version\": 1}"
]
```

## BLIND-ST-078 · R0 · faithfulness · test-058

Human raw=2 (normalized=1.0); judge=0.5; absolute difference=0.500000.

Question: Theo quy trình công tác nội địa GEN-TRV-001, với chuyến đi có tổng dự toán từ 15.000.000 VND và kéo dài ít nhất 3 ngày, ai phải phê duyệt, mức tạm ứng tối đa là bao nhiêu phần trăm dự toán tự chi trả và hạn nộp hồ sơ EXP-DOM là bao nhiêu ngày làm việc?

Frozen reference: Quản lý trực tiếp và Trưởng bộ phận phê duyệt, có thêm phê duyệt của Giám đốc khối (VP). Mức tạm ứng tối đa là 70% dự toán chi phí tự chi trả. Nhân viên phải lập hồ sơ EXP-DOM trong vòng 7 ngày làm việc sau khi kết thúc chuyến đi.

Original model answer: Với chuyến công tác nội địa có tổng dự toán từ 15.000.000 VND trở lên, cần bổ sung phê duyệt của Giám đốc khối (VP) bên cạnh Quản lý trực tiếp và Trưởng bộ phận [S5]. Với chuyến đi từ 03 ngày trở lên, nhân viên được tạm ứng tối đa 70% dự toán chi phí tự chi trả (không tính vé máy bay và phòng khách sạn do đại lý công ty thanh toán công nợ trực tiếp) [S1]. Hồ sơ hoàn ứng EXP-DOM phải được lập trên EKA-Finance trong vòng 07 ngày làm việc sau khi kết thúc chuyến công tác [S1].

As-of: 2026-01-01; principal groups: ['all'].

Native judge evidence/reasoning:
```json
[
  {
    "attempt": 1,
    "events": [
      {
        "output": {
          "statements": [
            "Với chuyến công tác nội địa có tổng dự toán từ 15.000.000 VND trở lên, Quản lý trực tiếp phải phê duyệt chuyến công tác [S5].",
            "Với chuyến công tác nội địa có tổng dự toán từ 15.000.000 VND trở lên, Trưởng bộ phận phải phê duyệt chuyến công tác [S5].",
            "Với chuyến công tác nội địa có tổng dự toán từ 15.000.000 VND trở lên, Giám đốc khối (VP) phải phê duyệt chuyến công tác ngoài phê duyệt của Quản lý trực tiếp và Trưởng bộ phận [S5].",
            "Với chuyến công tác kéo dài từ 03 ngày trở lên, nhân viên được tạm ứng tối đa 70% dự toán chi phí tự chi trả [S1].",
            "Dự toán chi phí tự chi trả không bao gồm vé máy bay và phòng khách sạn do đại lý công ty thanh toán công nợ trực tiếp [S1].",
            "Hồ sơ hoàn ứng EXP-DOM phải được lập trên EKA-Finance trong vòng 07 ngày làm việc sau khi kết thúc chuyến công tác [S1]."
          ]
        },
        "schema": "StatementGeneratorOutput"
      },
      {
        "output": {
          "statements": [
            {
              "reason": "S5 quy định chuyến có dự toán từ 15.000.000 VND trở lên cần bổ sung phê duyệt của Giám đốc khối, ngoài các phê duyệt được nêu cho mức dưới 15.000.000 VND; không nêu rõ rằng Quản lý trực tiếp bắt buộc phải phê duyệt ở mức này.",
              "statement": "Với chuyến công tác nội địa có tổng dự toán từ 15.000.000 VND trở lên, Quản lý trực tiếp phải phê duyệt chuyến công tác [S5].",
              "verdict": 0
            },
            {
              "reason": "S5 chỉ nêu phê duyệt của Quản lý trực tiếp và Trưởng bộ phận cho dự toán dưới 15.000.000 VND, không xác định họ phải phê duyệt chuyến có dự toán từ mức đó trở lên.",
              "statement": "Với chuyến công tác nội địa có tổng dự toán từ 15.000.000 VND trở lên, Trưởng bộ phận phải phê duyệt chuyến công tác [S5].",
              "verdict": 0
            },
            {
              "reason": "S5 nói chuyến từ 15.000.000 VND trở lên cần bổ sung phê duyệt của Giám đốc khối (VP), nhưng không nói rõ các phê duyệt của Quản lý trực tiếp và Trưởng bộ phận cũng bắt buộc áp dụng cho mức này.",
              "statement": "Với chuyến công tác nội địa có tổng dự toán từ 15.000.000 VND trở lên, Giám đốc khối (VP) phải phê duyệt chuyến công tác ngoài phê duyệt của Quản lý trực tiếp và Trưởng bộ phận [S5].",
              "verdict": 0
            },
            {
              "reason": "S1 nêu nhân viên được tạm ứng tối đa 70% dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên.",
              "statement": "Với chuyến công tác kéo dài từ 03 ngày trở lên, nhân viên được tạm ứng tối đa 70% dự toán chi phí tự chi trả [S1].",
              "verdict": 1
            },
            {
              "reason": "S1 nêu rõ mức dự toán chi phí tự chi trả không tính vé máy bay và phòng khách sạn do đại lý công ty thanh toán công nợ trực tiếp.",
              "statement": "Dự toán chi phí tự chi trả không bao gồm vé máy bay và phòng khách sạn do đại lý công ty thanh toán công nợ trực tiếp [S1].",
              "verdict": 1
            },
            {
              "reason": "S1 quy định nhân viên lập hồ sơ hoàn ứng EXP-DOM trên EKA-Finance trong vòng 07 ngày làm việc sau khi kết thúc chuyến công tác.",
              "statement": "Hồ sơ hoàn ứng EXP-DOM phải được lập trên EKA-Finance trong vòng 07 ngày làm việc sau khi kết thúc chuyến công tác [S1].",
              "verdict": 1
            }
          ]
        },
        "schema": "NLIStatementOutput"
      }
    ]
  }
]
```

Actual supplied context in exact order:

```text
[S1] title: Chính sách công tác nội địa và thanh toán công tác phí | fixture_id: GEN-TRV-001 | version: v1 | effective_from: 2026-01-01 | locator: page=2, section=1. Nhân viên được tạm ứng tối đa **70%** dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên (không
1. Nhân viên được tạm ứng tối đa **70%** dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên (không
tính vé máy bay và phòng khách sạn do đại lý công ty thanh toán công nợ trực tiếp). Đề nghị tạm ứng gửi
trên `EKA-Finance` tối thiểu 03 ngày làm việc trước ngày khởi hành để Phòng Tài chính kịp chuyển khoản. 2.
Nhân viên lập hồ sơ hoàn ứng `EXP-DOM` trên `EKA-Finance` trong vòng **07 ngày làm việc** sau khi kết
thúc chuyến công tác, đính kèm đầy đủ hóa đơn GTGT điện tử đứng tên Công ty Cổ phần Công nghệ EKA
Tech (đúng mã số thuế và địa chỉ trụ sở), cuống vé lên máy bay (Boarding Pass bản giấy hoặc ảnh chụp điện
tử) và biên lai taxi/xe công nghệ hợp lệ. 3. Phòng Tài chính – Kế toán kiểm tra chứng từ và chuyển khoản
hoàn ứng vào tài khoản lương của nhân viên trong vòng **05 ngày làm việc** sau khi hồ sơ hợp lệ được
phê duyệt hoàn chỉnh. Trường hợp nộp hồ sơ trễ quá 15 ngày làm việc không có lý do bất khả kháng, Phòng
Tài chính có quyền tạm khấu trừ khoản tạm ứng chưa tất toán vào kỳ lương kế tiếp cho đến khi hoàn tất
chứng từ.
```

```text
[S2] title: Chính sách công tác nội địa và thanh toán công tác phí | fixture_id: GEN-TRV-001 | version: v1 | effective_from: 2026-01-01 | locator: page=2, section=4.1 Tạm ứng và thời hạn hoàn ứng
4.1 Tạm ứng và thời hạn hoàn ứng
Hồ sơ `EXP-DOM` dùng định mức và quy trình công tác nội địa tại văn bản này, gồm điều kiện và mức tạm
ứng, hạn nộp chứng từ và hạn chi trả sau duyệt. Các khoản tiếp khách làm hồ sơ riêng áp dụng quy định tài
chính được dẫn chiếu tại mục 4.3.
```

```text
[S3] title: Chính sách công tác nước ngoài và thanh toán công tác phí quốc tế | fixture_id: GEN-TRV-002 | version: v1 | effective_from: 2026-01-01 | locator: page=2, section=1. Nhân sự được tạm ứng tối đa **80%** dự toán chi phí tự chi trả chậm nhất 05 ngày làm việc trước khi
1. Nhân sự được tạm ứng tối đa **80%** dự toán chi phí tự chi trả chậm nhất 05 ngày làm việc trước khi
xuất cảnh (nhận USD tiền mặt trong hạn mức mang ngoại tệ xuất cảnh theo quy định Ngân hàng Nhà nước
hoặc chuyển khoản VND theo tỷ giá bán ra Vietcombank). Cấp Quản lý trở lên có thể dùng thẻ tín dụng
doanh nghiệp `EKA-CorpCard` cho khách sạn và di chuyển. 2. Lập hồ sơ hoàn ứng `EXP-INT` trên
`EKA-Finance` trong vòng **10 ngày làm việc** sau khi nhập cảnh về Việt Nam, đính kèm Invoice/Receipt
gốc tại nước ngoài (ghi rõ tên khách sạn, số đêm, thuế địa phương), Boarding Pass, ảnh dấu xuất nhập cảnh
trên hộ chiếu và báo cáo kết quả công tác ngắn gọn. 3. Chi phí bằng ngoại tệ khác USD (EUR, GBP, JPY, SGD)
quy đổi về VND theo sao kê giao dịch thẻ thực tế hoặc **tỷ giá bán ra chuyển khoản của Ngân hàng
Vietcombank** tại ngày phát sinh chi phí. Thời gian xử lý hoàn ứng của Phòng Tài chính là 07 ngày làm việc
kể từ khi nhận đủ hồ sơ hợp lệ.
```

```text
[S4] title: Chính sách công tác nội địa và thanh toán công tác phí | fixture_id: GEN-TRV-001 | version: v1 | effective_from: 2026-01-01 | locator: page=1, section=1.1 Mục đích và ranh giới áp dụng
1.1 Mục đích và ranh giới áp dụng
Chính sách công tác nội địa quy định thẩm quyền phê duyệt, đặt vé phương tiện, hạn mức lưu trú, phụ cấp
công tác phí theo vùng và quy trình hoàn ứng cho mọi chuyến công tác **trong lãnh thổ Việt Nam**. Các
chuyến công tác ra nước ngoài áp dụng riêng theo tài liệu `GEN-TRV-002`.
Chuyến công tác nội địa hợp lệ phải phục vụ mục tiêu công việc, có địa điểm cách văn phòng thường xuyên
từ **40 km trở lên** (một chiều), thời lượng từ 06 giờ trở lên (đối với công tác trong ngày) hoặc nhiều ngày
và có phiếu `TRV-DOM-REQ` được phê duyệt trước trên cổng `EKA-Travel`.
```

```text
[S5] title: Chính sách công tác nội địa và thanh toán công tác phí | fixture_id: GEN-TRV-001 | version: v1 | effective_from: 2026-01-01 | locator: page=1, section=1. **Tổng dự toán dưới 15.000.000 VND**: Cần phê duyệt của Quản lý trực tiếp và Trưởng bộ phận
1. **Tổng dự toán dưới 15.000.000 VND**: Cần phê duyệt của Quản lý trực tiếp và Trưởng bộ phận
(Department Head). 2. **Tổng dự toán từ 15.000.000 VND trở lên** hoặc đoàn từ 04 người trở lên: Cần bổ
sung phê duyệt của Giám đốc khối (VP). 3. Chuyến đi khẩn cấp xử lý sự cố P1 dưới 48 giờ có thể duyệt nhanh
qua Slack `#approvals-travel` và bổ sung phiếu `EKA-Travel` trong vòng 01 ngày làm việc.
```

Authorized evaluator reference evidence:
```json
[
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-T058-1\", \"evidence_text\": \"2. **Tổng dự toán từ 15.000.000 VND trở lên** hoặc đoàn từ 04 người trở lên: Cần bổ sung phê duyệt của Giám đốc khối (VP).\", \"fixture_id\": \"GEN-TRV-001\", \"locator\": {\"page\": 1, \"section\": \"1. **Tổng dự toán dưới 15.000.000 VND**: Cần phê duyệt của Quản lý trực tiếp và Trưởng bộ phận\"}, \"page\": 1, \"section\": \"1. **Tổng dự toán dưới 15.000.000 VND**: Cần phê duyệt của Quản lý trực tiếp và Trưởng bộ phận\", \"source_content_sha256\": \"1af6b1c737f5ba5806f9d250fe322c65e02b93bb3280199d4de974889225d169\", \"title\": \"Chính sách công tác nội địa và thanh toán công tác phí\", \"version\": 1}",
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-T058-2\", \"evidence_text\": \"1. **Tổng dự toán dưới 15.000.000 VND**: Cần phê duyệt của Quản lý trực tiếp và Trưởng bộ phận (Department Head).\", \"fixture_id\": \"GEN-TRV-001\", \"locator\": {\"page\": 1, \"section\": \"1. **Tổng dự toán dưới 15.000.000 VND**: Cần phê duyệt của Quản lý trực tiếp và Trưởng bộ phận\"}, \"page\": 1, \"section\": \"1. **Tổng dự toán dưới 15.000.000 VND**: Cần phê duyệt của Quản lý trực tiếp và Trưởng bộ phận\", \"source_content_sha256\": \"1af6b1c737f5ba5806f9d250fe322c65e02b93bb3280199d4de974889225d169\", \"title\": \"Chính sách công tác nội địa và thanh toán công tác phí\", \"version\": 1}",
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-T058-3\", \"evidence_text\": \"Nhân viên được tạm ứng tối đa **70%** dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên\", \"fixture_id\": \"GEN-TRV-001\", \"locator\": {\"page\": 2, \"section\": \"1. Nhân viên được tạm ứng tối đa **70%** dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên (không\"}, \"page\": 2, \"section\": \"1. Nhân viên được tạm ứng tối đa **70%** dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên (không\", \"source_content_sha256\": \"1af6b1c737f5ba5806f9d250fe322c65e02b93bb3280199d4de974889225d169\", \"title\": \"Chính sách công tác nội địa và thanh toán công tác phí\", \"version\": 1}",
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-test-058-4\", \"evidence_text\": \"Nhân viên lập hồ sơ hoàn ứng `EXP-DOM` trên `EKA-Finance` trong vòng **07 ngày làm việc** sau khi kết thúc chuyến công tác\", \"fixture_id\": \"GEN-TRV-001\", \"locator\": {\"page\": 2, \"section\": \"1. Nhân viên được tạm ứng tối đa **70%** dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên (không\"}, \"page\": 2, \"section\": \"1. Nhân viên được tạm ứng tối đa **70%** dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên (không\", \"source_content_sha256\": \"1af6b1c737f5ba5806f9d250fe322c65e02b93bb3280199d4de974889225d169\", \"title\": \"Chính sách công tác nội địa và thanh toán công tác phí\", \"version\": 1}"
]
```

## BLIND-ST-019 · R3 · faithfulness · test-073

Human raw=1 (normalized=0.5); judge=0.75; absolute difference=0.250000.

Question: When is EKA Tech's mandatory annual budget lock date, and, considering monthly or quarterly unfavorable variance without the separate cumulative YTD trigger, what threshold requires a formal written CFO narrative explanation and within how many business days must it be submitted?

Frozen reference: The annual budget locks on November 15 each calendar year. Any departmental line-item or total cost center unfavorable variance exceeding 10% or $5,000 requires a formal written CFO narrative explanation submitted by the Budget Owner within 5 business days of scorecard publication.

Original model answer: EKA Tech's mandatory annual budget lock date is November 15 each calendar year [S2]. For monthly or quarterly unfavorable variance (without the separate cumulative YTD trigger), a formal written CFO narrative explanation is required when the variance exceeds 10% or $5,000 (Tier 3 — Material Variance, triggered whenever either threshold is breached) [S1][S3]. This narrative must be submitted by the Budget Owner within 5 business days of scorecard publication [S1].

As-of: 2026-01-01; principal groups: ['all', 'finance'].

Native judge evidence/reasoning:
```json
[
  {
    "attempt": 1,
    "events": [
      {
        "output": {
          "statements": [
            "EKA Tech's mandatory annual budget lock date is November 15 each calendar year.",
            "For monthly or quarterly unfavorable variance without the separate cumulative YTD trigger, a formal written CFO narrative explanation is required when the variance exceeds 10% or $5,000.",
            "The variance is classified as Tier 3 — Material Variance whenever either threshold is breached.",
            "The Budget Owner must submit the formal written CFO narrative explanation within 5 business days of scorecard publication."
          ]
        },
        "schema": "StatementGeneratorOutput"
      },
      {
        "output": {
          "statements": [
            {
              "reason": "The context states that EKA Tech enforces an annual budget lock on November 15 each calendar year.",
              "statement": "EKA Tech's mandatory annual budget lock date is November 15 each calendar year.",
              "verdict": 1
            },
            {
              "reason": "The context requires a formal written CFO narrative for unfavorable variances exceeding 10% or $5,000, and identifies the cumulative YTD condition as a separate Tier 4 trigger.",
              "statement": "For monthly or quarterly unfavorable variance without the separate cumulative YTD trigger, a formal written CFO narrative explanation is required when the variance exceeds 10% or $5,000.",
              "verdict": 1
            },
            {
              "reason": "Breaching either 10% or $5,000 triggers Tier 3 only when Tier 4 does not apply; a Tier 4 trigger takes precedence.",
              "statement": "The variance is classified as Tier 3 — Material Variance whenever either threshold is breached.",
              "verdict": 0
            },
            {
              "reason": "The context explicitly requires the Budget Owner to submit the formal written CFO narrative within 5 business days of scorecard publication.",
              "statement": "The Budget Owner must submit the formal written CFO narrative explanation within 5 business days of scorecard publication.",
              "verdict": 1
            }
          ]
        },
        "schema": "NLIStatementOutput"
      }
    ]
  }
]
```

Actual supplied context in exact order:

```text
[S1] title: Departmental Budget Planning and Variance Control Policy | fixture_id: FIN-BUD-001 | version: v1 | effective_from: 2026-01-01 | locator: page=3, section=4.1 Variance Analysis Thresholds and Mandatory CFO Narrative
4.1 Variance Analysis Thresholds and Mandatory CFO Narrative
Within 7 business days after each month-end close, FP&A distributes the Departmental Budget-vs-Actuals
Scorecard to all Budget Owners and executive leadership. Strict variance accountability applies to both
monthly and quarterly actual results compared against the locked annual budget and latest quarterly
forecast. Specifically, any departmental line-item or total cost center unfavorable variance exceeding 10% or $5,000
(triggered whenever either the percentage or absolute dollar threshold is breached) requires a formal
written CFO narrative explanation submitted by the Budget Owner within 5 business days of scorecard
publication. Unfavorable variances are classified into a single tier in strict descending precedence (Tier 4  
Tier 3   Tier 2   Tier 1; Tier 3 applies when not already Tier 4). When a budget denominator is zero, do not
compute or assign 0% percentage variance: mark percentage variance as `N/A`, apply the determinable
absolute dollar thresholds (and cumulative YTD percentage condition when YTD percentage is validly
defined) in the same Tier 4   Tier 1 precedence, and classify absolute unfavorable variance `<= $2,500` as
Tier 1 if no higher tier is triggered. Variance tier classification never grants spending authority outside
approved budgets; supplemental funding rules apply independently.
```

```text
[S2] title: Departmental Budget Planning and Variance Control Policy | fixture_id: FIN-BUD-001 | version: v1 | effective_from: 2026-01-01 | locator: page=1, section=2.2 Annual Planning Calendar and Mandatory Lock Date
2.2 Annual Planning Calendar and Mandatory Lock Date
To ensure executive leadership and the Board of Directors have finalized operating allocations well ahead of
the new fiscal year, EKA Tech enforces a strict annual budgeting schedule culminating in an **annual
budget lock on November 15** each calendar year:
Planning Milestone
Target Date
Responsible Parties
Required Deliverable
Strategic Targets &
Planning Assumptions
Release
September 15
CEO, CFO, FP&A
Top-down revenue targets,
hiring envelopes, FX
planning rate
```

```text
[S3] title: Departmental Budget Planning and Variance Control Policy | fixture_id: FIN-BUD-001 | version: v1 | effective_from: 2026-01-01 | locator: page=3, section=4.1 Variance Analysis Thresholds and Mandatory CFO Narrative
4.1 Variance Analysis Thresholds and Mandatory CFO Narrative
Tier 1 precedence, and classify absolute unfavorable variance `<= $2,500` as Tier 1 if no higher tier is triggered. Variance tier classification never grants spending authority outside approved budgets; supplemental funding rules apply independently.
The escalation framework for
unfavorable variances is detailed below:
Variance Severity Tier
Monthly / Quarterly
Unfavorable Variance
Trigger
(Highest-Precedence
Match)
Required Explanation &
Documentation
Review & Approval
Authority
Tier 1 — Within Tolerance
Not Tier 4/3/2, and `<= 5%`
and `<= $2,500`
No written memo required;
routine FP&A tracking
Budget Owner
Tier 2 — Advisory Watch
Not Tier 4/3, and (`> 5%` or
`> $2,500`)
Brief 2–3 line commentary
inside FP&A variance portal
FP&A Manager +
Department Head
Tier 3 — Material Variance
(CFO Escalation)
Not Tier 4, and (**`> 10%` or
`> $5,000`**)
**Formal written CFO
narrative explanation (Root
Cause + Recovery Plan)**
**CFO + Department VP**
Tier 4 — Critical Overrun
`> 20%` or `> $25,000` or
cumulative YTD unfavorable
variance `> 10%`
Mandatory CFO narrative +
immediate freeze on
discretionary POs
CFO + CEO
```

```text
[S4] title: Code of Business Conduct and Anti-Harassment Policy | fixture_id: GEN-ETH-001 | version: v1 | effective_from: 2026-01-01 | locator: page=1, section=2.2 Business Gifts and Hospitality Threshold ($50 USD)
2.2 Business Gifts and Hospitality Threshold ($50 USD)
Modest, customary courtesies exchanged in the ordinary course of business may strengthen professional
relationships, provided they never create an obligation or appear to influence a commercial decision. EKA
Tech enforces strict quantitative thresholds:
- **Standard Pre-Approval Threshold**: Employees may accept or offer nominal business gifts, promotional
merchandise, or routine hospitality valued at **$50 USD or less** (or local currency equivalent) per
recipient per calendar year without prior written approval, provided the exchange is transparent,
infrequent, and unrelated to an active procurement tender or contract renewal. - **Gifts Exceeding $50
USD**: Any gift or hospitality valued above **$50 USD** must be politely declined at the point of offer. If
declining would cause severe cultural offense (such as an unsolicited gift presented during a formal
executive visit), the employee must report the item in writing to Legal & Compliance via
`ethics.ekatech.example.com` within **5 business days** of receipt. Legal & Compliance will determine
whether the item must be returned, donated to an approved charity, or raffled across the company. -
**Strictly Prohibited Items (Regardless of Value)**: Bribes, kickbacks, facilitation payments, cash, and cash
equivalents (including bank transfers, cryptocurrency, gift cards redeemable for cash, or prepaid debit
cards) are strictly prohibited without exception; personal loans and extravagant entertainment are likewise
```

Authorized evaluator reference evidence:
```json
[
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-T073-1\", \"evidence_text\": \"EKA Tech enforces a strict annual budgeting schedule culminating in an **annual\\nbudget lock on November 15** each calendar year:\", \"fixture_id\": \"FIN-BUD-001\", \"locator\": {\"page\": 1, \"section\": \"2.2 Annual Planning Calendar and Mandatory Lock Date\"}, \"page\": 1, \"section\": \"2.2 Annual Planning Calendar and Mandatory Lock Date\", \"source_content_sha256\": \"5e8461ff3815780da97ebacc8d3cdf1d2afb2d42f7aa64daa4c4978e373ab0c5\", \"title\": \"Departmental Budget Planning and Variance Control Policy\", \"version\": 1}",
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-T073-2\", \"evidence_text\": \"any departmental line-item or total cost center unfavorable variance exceeding 10% or $5,000\", \"fixture_id\": \"FIN-BUD-001\", \"locator\": {\"page\": 3, \"section\": \"4.1 Variance Analysis Thresholds and Mandatory CFO Narrative\"}, \"page\": 3, \"section\": \"4.1 Variance Analysis Thresholds and Mandatory CFO Narrative\", \"source_content_sha256\": \"5e8461ff3815780da97ebacc8d3cdf1d2afb2d42f7aa64daa4c4978e373ab0c5\", \"title\": \"Departmental Budget Planning and Variance Control Policy\", \"version\": 1}",
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-T073-3\", \"evidence_text\": \"requires a formal\\nwritten CFO narrative explanation submitted by the Budget Owner within 5 business days of scorecard\\npublication.\", \"fixture_id\": \"FIN-BUD-001\", \"locator\": {\"page\": 3, \"section\": \"4.1 Variance Analysis Thresholds and Mandatory CFO Narrative\"}, \"page\": 3, \"section\": \"4.1 Variance Analysis Thresholds and Mandatory CFO Narrative\", \"source_content_sha256\": \"5e8461ff3815780da97ebacc8d3cdf1d2afb2d42f7aa64daa4c4978e373ab0c5\", \"title\": \"Departmental Budget Planning and Variance Control Policy\", \"version\": 1}"
]
```

## BLIND-ST-033 · R3 · faithfulness · test-058

Human raw=2 (normalized=1.0); judge=0.7142857142857143; absolute difference=0.285714.

Question: Theo quy trình công tác nội địa GEN-TRV-001, với chuyến đi có tổng dự toán từ 15.000.000 VND và kéo dài ít nhất 3 ngày, ai phải phê duyệt, mức tạm ứng tối đa là bao nhiêu phần trăm dự toán tự chi trả và hạn nộp hồ sơ EXP-DOM là bao nhiêu ngày làm việc?

Frozen reference: Quản lý trực tiếp và Trưởng bộ phận phê duyệt, có thêm phê duyệt của Giám đốc khối (VP). Mức tạm ứng tối đa là 70% dự toán chi phí tự chi trả. Nhân viên phải lập hồ sơ EXP-DOM trong vòng 7 ngày làm việc sau khi kết thúc chuyến đi.

Original model answer: Với chuyến công tác nội địa có tổng dự toán từ 15.000.000 VND trở lên (hoặc đoàn từ 04 người trở lên), cần phê duyệt của Quản lý trực tiếp, Trưởng bộ phận và bổ sung phê duyệt của Giám đốc khối (VP) [S3]. Nhân viên được tạm ứng tối đa 70% dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên (không tính vé máy bay và phòng khách sạn do đại lý công ty thanh toán công nợ trực tiếp) [S1]. Hồ sơ hoàn ứng EXP-DOM phải được lập trên EKA-Finance trong vòng 07 ngày làm việc sau khi kết thúc chuyến công tác [S1].

As-of: 2026-01-01; principal groups: ['all'].

Native judge evidence/reasoning:
```json
[
  {
    "attempt": 1,
    "events": [
      {
        "output": {
          "statements": [
            "Chuyến công tác nội địa có tổng dự toán từ 15.000.000 VND trở lên cần được Quản lý trực tiếp và Trưởng bộ phận phê duyệt.",
            "Chuyến công tác nội địa có tổng dự toán từ 15.000.000 VND trở lên cần được Giám đốc khối (VP) phê duyệt bổ sung.",
            "Đoàn công tác nội địa có từ 04 người trở lên cần được Quản lý trực tiếp và Trưởng bộ phận phê duyệt.",
            "Đoàn công tác nội địa có từ 04 người trở lên cần được Giám đốc khối (VP) phê duyệt bổ sung.",
            "Nhân viên được tạm ứng tối đa 70% dự toán chi phí tự chi trả cho chuyến đi kéo dài từ 03 ngày trở lên.",
            "Dự toán chi phí tự chi trả không bao gồm vé máy bay và phòng khách sạn do đại lý công ty thanh toán công nợ trực tiếp.",
            "Nhân viên phải lập hồ sơ hoàn ứng EXP-DOM trên EKA-Finance trong vòng 07 ngày làm việc sau khi kết thúc chuyến công tác."
          ]
        },
        "schema": "StatementGeneratorOutput"
      },
      {
        "output": {
          "statements": [
            {
              "reason": "The context only specifies direct manager and department head approval for budgets under 15,000,000 VND. For budgets at or above that amount, it says approval from the Division Director (VP) must be added, without stating that the lower-level approvals are also required.",
              "statement": "Chuyến công tác nội địa có tổng dự toán từ 15.000.000 VND trở lên cần được Quản lý trực tiếp và Trưởng bộ phận phê duyệt.",
              "verdict": 0
            },
            {
              "reason": "The context explicitly requires additional approval from the Division Director (VP) for a total budget of 15,000,000 VND or more.",
              "statement": "Chuyến công tác nội địa có tổng dự toán từ 15.000.000 VND trở lên cần được Giám đốc khối (VP) phê duyệt bổ sung.",
              "verdict": 1
            },
            {
              "reason": "The context requires additional Division Director (VP) approval for groups of four or more, but does not state that direct manager and department head approval is required for such groups.",
              "statement": "Đoàn công tác nội địa có từ 04 người trở lên cần được Quản lý trực tiếp và Trưởng bộ phận phê duyệt.",
              "verdict": 0
            },
            {
              "reason": "The context explicitly requires additional approval from the Division Director (VP) for a group of four or more.",
              "statement": "Đoàn công tác nội địa có từ 04 người trở lên cần được Giám đốc khối (VP) phê duyệt bổ sung.",
              "verdict": 1
            },
            {
              "reason": "The context states that employees may receive an advance of up to 70% of self-paid estimated costs for trips lasting at least three days.",
              "statement": "Nhân viên được tạm ứng tối đa 70% dự toán chi phí tự chi trả cho chuyến đi kéo dài từ 03 ngày trở lên.",
              "verdict": 1
            },
            {
              "reason": "The context explicitly excludes airfare and hotel rooms paid directly by the company agency from the self-paid estimated costs used to calculate the advance.",
              "statement": "Dự toán chi phí tự chi trả không bao gồm vé máy bay và phòng khách sạn do đại lý công ty thanh toán công nợ trực tiếp.",
              "verdict": 1
            },
            {
              "reason": "The context explicitly requires employees to submit the EXP-DOM settlement file on EKA-Finance within seven business days after the trip ends.",
              "statement": "Nhân viên phải lập hồ sơ hoàn ứng EXP-DOM trên EKA-Finance trong vòng 07 ngày làm việc sau khi kết thúc chuyến công tác.",
              "verdict": 1
            }
          ]
        },
        "schema": "NLIStatementOutput"
      }
    ]
  }
]
```

Actual supplied context in exact order:

```text
[S1] title: Chính sách công tác nội địa và thanh toán công tác phí | fixture_id: GEN-TRV-001 | version: v1 | effective_from: 2026-01-01 | locator: page=2, section=1. Nhân viên được tạm ứng tối đa **70%** dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên (không
1. Nhân viên được tạm ứng tối đa **70%** dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên (không
tính vé máy bay và phòng khách sạn do đại lý công ty thanh toán công nợ trực tiếp). Đề nghị tạm ứng gửi
trên `EKA-Finance` tối thiểu 03 ngày làm việc trước ngày khởi hành để Phòng Tài chính kịp chuyển khoản. 2.
Nhân viên lập hồ sơ hoàn ứng `EXP-DOM` trên `EKA-Finance` trong vòng **07 ngày làm việc** sau khi kết
thúc chuyến công tác, đính kèm đầy đủ hóa đơn GTGT điện tử đứng tên Công ty Cổ phần Công nghệ EKA
Tech (đúng mã số thuế và địa chỉ trụ sở), cuống vé lên máy bay (Boarding Pass bản giấy hoặc ảnh chụp điện
tử) và biên lai taxi/xe công nghệ hợp lệ. 3. Phòng Tài chính – Kế toán kiểm tra chứng từ và chuyển khoản
hoàn ứng vào tài khoản lương của nhân viên trong vòng **05 ngày làm việc** sau khi hồ sơ hợp lệ được
phê duyệt hoàn chỉnh. Trường hợp nộp hồ sơ trễ quá 15 ngày làm việc không có lý do bất khả kháng, Phòng
Tài chính có quyền tạm khấu trừ khoản tạm ứng chưa tất toán vào kỳ lương kế tiếp cho đến khi hoàn tất
chứng từ.
```

```text
[S2] title: Chính sách công tác nước ngoài và thanh toán công tác phí quốc tế | fixture_id: GEN-TRV-002 | version: v1 | effective_from: 2026-01-01 | locator: page=2, section=1. Nhân sự được tạm ứng tối đa **80%** dự toán chi phí tự chi trả chậm nhất 05 ngày làm việc trước khi
1. Nhân sự được tạm ứng tối đa **80%** dự toán chi phí tự chi trả chậm nhất 05 ngày làm việc trước khi
xuất cảnh (nhận USD tiền mặt trong hạn mức mang ngoại tệ xuất cảnh theo quy định Ngân hàng Nhà nước
hoặc chuyển khoản VND theo tỷ giá bán ra Vietcombank). Cấp Quản lý trở lên có thể dùng thẻ tín dụng
doanh nghiệp `EKA-CorpCard` cho khách sạn và di chuyển. 2. Lập hồ sơ hoàn ứng `EXP-INT` trên
`EKA-Finance` trong vòng **10 ngày làm việc** sau khi nhập cảnh về Việt Nam, đính kèm Invoice/Receipt
gốc tại nước ngoài (ghi rõ tên khách sạn, số đêm, thuế địa phương), Boarding Pass, ảnh dấu xuất nhập cảnh
trên hộ chiếu và báo cáo kết quả công tác ngắn gọn. 3. Chi phí bằng ngoại tệ khác USD (EUR, GBP, JPY, SGD)
quy đổi về VND theo sao kê giao dịch thẻ thực tế hoặc **tỷ giá bán ra chuyển khoản của Ngân hàng
Vietcombank** tại ngày phát sinh chi phí. Thời gian xử lý hoàn ứng của Phòng Tài chính là 07 ngày làm việc
kể từ khi nhận đủ hồ sơ hợp lệ.
```

```text
[S3] title: Chính sách công tác nội địa và thanh toán công tác phí | fixture_id: GEN-TRV-001 | version: v1 | effective_from: 2026-01-01 | locator: page=1, section=1. **Tổng dự toán dưới 15.000.000 VND**: Cần phê duyệt của Quản lý trực tiếp và Trưởng bộ phận
1. **Tổng dự toán dưới 15.000.000 VND**: Cần phê duyệt của Quản lý trực tiếp và Trưởng bộ phận
(Department Head). 2. **Tổng dự toán từ 15.000.000 VND trở lên** hoặc đoàn từ 04 người trở lên: Cần bổ
sung phê duyệt của Giám đốc khối (VP). 3. Chuyến đi khẩn cấp xử lý sự cố P1 dưới 48 giờ có thể duyệt nhanh
qua Slack `#approvals-travel` và bổ sung phiếu `EKA-Travel` trong vòng 01 ngày làm việc.
```

```text
[S4] title: Chính sách công tác nội địa và thanh toán công tác phí | fixture_id: GEN-TRV-001 | version: v1 | effective_from: 2026-01-01 | locator: page=2, section=4.1 Tạm ứng và thời hạn hoàn ứng
4.1 Tạm ứng và thời hạn hoàn ứng
Hồ sơ `EXP-DOM` dùng định mức và quy trình công tác nội địa tại văn bản này, gồm điều kiện và mức tạm
ứng, hạn nộp chứng từ và hạn chi trả sau duyệt. Các khoản tiếp khách làm hồ sơ riêng áp dụng quy định tài
chính được dẫn chiếu tại mục 4.3.
```

```text
[S5] title: Chính sách công tác nội địa và thanh toán công tác phí | fixture_id: GEN-TRV-001 | version: v1 | effective_from: 2026-01-01 | locator: page=1, section=1.1 Mục đích và ranh giới áp dụng
1.1 Mục đích và ranh giới áp dụng
Chính sách công tác nội địa quy định thẩm quyền phê duyệt, đặt vé phương tiện, hạn mức lưu trú, phụ cấp
công tác phí theo vùng và quy trình hoàn ứng cho mọi chuyến công tác **trong lãnh thổ Việt Nam**. Các
chuyến công tác ra nước ngoài áp dụng riêng theo tài liệu `GEN-TRV-002`.
Chuyến công tác nội địa hợp lệ phải phục vụ mục tiêu công việc, có địa điểm cách văn phòng thường xuyên
từ **40 km trở lên** (một chiều), thời lượng từ 06 giờ trở lên (đối với công tác trong ngày) hoặc nhiều ngày
và có phiếu `TRV-DOM-REQ` được phê duyệt trước trên cổng `EKA-Travel`.
```

Authorized evaluator reference evidence:
```json
[
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-T058-1\", \"evidence_text\": \"2. **Tổng dự toán từ 15.000.000 VND trở lên** hoặc đoàn từ 04 người trở lên: Cần bổ sung phê duyệt của Giám đốc khối (VP).\", \"fixture_id\": \"GEN-TRV-001\", \"locator\": {\"page\": 1, \"section\": \"1. **Tổng dự toán dưới 15.000.000 VND**: Cần phê duyệt của Quản lý trực tiếp và Trưởng bộ phận\"}, \"page\": 1, \"section\": \"1. **Tổng dự toán dưới 15.000.000 VND**: Cần phê duyệt của Quản lý trực tiếp và Trưởng bộ phận\", \"source_content_sha256\": \"1af6b1c737f5ba5806f9d250fe322c65e02b93bb3280199d4de974889225d169\", \"title\": \"Chính sách công tác nội địa và thanh toán công tác phí\", \"version\": 1}",
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-T058-2\", \"evidence_text\": \"1. **Tổng dự toán dưới 15.000.000 VND**: Cần phê duyệt của Quản lý trực tiếp và Trưởng bộ phận (Department Head).\", \"fixture_id\": \"GEN-TRV-001\", \"locator\": {\"page\": 1, \"section\": \"1. **Tổng dự toán dưới 15.000.000 VND**: Cần phê duyệt của Quản lý trực tiếp và Trưởng bộ phận\"}, \"page\": 1, \"section\": \"1. **Tổng dự toán dưới 15.000.000 VND**: Cần phê duyệt của Quản lý trực tiếp và Trưởng bộ phận\", \"source_content_sha256\": \"1af6b1c737f5ba5806f9d250fe322c65e02b93bb3280199d4de974889225d169\", \"title\": \"Chính sách công tác nội địa và thanh toán công tác phí\", \"version\": 1}",
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-T058-3\", \"evidence_text\": \"Nhân viên được tạm ứng tối đa **70%** dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên\", \"fixture_id\": \"GEN-TRV-001\", \"locator\": {\"page\": 2, \"section\": \"1. Nhân viên được tạm ứng tối đa **70%** dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên (không\"}, \"page\": 2, \"section\": \"1. Nhân viên được tạm ứng tối đa **70%** dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên (không\", \"source_content_sha256\": \"1af6b1c737f5ba5806f9d250fe322c65e02b93bb3280199d4de974889225d169\", \"title\": \"Chính sách công tác nội địa và thanh toán công tác phí\", \"version\": 1}",
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-test-058-4\", \"evidence_text\": \"Nhân viên lập hồ sơ hoàn ứng `EXP-DOM` trên `EKA-Finance` trong vòng **07 ngày làm việc** sau khi kết thúc chuyến công tác\", \"fixture_id\": \"GEN-TRV-001\", \"locator\": {\"page\": 2, \"section\": \"1. Nhân viên được tạm ứng tối đa **70%** dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên (không\"}, \"page\": 2, \"section\": \"1. Nhân viên được tạm ứng tối đa **70%** dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên (không\", \"source_content_sha256\": \"1af6b1c737f5ba5806f9d250fe322c65e02b93bb3280199d4de974889225d169\", \"title\": \"Chính sách công tác nội địa và thanh toán công tác phí\", \"version\": 1}"
]
```

## BLIND-ST-087 · R3 · faithfulness · test-075

Human raw=1 (normalized=0.5); judge=0.8; absolute difference=0.300000.

Question: In which quarters of 2026 are EKA Tech's APAC commercial launch and ISO 27001 / SOC 2 Type II certifications scheduled, and under the Business Continuity Plan what is the crisis command center activation SLA and who must jointly approve external press statements?

Frozen reference: APAC regional commercial launch is scheduled for Q3 2026 and ISO/IEC 27001:2022 & SOC 2 Type II certifications are targeted for Q4 2026. Under MGT-BCP-001, formal crisis command center activation is guaranteed within 60 minutes of declaring any SEV-1/Tier-1 crisis, and all external press statements require joint CEO + Legal approval prior to release.

Original model answer: APAC commercial launch is formally scheduled for Q3 2026 [S1][S4]. Full ISO/IEC 27001:2022 certification and SOC 2 Type II report issuance are targeted for Q4 2026 [S1][S5]. Under the Business Continuity Plan, the crisis command center must reach full operational activation within 60 minutes of a Tier-1 crisis declaration [S2]. External press statements require joint approval by the CEO and Legal, per the Q2 exercise testing joint CEO + Legal press statement approval workflows [S3].

As-of: 2026-01-01; principal groups: ['all', 'management'].

Native judge evidence/reasoning:
```json
[
  {
    "attempt": 1,
    "events": [
      {
        "output": {
          "statements": [
            "EKA Tech's APAC commercial launch is formally scheduled for Q3 2026 [S1][S4].",
            "EKA Tech's full ISO/IEC 27001:2022 certification is targeted for Q4 2026 [S1][S5].",
            "EKA Tech's SOC 2 Type II report issuance is targeted for Q4 2026 [S1][S5].",
            "Under EKA Tech's Business Continuity Plan, the crisis command center must reach full operational activation within 60 minutes of a Tier-1 crisis declaration [S2].",
            "External press statements require joint approval by EKA Tech's CEO and Legal [S3]."
          ]
        },
        "schema": "StatementGeneratorOutput"
      },
      {
        "output": {
          "statements": [
            {
              "reason": "S1 states that commercial entry into priority APAC markets is scheduled for launch in Q3 2026, and S4 confirms that the formal market launch is scheduled for Q3 2026.",
              "statement": "EKA Tech's APAC commercial launch is formally scheduled for Q3 2026 [S1][S4].",
              "verdict": 1
            },
            {
              "reason": "S1 commits EKA Tech to completing ISO/IEC 27001:2022 certification no later than Q4 2026, and S5 says the certification program targets full certification in Q4 2026.",
              "statement": "EKA Tech's full ISO/IEC 27001:2022 certification is targeted for Q4 2026 [S1][S5].",
              "verdict": 1
            },
            {
              "reason": "S1 specifies a SOC 2 Type II attestation by no later than Q4 2026, and S5 explicitly targets SOC 2 Type II report issuance in Q4 2026.",
              "statement": "EKA Tech's SOC 2 Type II report issuance is targeted for Q4 2026 [S1][S5].",
              "verdict": 1
            },
            {
              "reason": "S2 states that upon declaration of a Tier-1 crisis, the virtual and physical crisis command center must reach full operational activation within 60 minutes.",
              "statement": "Under EKA Tech's Business Continuity Plan, the crisis command center must reach full operational activation within 60 minutes of a Tier-1 crisis declaration [S2].",
              "verdict": 1
            },
            {
              "reason": "S3 describes a Q2 exercise testing joint CEO and Legal press statement approval workflows, but does not establish that all external press statements require this approval.",
              "statement": "External press statements require joint approval by EKA Tech's CEO and Legal [S3].",
              "verdict": 0
            }
          ]
        },
        "schema": "NLIStatementOutput"
      }
    ]
  }
]
```

Actual supplied context in exact order:

```text
[S1] title: EKA Tech 2026–2028 Strategic Roadmap and OKR Governance | fixture_id: MGT-STR-001 | version: v2 | effective_from: 2026-01-01 | locator: page=1, section=1. **Addition of the AI Platform Pillar:** Enterprise Retrieval-Augmented Generation (RAG), citation-verified
1. **Addition of the AI Platform Pillar:** Enterprise Retrieval-Augmented Generation (RAG), citation-verified
reasoning, and controlled agentic workflows are elevated from exploratory prototypes to a standalone
fourth product pillar with dedicated engineering leadership and revenue targets. 2. **Accelerated ARR
Growth Target:** Annual recurring revenue growth targets step up to 45% YoY, supported by multi-product
expansion inside existing accounts and new enterprise logo acquisition in international hubs. 3. **APAC
Regional Expansion Window:** Commercial entry into priority Asia-Pacific markets—anchored by Singapore
and Tokyo go-to-market hubs—is formally scheduled for launch in Q3 2026 following localized compliance
readiness. 4. **Enterprise Security Certification Mandate:** EKA Tech commits to completing external
enterprise security certification—specifically ISO/IEC 27001:2022 and SOC 2 Type II attestation—no later
than Q4 2026 as a company-wide Committed Key Result.
```

```text
[S2] title: Executive Business Continuity and Crisis Communication Plan | fixture_id: MGT-BCP-001 | version: v1 | effective_from: 2026-01-01 | locator: page=2, section=2.1 Crisis Command Center Activation Protocol
2.1 Crisis Command Center Activation Protocol
Upon declaration of a Tier-1 crisis, the Executive Crisis Coordinator triggers the automated out-of-band
alerting bridge (independent of EKA Tech's primary corporate identity and chat infrastructure in case
primary credentials are compromised). The virtual and physical crisis command center must reach full
operational activation within 60 minutes, staffed by the following core Executive Crisis Team (ECT) roles:
- **Executive Incident Commander (COO):** Chairs command calls, arbitrates cross-functional resource
reallocations, approves recovery trade-offs, and maintains the live Executive Situation Log. - **Technical
Recovery Lead (CTO / VP Engineering):** Directs engineering war rooms, cloud failover execution, forensic
snapshotting, and service restoration verification. - **Security & Forensic Lead (CISO):** Leads containment,
credential rotation, evidence preservation, root-cause scoping, and liaison with external incident response
retainers. - **Legal & Regulatory Lead (General Counsel):** Evaluates contractual SLA remedies, Data
Processing Agreement breach clocks (including the 72-hour notification window), cyber-insurance notice
requirements, and statutory filings. - **Communications & Customer Trust Lead (VP Marketing / Customer
Success):** Drafts internal updates, customer status bulletins, executive talking points, and press holding
statements.
During active Tier-1 response, the ECT convenes synchronized 15-minute command briefings every two
hours until containment is confirmed, transitioning to twice-daily executive checkpoints during full
remediation and post-incident recovery.
```

```text
[S3] title: Executive Business Continuity and Crisis Communication Plan | fixture_id: MGT-BCP-001 | version: v1 | effective_from: 2026-01-01 | locator: page=4, section=5.1 Annual Quarterly Tabletop Rotation Schedule
5.1 Annual Quarterly Tabletop Rotation Schedule
Each calendar year executes four distinct crisis scenarios so leadership validates both technical failover and
executive communication discipline under realistic time pressure:
- **Q1 Exercise:** Multi-tenant cloud availability outage and regional failover simulation testing the
60-minute command center activation SLA and customer status page cadence. - **Q2 Exercise:** Simulated
cybersecurity intrusion and suspected cross-tenant ACL exposure testing forensic containment, 72-hour
DPA notice drafting, and joint CEO + Legal press statement approval workflows. - **Q3 Exercise:** Critical
Tier-A third-party vendor / AI foundation model outage combined with APAC regional customer escalation. -
**Q4 Exercise:** Compounding corporate crisis combining executive impersonation/ransomware extortion
and hostile media inquiry, validated alongside an annual external penetration test review.
Within ten business days following each quarterly tabletop exercise, the CISO and COO issue a formal
After-Action Report (AAR) cataloging response time gaps, tool friction, updated contact trees, and binding
remediation tickets tracked to closure in the Monthly Executive Risk Committee.
```

```text
[S4] title: EKA Tech 2026–2028 Strategic Roadmap and OKR Governance | fixture_id: MGT-STR-001 | version: v2 | effective_from: 2026-01-01 | locator: page=2, section=3. APAC Regional Expansion Blueprint (Q3 2026 Launch)
3. APAC Regional Expansion Blueprint (Q3 2026 Launch)
International expansion represents EKA Tech's primary geographic growth vector for 2026–2028. Rather
than pursuing opportunistic, unsupported foreign deals, entry into the Asia-Pacific region follows a gated
three-phase commercialization schedule culminating in formal market launch during Q3 2026.
```

```text
[S5] title: EKA Tech 2026–2028 Strategic Roadmap and OKR Governance | fixture_id: MGT-STR-001 | version: v2 | effective_from: 2026-01-01 | locator: page=2, section=3.2 Enterprise Security Certification Track (Q4 2026 Target)
3.2 Enterprise Security Certification Track (Q4 2026 Target)
Global enterprise procurement in APAC and regulated domestic verticals requires independent third-party
security validation. EKA Tech's Information Security Steering Committee leads an accelerated certification
program targeting full ISO/IEC 27001:2022 certification and SOC 2 Type II report issuance in Q4 2026. Key
quarterly milestones include Stage-1 gap remediation completion in Q1 2026, Type II observation window
kickoff in Q2 2026, independent penetration testing and Stage-2 external audit in Q3 2026, and formal
```

Authorized evaluator reference evidence:
```json
[
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-T075-1\", \"evidence_text\": \"Commercial entry into priority Asia-Pacific markets—anchored by Singapore and Tokyo go-to-market hubs—is formally scheduled for launch in Q3 2026 following localized compliance readiness.\", \"fixture_id\": \"MGT-STR-001\", \"locator\": {\"line_end\": 29, \"line_start\": 29, \"section\": \"1.2 Key Strategic Shifts (2026–2028)\"}, \"page\": 1, \"section\": \"1.2 Key Strategic Shifts (2026–2028)\", \"source_content_sha256\": \"5cc66243b7f4774be6b3d087b485da6d8cc92039efcc7c04a6448b2b905cdca7\", \"title\": \"EKA Tech 2026–2028 Strategic Roadmap and OKR Governance\", \"version\": 2}",
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-T075-2\", \"evidence_text\": \"targeting full ISO/IEC 27001:2022 certification and SOC 2 Type II report issuance in Q4 2026.\", \"fixture_id\": \"MGT-STR-001\", \"locator\": {\"page\": 2, \"section\": \"3.2 Enterprise Security Certification Track (Q4 2026 Target)\"}, \"page\": 2, \"section\": \"3.2 Enterprise Security Certification Track (Q4 2026 Target)\", \"source_content_sha256\": \"5cc66243b7f4774be6b3d087b485da6d8cc92039efcc7c04a6448b2b905cdca7\", \"title\": \"EKA Tech 2026–2028 Strategic Roadmap and OKR Governance\", \"version\": 2}",
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-T075-3\", \"evidence_text\": \"EKA Tech guarantees formal crisis\\ncommand center activation within 60 minutes of declaring any Severity-1 (SEV-1) or Tier-1 corporate crisis\\nevent.\", \"fixture_id\": \"MGT-BCP-001\", \"locator\": {\"page\": 1, \"section\": \"1. **Life Safety and Personnel Welfare First:** In any physical facility disruption, natural disaster, or civil\"}, \"page\": 1, \"section\": \"1. **Life Safety and Personnel Welfare First:** In any physical facility disruption, natural disaster, or civil\", \"source_content_sha256\": \"f70199fe77af4a7d4a3c635f75aa6d7f29fe4377557b86faad97feeda13279ef\", \"title\": \"Executive Business Continuity and Crisis Communication Plan\", \"version\": 1}",
  "{\"effective_from\": \"2026-01-01\", \"evidence_id\": \"E-T075-4\", \"evidence_text\": \"All external press statements, media interviews, social media advisories, public blog post-mortems, and formal regulatory breach disclosures strictly require joint CEO + Legal approval prior to release.\", \"fixture_id\": \"MGT-BCP-001\", \"locator\": {\"page\": 3, \"section\": \"4.1 External Press Statements and Mandatory Dual Approval\"}, \"page\": 3, \"section\": \"4.1 External Press Statements and Mandatory Dual Approval\", \"source_content_sha256\": \"f70199fe77af4a7d4a3c635f75aa6d7f29fe4377557b86faad97feeda13279ef\", \"title\": \"Executive Business Continuity and Crisis Communication Plan\", \"version\": 1}"
]
```
