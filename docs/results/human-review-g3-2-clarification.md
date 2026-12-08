# G3.2 · Làm rõ tài trợ trên 800 đến 1.500 USD

Ngày 2026-12-08. Đây là giải thích điều khoản hiện hành để duyệt nghiệp vụ. Không ghi Human Review. Người dùng đã xác nhận làm rõ biên số tiền, đã sửa đúng một ô tier trong HR-TRN, không đổi SPEC. Chờ rebuild tổng hợp.

## Các điều khoản hiện có

| Câu hỏi | Kết quả đọc tài liệu | Nguồn |
| --- | --- | --- |
| Được tài trợ không? | Có thể được phê duyệt theo Extended Departmental Course, không phải quyền tự động được hoàn quá cap standard. Bảng hiện ghi trên 800 đến tối đa 1.500 USD cho một khóa, sau xác nhận làm rõ biên số tiền của người dùng. | HR-TRN §4 |
| Ai duyệt? | Department Head + HR L&D phê duyệt trước. Vẫn phải đáp ứng eligibility §1.2 và quy trình §5.1. | HR-TRN §4, §1.2, §5.1 |
| Đúng 1.500 USD? | Thuộc Extended Departmental Course. Không bond, không hoàn trả theo training bond khi tự nguyện nghỉ. | HR-TRN §4 |
| Khi nào có bond? | Chỉ khi tổng công ty tài trợ một chương trình đơn lẻ vượt 1.500 USD. Khi đó Department Head + HR Director + Finance phê duyệt, cam kết 12 tháng. | HR-TRN §3.1 và §4 |
| Quan hệ với 800 USD/năm? | 800 USD là standard annual self-directed allowance, có prorating. Department-sponsored programs dùng ngân sách L&D riêng. Phải xác định chương trình trước, một line item chỉ ghi một nguồn và hoàn một lần. | HR-TRN §2.1 và §3.1 |

Không tự hiểu khoản 1.500 USD là “800 từ standard + 700 phụ trội”. Nếu được duyệt theo departmental program thì ghi chi phí vào ngân sách của chương trình đó. Không mặc nhiên cộng thành quyền được nhận 2.300 USD/năm. Những khoản khác nhau có thể cần duyệt riêng theo chương trình và ngân sách tương ứng.

§5.1 yêu cầu nộp ít nhất 15 ngày làm việc trước enrollment/exam booking, người duyệt xem xét trong 5 ngày làm việc. Ngoại lệ mua trước rồi xin hoàn sau cần Department Head + HR Director chấp thuận bằng văn bản. Ngoại lệ hồi tố này khác với việc chọn tier Extended Departmental Course, không phải lý do tự bỏ cấp duyệt của tier.

## Biên số tiền lẻ đã được người dùng xác nhận

Trước khi làm rõ, bảng dùng chữ “$801 – $1,500 USD”, còn standard là “up to $800 USD/year”. Khoảng 800,01–800,99 USD khi đó chưa được ghi rõ, nên đã trình lại và nhận xác nhận nghiệp vụ của người dùng trước khi sửa.

Người dùng đã xác nhận diễn đạt tier thành **“More than $800 and up to $1,500 USD (single course)”**, giữ nguyên nguồn ngân sách, cấp duyệt và không bond. Đã sửa duy nhất ô Total Cost Range của Extended Departmental Course. Các khoản 800,01–800,99 USD nay nằm rõ trong tier này. Chưa rebuild hoặc freeze. Đối với 801–1.500 USD và đúng 1.500 USD, tài liệu đã đủ điều khoản, không cần sửa các quy tắc đó.

## Benchmark liên quan

- test-024, test-074: hỏi standard cap, vẫn 800 USD với đầy đủ điều kiện.
- test-094: hỏi High-Value Sponsored Training vượt 1.500 USD. Đúng 1.500 USD không được xếp vào tier này.
- test-mt-08:2: ngưỡng bond phải là “vượt 1.500”, không phải “từ 1.500”.
- test-mt-08:3: yêu cầu bị loại bởi PIP. Nếu bỏ PIP, câu hỏi đã chỉ rõ standard full-year cap nên vẫn 800 USD. Không tự chuyển claim 900 USD sang departmental program khi chưa có phê duyệt chương trình.
- test-150: thiếu chương trình tài trợ, tiếp tục chưa chọn được một cap duy nhất.

## Trích nguyên văn các điều khoản để xác nhận

```markdown
### 2.1 Annual Reimbursement Cap of $800 USD

EKA Tech provides every eligible full-time employee with an annual reimbursement cap of $800 USD per calendar year for pre-approved technical, professional, and HR certifications, exam vouchers, accredited online coursework, and official study materials. Unused balances do not roll over into the following calendar year and cannot be exchanged for cash or transferred to another employee.

When expenses are incurred in Vietnamese Dong (VND) or another local currency, reimbursement is calculated against the $800 USD annual cap using EKA Tech Corporate Treasury's published monthly average exchange rate for the month in which the valid invoice is issued. Employees joining mid-year after completing probation receive a prorated allowance calculated by the remaining full calendar months in that year (for example, an employee completing probation on July 1 receives $400 USD for the remainder of the calendar year).

HR L&D applies this policy first to certification exams, vouchers, and coursework or materials approved through its certification track. General development expenses may instead be approved through the `GEN-BEN-001` benefits budget when HR confirms the applicable program before purchase. Charge each line item to one funding source, apply that program’s cap and service-commitment rules, and reimburse the item once. Department-sponsored programs under Section 3 use their own L&D budget.
```

```markdown
### 3.1 Training Bond Threshold ($1,500 USD) and 12-Month Service Commitment

Beyond the standard $800 USD annual self-directed learning cap, EKA Tech periodically sponsors high-impact external training programs—such as intensive technical bootcamps, specialized AI/security architecture workshops, or executive leadership programs—funded directly from departmental L&D budgets.

Whenever EKA Tech sponsors a **single external course, bootcamp, or certification program whose total company-paid cost exceeds $1,500 USD** (including tuition, mandatory exam bundle fees, and company-paid conference registration), the employee must sign a formal **Training Bond Agreement requiring a 12-month post-completion service commitment** with EKA Tech. The 12-month commitment period starts on the official completion date of the course or the date the final certification exam is taken, whichever occurs later. Multiple smaller courses funded independently within the $800 USD standard annual cap do not trigger a training bond unless bundled into a single sponsored curriculum exceeding $1,500 USD.
```

```markdown
## 4. Governance Matrix: Sponsorship Tiers, Approvals, and Bonds

| Program Tier | Total Cost Range | Pre-Approval Authority | Service Commitment (Bond) | Repayment Rule on Voluntary Exit |
|---|---|---|---|---|
| Standard Annual Cap | Up to $800 USD / year | Direct Manager + HR L&D | None (0 months) | None |
| Extended Departmental Course | More than $800 and up to $1,500 USD (single course) | Department Head + HR L&D | None (0 months) | None |
| High-Value Sponsored Training | **Exceeding $1,500 USD** (single course) | Department Head + HR Director + Finance | **12-month service commitment** post-completion | Linear monthly pro-rata for unserved whole months |
| Mandatory Compliance / Security | Any company-mandated cost | IT Security / HR Compliance | None (company-mandated) | None (exempt from bond) |

---
```

```markdown
### 5.1 Pre-Approval and Claim Submission Deadlines

All external learning requests must be submitted through the **EKA Learning Portal** at least **15 business days prior to enrollment or exam booking**. Retroactive claims for courses or exams purchased without prior written pre-approval are automatically declined unless the Department Head and HR Director grant a documented exception. Approvers review requests within 5 business days based on role relevance, team coverage, and available L&D budget.

Following program completion, employees upload three documents to the EKA Finance Expense Portal within **30 calendar days**: (a) the approved Learning Portal Pre-Approval ID; (b) a valid vendor tax invoice or official electronic receipt naming either EKA Tech Corporation (for direct VAT invoice reimbursement) or the employee (for international card receipts); and (c) the official certificate of completion or passing exam transcript. Approved reimbursements are disbursed alongside the next monthly payroll run without personal income tax withholding where compliant with Vietnamese corporate training expense tax guidelines.
```

Nguồn: [HR-TRN-001](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/hr/HR-TRN-001.md>). content_sha256: `9cfbb53a8eb97dd66e651843c428ab1d26722103ba2ee5be8350ddb7418e175e`.
