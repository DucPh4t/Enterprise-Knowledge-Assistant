# G3 · Hồ sơ duyệt phương án nghiệp vụ

Ngày lập: 2026-12-08 (Asia/Ho_Chi_Minh). Corpus snapshot: `2422a1c23dc3de30732b093f5e0997873aeea11b4d13a7dc747dcaa636ce317e`.

Đây là hồ sơ do agent chuẩn bị để người dùng đọc và đưa ra quyết định. Đồng ý phương án nghiệp vụ chưa phải Human Review accept toàn văn. G1 giữ nguyên phương án đã đồng ý và chờ xác nhận toàn văn. Không có quyết định accept chính thức được ghi trong lượt này. `review_log.jsonl` giữ nguyên, 0 bytes.

Phạm vi kiểm tra là tác động của G2 trên corpus và nhãn/evidence của 50 câu dev, 150 câu test, 20 hội thoại. Đây là đối chiếu tĩnh có mục tiêu, không chạy lại Automated Pre-review, ingestion hoặc retrieval. Không dùng kết quả test để tuning. Mọi đề xuất bên dưới chưa được áp dụng vào corpus, benchmark hoặc SPEC.

Cập nhật 2026-12-08: người dùng đã Accept nghiệp vụ G3.1, G3.3, G3.4; G3.2 đã được người dùng xác nhận làm rõ tier >800 đến ≤1.500 USD, giữ cấp duyệt và không bond. Đã sửa đúng một ô bảng HR-TRN, chờ rebuild tổng hợp. Xem [đối chiếu G3.2](human-review-g3-2-clarification.md). Toàn bộ Human Review chính thức vẫn chờ xác nhận toàn văn/hash. Nội dung đối chiếu ban đầu bên dưới được giữ để truy vết. Mỗi ID dưới đây có thể được chọn accept/revise/reject cho phương án. Quyết định đó chưa đồng nghĩa accept toàn văn hoặc benchmark. Bản trước lấy đúng commit 291b5d3, bản sau lấy workspace hiện tại. Toàn bộ diff, toàn văn và QA hiện tại nằm bên dưới.

## Lưu ý snapshot sau khi xác nhận biên G3.2

Hash corpus ở phần mở đầu là snapshot render/ingest trước khi sửa ô tier HR-TRN. Toàn văn và content_sha256 HR-TRN bên dưới đã cập nhật theo xác nhận mới. Cần rebuild/validation tổng hợp và cập nhật locks trước freeze, chưa dùng lock cũ để chứng nhận nguồn cuối.

## G3.1 · Xác định chương trình cấp ngân sách đào tạo

Trước: GEN-BEN §4.1 cho 10.000.000 VND/năm, yêu cầu chính thức, đủ 12 tháng, rating ≥3. HR-TRN §1.2/§2.1 cho 800 USD/năm, qua thử việc, rating ≥3, không PIP/notice, phù hợp role/IDP. Cả hai cùng bao gồm chứng chỉ, khóa học, sách/hội thảo nên cùng chi phí có thể bị hiểu là áp dụng cả hai.

Sau: luồng chứng chỉ do HR L&D duyệt ưu tiên HR-TRN. Chi phí phát triển chung chưa được HR L&D tài trợ có thể xét GEN-BEN nếu đủ điều kiện. HR xác định chương trình/nguồn trước duyệt/mua. Mỗi line item chỉ dùng một nguồn và hoàn một lần. Department-sponsored programs dùng ngân sách L&D riêng.

Lý do: phân định phạm vi áp dụng và điều kiện, không tự quy đổi 800 USD thành 10 triệu VND, không cộng hai trần hoặc lấy một trần chung cho mọi yêu cầu.

Trạng thái nghiệp vụ: người dùng đã Accept G3.1. Human Review toàn văn còn chờ. Nguồn: GEN-BEN §4.1 mới và HR-TRN §2.1 mới. Benchmark: test-009, test-024, test-055, test-074, test-094, test-150, test-mt-08:1..3.

## G3.2 · Giữ quy trình và cam kết theo đúng chương trình

Trước: GEN-BEN §4.2 nộp trước 10 ngày làm việc, duyệt Quản lý + HR, tài trợ một khóa/chứng chỉ từ 6.000.000 VND phải phục vụ 12 tháng. HR-TRN §5.1 nộp trước 15 ngày làm việc, standard ≤800 USD không bond, chương trình đơn lẻ >1.500 USD mới bond 12 tháng theo §3 và bảng §4.

Sau: không sửa các ngưỡng trên. Điều khoản phân chương trình ở G3.1 xác định áp dụng cap, approval và service commitment của chương trình đã chọn. Không áp ngưỡng 6 triệu của GEN-BEN cho standard HR-TRN ≤800 USD. Không áp trần 800 USD cho chương trình departmental đã được duyệt riêng.

Lý do: khác biệt là hai chương trình tài trợ, cần chọn chương trình trước khi trả lời hoặc duyệt chi. Câu không có chương trình và điều kiện nhân sự thì chưa điền được một cap duy nhất.

Trạng thái nghiệp vụ: G3.2 đã được người dùng xác nhận phạm vi >800 đến ≤1.500 USD, cấp duyệt và không bond. Đã áp dụng ô tier, xem đối chiếu mới. Human Review còn chờ. Benchmark trực tiếp: test-094 và test-mt-08:2..3. test-150 giữ abstain_ambiguous vì chưa chọn nguồn tài trợ. test-mt-08:3 còn cần HR-TRN eligibility để loại PIP, HR-PRF cho thời hạn PIP.

## G3.3 · Nghỉ gia đình khẩn cấp 10 ngày thuộc trần nghỉ không lương 30 ngày

Trước: GEN-BEN §6.1 nêu tối đa 10 ngày/năm, VP duyệt, cho việc gia đình khẩn cấp. HR-LEAVE §2.1 cho nghỉ không lương tối đa 30 ngày làm việc/năm theo tầng phê duyệt. Chưa nói rõ mối liên hệ, có thể hiểu 10 và 30 là hai quyền lợi cộng dồn hoặc hai trần mâu thuẫn.

Sau: 10 ngày làm việc khẩn cấp là tập con trong trần chung 30 ngày làm việc/năm. VP duyệt bổ sung cho phê duyệt theo độ dài. Nghỉ chăm sóc dài ngày không thuộc khẩn cấp áp dụng nghỉ không lương chung. Điều kiện sử dụng hết phép tích lũy khi nghỉ trên 5 ngày vẫn giữ theo HR-LEAVE §2.1. Không phát sinh sabbatical.

Lý do: phân biệt mục đích khẩn cấp và quy trình chung, giữ trần 30 ngày, tránh cộng thành 40 ngày.

Trạng thái nghiệp vụ: người dùng đã Accept G3.3. Human Review toàn văn còn chờ. Ví dụ: nghỉ khẩn cấp 8 ngày cần Quản lý + GĐ Bộ phận + HRBP và VP, 8 ngày được tính trong 30. Yêu cầu nghỉ khẩn cấp 12 ngày không được tự duyệt theo quyền lợi khẩn cấp 10 ngày. Cần HR xác định lý do/phương án phù hợp, không tự gọi phần vượt là khẩn cấp đã hợp lệ.

Benchmark liên quan: test-011, test-052, test-084, test-mt-12:1. GEN-BEN ACL all giờ công bố thêm tổng trần 30 ngày, trước đây ở HR-LEAVE hr/management. Không có negative hiện tại hỏi trần này bằng principal employee_general. Không suy diễn public cap thành quyền đọc toàn bộ HR-LEAVE.

## G3.4 · Đồng bộ bảng phê duyệt 6–15 ngày với phần thân

Trước: thân HR-LEAVE §2.1 yêu cầu Quản lý trực tiếp, GĐ Bộ phận và HRBP, bảng tổng hợp §5 chỉ ghi GĐ Bộ phận cho 6–15 ngày.

Sau: bảng ghi đủ Quản lý + GĐ Bộ phận + HRBP. Các mức ≤5 ngày vẫn Quản lý trực tiếp, 16–30 ngày cần văn bản GĐ Nhân sự + GĐ Khối. Trường hợp gia đình khẩn cấp còn VP duyệt bổ sung theo G3.3.

Trạng thái nghiệp vụ: người dùng đã Accept G3.4. Human Review toàn văn còn chờ.

Lý do: bảng và thân phải cho cùng kết quả. Benchmark ảnh hưởng trực tiếp test-084 được sửa đáp án/evidence cho đủ các bên phê duyệt. Các câu dev-015/dev-031 về nghỉ kết hôn trong cùng file và test-088 về bảo hiểm trong GEN-BEN là ảnh hưởng gián tiếp do source/hash, không thay đổi quyền lợi trong G3.

## Các điểm benchmark cần đọc khi duyệt G3

- test-009/test-055/test-mt-08:1: cap 10 triệu thuộc chương trình GEN-BEN với điều kiện đủ, không phải mọi khoản chứng chỉ trong công ty. Có thể giữ gold ở phạm vi named program, cân nhắc thêm cụm “ngân sách phúc lợi đào tạo chung” vào câu/đáp án để làm rõ. Chưa sửa.
- test-024/test-074: 800 USD là full-year standard allowance của người đủ điều kiện. Nhân viên giữa năm có prorating theo HR-TRN §2.1. Cần đọc gold với phạm vi “standard”, không suy diễn mọi nhân viên mới được đủ 800 USD. Chưa sửa.
- test-mt-08:3: tình huống $900 chứng chỉ với PIP cần từ chối vì PIP. Nếu bỏ PIP, standard full-year cap vẫn $800. Bảng extended departmental $801–1500 là chương trình khác, không tự chuyển một claim sang departmental chỉ vì >800.
- test-150: thiếu chương trình, giữ abstain_ambiguous. dev-050: thiếu loại family event nên không điền được số ngày paid leave. Không đổi nhãn dựa trên việc có tài liệu chứa nhiều con số.
- Không đổi family hay split. Tất cả thay đổi ngữ nghĩa/annotation bổ sung nếu được người dùng yêu cầu phải hiện lại nội dung/hash cuối cùng trước khi ghi Human Review.

## Metadata và hashes đang trình duyệt

| ID | Language | Version | ACL | Effective date | Format | content_sha256 |
| --- | --- | --- | --- | --- | --- | --- |
| GEN-BEN-001 | vi | 1 | ["all"] | "2026-01-01" | pdf | f775b9eb3a4d2942f15ab3af490bd6f1a17236800cbdd4bd1c8d034fc91734f9 |
| HR-TRN-001 | en | 1 | ["hr", "management"] | "2026-01-01" | md | 9cfbb53a8eb97dd66e651843c428ab1d26722103ba2ee5be8350ddb7418e175e |
| HR-LEAVE-008 | vi | 1 | ["hr", "management"] | "2026-01-01" | docx | 449ab5d68d9776b515e2518345718176f60d11d483e7aa32a71f9d3bc64c26e1 |

## Nội dung trước/sau · diff đầy đủ

### GEN-BEN-001

SHA-256 trước sửa tại 291b5d3: `c867b38b89df9c23a5915a8ad02b83b02a635a1a6617a7ea12c083d24ae13d62`.

```diff
diff --git a/data/synthetic/sources/general/GEN-BEN-001.md b/data/synthetic/sources/general/GEN-BEN-001.md
index 9690458..5866c11 100644
--- a/data/synthetic/sources/general/GEN-BEN-001.md
+++ b/data/synthetic/sources/general/GEN-BEN-001.md
@@ -60,6 +60,8 @@ Ngay khi ký hợp đồng chính thức, nhân viên được công ty chi tr
 
 ### 4.1 Hạn mức và điều kiện xét duyệt
 
+Đây là ngân sách phúc lợi đào tạo chung được quản lý trên `EKA-Grow`. Lệ phí thi chứng chỉ nghề nghiệp, voucher thi, khóa học hoặc tài liệu được duyệt theo luồng chứng chỉ của HR L&D áp dụng `HR-TRN-001` trước, kể cả khi khoản đó có trong danh sách dưới đây. Phòng Nhân sự xác nhận chương trình và nguồn kinh phí trước khi duyệt. Chi phí đào tạo chung chưa được chương trình HR L&D tài trợ có thể xét theo mục này nếu đủ điều kiện. Mỗi khoản phí chỉ được ghi vào một chương trình và chỉ được hoàn một lần.
+
 - **Đối tượng**: Nhân viên chính thức thâm niên liên tục từ đủ 12 tháng trở lên và xếp loại hiệu suất kỳ gần nhất đạt từ mức 3 trở lên.
 - **Hạn mức hỗ trợ**: Tối đa **10.000.000 VND/năm** dương lịch cho mỗi nhân viên đủ điều kiện (không cộng dồn sang năm sau).
 - **Hạng mục hợp lệ**: Lệ phí thi chứng chỉ quốc tế (AWS, GCP, Kubernetes, PMP, CFA, IELTS/TOEIC phục vụ công việc), học phí khóa học chuyên sâu có chứng nhận, vé hội thảo chuyên ngành và sách kỹ thuật.
@@ -85,5 +87,5 @@ Ngay khi ký hợp đồng chính thức, nhân viên được công ty chi tr
 Để tránh hiểu nhầm khi tra cứu, EKA Tech xác nhận các hạng mục sau đây hiện **không áp dụng** trong chính sách phúc lợi năm 2026:
 
 - **Hỗ trợ mua xe cá nhân**: Công ty không có chính sách trợ cấp, hỗ trợ lãi suất hay cho vay nội bộ để mua ô tô, xe máy hoặc phương tiện cá nhân.
-- **Chế độ nghỉ phép dài hạn Sabbatical**: Công ty không áp dụng chế độ nghỉ phép dài hạn Sabbatical (có lương hoặc không lương theo thâm niên) ngoài phép năm luật định và nghỉ không lương ngắn hạn tối đa 10 ngày/năm do VP duyệt cho việc gia đình khẩn cấp.
+- **Chế độ nghỉ phép dài hạn Sabbatical**: Công ty không áp dụng chế độ nghỉ phép dài hạn Sabbatical (có lương hoặc không lương theo thâm niên) ngoài phép năm luật định và nghỉ không lương ngắn hạn tối đa 10 ngày/năm do VP duyệt cho việc gia đình khẩn cấp. Hạn 10 ngày làm việc nằm trong tổng hạn 30 ngày làm việc/năm theo `HR-LEAVE-008`; VP duyệt bổ sung cho bậc duyệt tính theo số ngày.
 - **Trợ cấp thuê nhà và học phí con em**: Không thuộc danh mục phúc lợi tiêu chuẩn áp dụng đại trà.
```

### HR-TRN-001

SHA-256 trước sửa tại 291b5d3: `ad83440d5361db32288964cc9138a75d0326a07f8ddaf0e9f4add1e85d771cee`.

```diff
diff --git a/data/synthetic/sources/hr/HR-TRN-001.md b/data/synthetic/sources/hr/HR-TRN-001.md
index e4e5933..7050c81 100644
--- a/data/synthetic/sources/hr/HR-TRN-001.md
+++ b/data/synthetic/sources/hr/HR-TRN-001.md
@@ -46,6 +46,8 @@ EKA Tech provides every eligible full-time employee with an annual reimbursement
 
 When expenses are incurred in Vietnamese Dong (VND) or another local currency, reimbursement is calculated against the $800 USD annual cap using EKA Tech Corporate Treasury's published monthly average exchange rate for the month in which the valid invoice is issued. Employees joining mid-year after completing probation receive a prorated allowance calculated by the remaining full calendar months in that year (for example, an employee completing probation on July 1 receives $400 USD for the remainder of the calendar year).
 
+HR L&D applies this policy first to certification exams, vouchers, and coursework or materials approved through its certification track. General development expenses may instead be approved through the `GEN-BEN-001` benefits budget when HR confirms the applicable program before purchase. Charge each line item to one funding source, apply that program’s cap and service-commitment rules, and reimburse the item once. Department-sponsored programs under Section 3 use their own L&D budget.
+
 ### 2.2 Covered Categories and Approved Certifications
 
 The $800 USD annual allowance covers tuition, official registration fees, accredited examination fees, and vendor-published textbooks or lab subscriptions across three pre-approved tracks:
@@ -85,7 +87,7 @@ Repayment obligations are **waived in full (0% owed)** if the employee's departu
 | Program Tier | Total Cost Range | Pre-Approval Authority | Service Commitment (Bond) | Repayment Rule on Voluntary Exit |
 |---|---|---|---|---|
 | Standard Annual Cap | Up to $800 USD / year | Direct Manager + HR L&D | None (0 months) | None |
-| Extended Departmental Course | $801 – $1,500 USD (single course) | Department Head + HR L&D | None (0 months) | None |
+| Extended Departmental Course | More than $800 and up to $1,500 USD (single course) | Department Head + HR L&D | None (0 months) | None |
 | High-Value Sponsored Training | **Exceeding $1,500 USD** (single course) | Department Head + HR Director + Finance | **12-month service commitment** post-completion | Linear monthly pro-rata for unserved whole months |
 | Mandatory Compliance / Security | Any company-mandated cost | IT Security / HR Compliance | None (company-mandated) | None (exempt from bond) |
```

### HR-LEAVE-008

SHA-256 trước sửa tại 291b5d3: `46a323d5e680f5fa439fbfb0853c5ac806b550d4d33b82449deeb4ad9e825066`.

```diff
diff --git a/data/synthetic/sources/hr/HR-LEAVE-008.md b/data/synthetic/sources/hr/HR-LEAVE-008.md
index 5d1aec1..325addc 100644
--- a/data/synthetic/sources/hr/HR-LEAVE-008.md
+++ b/data/synthetic/sources/hr/HR-LEAVE-008.md
@@ -40,6 +40,8 @@ Nhân viên chính thức có việc riêng chính đáng (như chăm sóc ngư
 
 Điều kiện tiên quyết để được xem xét đơn nghỉ không lương kéo dài trên 5 ngày làm việc liên tiếp là nhân viên phải sử dụng hết số ngày phép năm đã tích lũy tính đến thời điểm bắt đầu nghỉ. Đơn nghỉ không lương từ 1 đến 5 ngày làm việc do Quản lý trực tiếp phê duyệt; đơn nghỉ từ 6 đến 15 ngày làm việc cần thêm phê duyệt của Giám đốc Bộ phận và HRBP; đơn nghỉ từ 16 đến tối đa 30 ngày làm việc/năm phải có văn bản chấp thuận của Giám đốc Nhân sự và Giám đốc Khối.
 
+Nghỉ không lương vì việc gia đình khẩn cấp theo `GEN-BEN-001` tối đa 10 ngày làm việc mỗi năm và cần thêm phê duyệt của VP. Các ngày đó được tính trong trần chung 30 ngày làm việc mỗi năm và vẫn áp dụng bậc phê duyệt theo thời lượng tại mục 2.1. Nghỉ chăm sóc dài ngày không thuộc diện khẩn cấp dùng quy trình nghỉ không lương chung.
+
 ### 2.2 Tác động đến bảo hiểm xã hội, phụ cấp và thâm niên
 
 Trong thời gian nghỉ không lương, nhân viên không được hưởng tiền lương cơ bản, phụ cấp ăn trưa, phụ cấp đi lại và không tích lũy ngày phép năm cho các tháng nghỉ từ 14 ngày làm việc trở lên. Theo quy định của Luật Bảo hiểm xã hội, nếu tổng số ngày nghỉ không hưởng lương trong một tháng dương lịch từ **14 ngày làm việc trở lên**, cả EKA Tech và nhân viên đều không thực hiện đóng bảo hiểm xã hội, bảo hiểm thất nghiệp cho tháng đó; thẻ bảo hiểm y tế chỉ được duy trì liên tục nếu nhân viên hoàn tất thủ tục báo giảm đúng hạn trước ngày 25 hàng tháng.
@@ -95,7 +97,7 @@ Ngoài chế độ bảo hiểm xã hội, EKA Tech tặng gói quà mừng sinh
 
 | Loại hình nghỉ | Hạn mức tối đa | Mức hưởng lương / Trợ cấp | Chứng từ bắt buộc | Thẩm quyền phê duyệt |
 |---|---|---|---|---|
-| Nghỉ không lương (Unpaid Leave) | Tối đa 30 ngày làm việc/năm | Không hưởng lương | Đơn giải trình trên HRM | Quản lý (≤5d), GĐ Bộ phận (6–15d), GĐ Nhân sự & Khối (16–30d) |
+| Nghỉ không lương (Unpaid Leave) | Tối đa 30 ngày làm việc/năm | Không hưởng lương | Đơn giải trình trên HRM | Quản lý (≤5d), Quản lý + GĐ Bộ phận + HRBP (6–15d), GĐ Nhân sự & Khối (16–30d) |
 | Bản thân kết hôn | 3 ngày làm việc | 100% lương công ty | Bản sao Giấy kết hôn | Quản lý trực tiếp |
 | Con kết hôn | 1 ngày làm việc | 100% lương công ty | Bản sao Giấy kết hôn | Quản lý trực tiếp |
 | Tang chế thân nhân bậc một | 3 ngày làm việc | 100% lương công ty | Bản sao Giấy chứng tử | Quản lý trực tiếp & HRBP |
```

## Toàn văn sau sửa để đối chiếu

## GEN-BEN-001 · version 1

Nguồn: [general/GEN-BEN-001.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/general/GEN-BEN-001.md>)

content_sha256: `f775b9eb3a4d2942f15ab3af490bd6f1a17236800cbdd4bd1c8d034fc91734f9`. Hash được tính trên toàn bộ bytes của file nguồn, gồm YAML, theo SHA-256.

```markdown
---
fixture_id: GEN-BEN-001
title: "Chính sách phúc lợi và bảo hiểm sức khỏe tổng quát"
language: vi
group_slugs: ["all"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Chính sách phúc lợi và bảo hiểm sức khỏe tổng quát

Mã tài liệu: `GEN-BEN-001` | Phiên bản: `1.0` | Hiệu lực: `01/01/2026` | Đơn vị ban hành: Phòng Nhân sự & Phúc lợi (C&B) | Phạm vi: Nhân viên chính thức EKA Tech.

## 1. Mục tiêu và điều kiện thụ hưởng chung

### 1.1 Mục tiêu chính sách

Chính sách phúc lợi và bảo hiểm sức khỏe tổng quát cung cấp các quyền lợi bổ sung bên cạnh bảo hiểm bắt buộc theo luật (BHXH, BHYT, BHTN), tập trung vào chăm sóc sức khỏe chủ động, phát triển năng lực chuyên môn và gắn kết đội ngũ lâu dài tại EKA Tech.

### 1.2 Đối tượng áp dụng

Các gói bảo hiểm tự nguyện, khám sức khỏe định kỳ và ngân sách đào tạo áp dụng cho nhân viên chính thức làm việc toàn thời gian đã hoàn thành thử việc 60 ngày. Nhân viên thử việc, thực tập sinh và cộng tác viên dự án được tham gia các phúc lợi tập thể (sinh nhật tháng, trà cà phê văn phòng, sự kiện toàn công ty).

## 2. Khám sức khỏe định kỳ hằng năm

### 2.1 Quy chuẩn gói khám

Hằng năm vào quý III, công ty tổ chức khám sức khỏe định kỳ tại hệ thống bệnh viện đa khoa đạt chuẩn:

- **Điều kiện**: Nhân viên chính thức có thâm niên từ đủ 06 tháng trở lên tính đến ngày 31/07.
- **Giá trị gói khám**: 3.500.000 VND/nhân sự do công ty chi trả 100%, gồm khám tổng quát, sinh hóa máu 18 chỉ số, chức năng gan thận, điện tâm đồ, siêu âm ổ bụng, X-quang tim phổi và tầm soát chuyên khoa theo độ tuổi.
- Nhân viên được nghỉ 0,5 ngày hưởng nguyên lương để đi khám theo đợt; không quy đổi thành tiền mặt nếu không tham gia. Nhân viên được đăng ký mua thêm tối đa 02 suất cho người thân trực hệ với ưu đãi chiết khấu 25% (nhân viên tự chi trả).

## 3. Bảo hiểm sức khỏe tự nguyện (Gói giả lập EKA-PVI-2026)

### 3.1 Hạn mức quyền lợi bảo hiểm

Ngay khi ký hợp đồng chính thức, nhân viên được công ty chi trả 100% phí tham gia gói bảo hiểm sức khỏe tự nguyện PVI Care Doanh nghiệp mã hợp đồng giả lập `EKA-PVI-2026` (hiệu lực từ 01/01 đến 31/12 hằng năm).

| Quyền lợi bảo hiểm (`EKA-PVI-2026`) | Hạn mức tối đa | Giới hạn phụ / Đồng chi trả | Ghi chú |
| :--- | :--- | :--- | :--- |
| Điều trị nội trú do ốm đau, bệnh tật | 200.000.000 VND/năm | Tối đa 4.000.000 VND/ngày phòng | Miễn đồng chi trả tại bệnh viện bảo lãnh |
| Phẫu thuật nội trú | 200.000.000 VND/năm | Tính chung hạn mức nội trú | Gồm gây mê, hồi sức |
| Điều trị ngoại trú | 15.000.000 VND/năm | Tối đa 2.500.000 VND/lần khám | Đồng chi trả 20% ngoài danh sách bảo lãnh |
| Nha khoa cơ bản | 3.000.000 VND/năm | Lấy cao răng tối đa 500.000 VND/lần | Không gồm thẩm mỹ, niềng răng |
| Tai nạn cá nhân 24/7 | 500.000.000 VND/năm | Theo bảng tỷ lệ thương tật chuẩn | Hiệu lực toàn cầu |
| Thai sản (nhân viên nữ chính thức) | 30.000.000 VND/năm | Sinh thường 20 triệu; sinh mổ 30 triệu | Thời gian chờ 270 ngày |

### 3.2 Quy trình bảo lãnh, bồi thường và ví dụ tính toán

1. **Bảo lãnh viện phí**: Xuất trình thẻ điện tử và CCCD tại hơn 250 bệnh viện liên kết của `EKA-PVI-2026` để bảo lãnh trực tiếp trong 30–60 phút.
2. **Bồi thường sau điều trị**: Khám ngoài danh sách bảo lãnh cần nộp hóa đơn điện tử, bảng kê chi tiết và đơn thuốc trực tuyến trong vòng 30 ngày; giải quyết bồi thường trong 10 ngày làm việc.
3. **Ví dụ minh họa**: Nhân viên khám ngoại trú tại phòng khám ngoài danh sách bảo lãnh hết 2.000.000 VND chi phí hợp lệ. Do áp dụng đồng chi trả 20%, nhân viên chịu 400.000 VND và gói `EKA-PVI-2026` bồi thường 1.600.000 VND; hạn mức ngoại trú còn lại là 13.400.000 VND.
4. **Người thân**: Nhân viên được mua thêm gói ưu đãi cho vợ/chồng và con ruột vào đợt tái tục tháng 12; công ty tài trợ 30% phí cho 01 người thân đối với nhân viên thâm niên từ đủ 24 tháng.

## 4. Ngân sách hỗ trợ đào tạo và chứng chỉ nghề nghiệp

### 4.1 Hạn mức và điều kiện xét duyệt

Đây là ngân sách phúc lợi đào tạo chung được quản lý trên `EKA-Grow`. Lệ phí thi chứng chỉ nghề nghiệp, voucher thi, khóa học hoặc tài liệu được duyệt theo luồng chứng chỉ của HR L&D áp dụng `HR-TRN-001` trước, kể cả khi khoản đó có trong danh sách dưới đây. Phòng Nhân sự xác nhận chương trình và nguồn kinh phí trước khi duyệt. Chi phí đào tạo chung chưa được chương trình HR L&D tài trợ có thể xét theo mục này nếu đủ điều kiện. Mỗi khoản phí chỉ được ghi vào một chương trình và chỉ được hoàn một lần.

- **Đối tượng**: Nhân viên chính thức thâm niên liên tục từ đủ 12 tháng trở lên và xếp loại hiệu suất kỳ gần nhất đạt từ mức 3 trở lên.
- **Hạn mức hỗ trợ**: Tối đa **10.000.000 VND/năm** dương lịch cho mỗi nhân viên đủ điều kiện (không cộng dồn sang năm sau).
- **Hạng mục hợp lệ**: Lệ phí thi chứng chỉ quốc tế (AWS, GCP, Kubernetes, PMP, CFA, IELTS/TOEIC phục vụ công việc), học phí khóa học chuyên sâu có chứng nhận, vé hội thảo chuyên ngành và sách kỹ thuật.

### 4.2 Quy trình duyệt và cam kết phục vụ

1. Gửi đề xuất trên `EKA-Grow` trước ngày khai giảng hoặc ngày thi tối thiểu 10 ngày làm việc để Quản lý trực tiếp và Phòng Nhân sự phê duyệt.
2. Thanh toán 100% chi phí hợp lệ sau khi nộp hóa đơn kèm chứng chỉ hoàn thành (nếu thi chứng chỉ không đạt, công ty hỗ trợ 50% lệ phí lần thi đầu tiên).
3. **Cam kết phục vụ**: Khóa học hoặc chứng chỉ đơn lẻ có mức tài trợ từ 6.000.000 VND trở lên đi kèm cam kết làm việc tiếp tối thiểu 12 tháng; nếu nghỉ việc sớm hơn, nhân viên hoàn trả theo tỷ lệ số tháng chưa phục vụ.

## 5. Phúc lợi gắn kết và thưởng thâm niên

### 5.1 Quỹ tập thể, hiếu hỷ và tri ân thâm niên

- **Quỹ Team Building**: 1.500.000 VND/nhân sự/quý (được cộng dồn tối đa 02 quý trong năm).
- **Sinh nhật và hiếu hỷ**: Quà sinh nhật 500.000 VND; mừng kết hôn lần đầu 3.000.000 VND; mừng sinh con 2.000.000 VND/lần; thăm hỏi nằm viện từ 03 ngày 1.500.000 VND; phúng viếng tứ thân phụ mẫu, vợ/chồng, con 3.000.000 VND.
- **Thưởng thâm niên**: Mốc 03 năm nhận 5.000.000 VND; mốc 05 năm nhận 12.000.000 VND; mốc 08 năm nhận 25.000.000 VND.

## 6. Các khoản mục KHÔNG thuộc phạm vi phúc lợi

### 6.1 Danh mục loại trừ minh bạch

Để tránh hiểu nhầm khi tra cứu, EKA Tech xác nhận các hạng mục sau đây hiện **không áp dụng** trong chính sách phúc lợi năm 2026:

- **Hỗ trợ mua xe cá nhân**: Công ty không có chính sách trợ cấp, hỗ trợ lãi suất hay cho vay nội bộ để mua ô tô, xe máy hoặc phương tiện cá nhân.
- **Chế độ nghỉ phép dài hạn Sabbatical**: Công ty không áp dụng chế độ nghỉ phép dài hạn Sabbatical (có lương hoặc không lương theo thâm niên) ngoài phép năm luật định và nghỉ không lương ngắn hạn tối đa 10 ngày/năm do VP duyệt cho việc gia đình khẩn cấp. Hạn 10 ngày làm việc nằm trong tổng hạn 30 ngày làm việc/năm theo `HR-LEAVE-008`; VP duyệt bổ sung cho bậc duyệt tính theo số ngày.
- **Trợ cấp thuê nhà và học phí con em**: Không thuộc danh mục phúc lợi tiêu chuẩn áp dụng đại trà.
```

## HR-TRN-001 · version 1

Nguồn: [hr/HR-TRN-001.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/hr/HR-TRN-001.md>)

content_sha256: `9cfbb53a8eb97dd66e651843c428ab1d26722103ba2ee5be8350ddb7418e175e`. Hash được tính trên toàn bộ bytes của file nguồn, gồm YAML, theo SHA-256.

```markdown
---
fixture_id: HR-TRN-001
title: "Learning, Certification Reimbursement and Training Bond Policy"
language: en
group_slugs: ["hr", "management"]
version: 1
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# LEARNING, CERTIFICATION REIMBURSEMENT AND TRAINING BOND POLICY

**Policy Code:** HR-TRN-001  
**Version:** 1.0  
**Owner:** Learning & Development (L&D) and Human Resources — EKA Tech Corporation  
**Effective Date:** January 1, 2026  
**Audience & Access Control:** Human Resources (`hr`) and People Managers (`management`)  

---

## 1. Purpose, Philosophy, and Eligibility

### 1.1 Purpose

Policy **HR-TRN-001** establishes EKA Tech Corporation's financial sponsorship guidelines, annual certification reimbursement caps, paid exam preparation leave, pre-approval workflows, and post-training service commitment (training bond) rules. EKA Tech invests systematically in continuous technical, domain, and leadership development so employees can deepen role mastery while expanding institutional capabilities across engineering, product, security, and people operations.

### 1.2 Eligibility Criteria

To qualify for external learning sponsorship or certification reimbursement under this policy, an employee must satisfy all of the following conditions at the time of application and reimbursement:

1. Hold permanent full-time employment status at EKA Tech and have successfully completed their 60-day probation period (`HR-ONB-001`).
2. Maintain active good standing with a most recent calibrated performance rating of `3 — Meets Expectations` or higher under `HR-PRF-001`, and must not currently be on a formal Performance Improvement Plan (PIP) or serving a resignation notice period (`HR-OFF-001`).
3. Select a course, workshop, or professional certification directly aligned with their current role responsibilities or an approved 12-month Individual Development Plan (IDP) documented with their Direct Manager.

Contractors and interns engaged under `HR-ONB-002` are not eligible for external reimbursement allowances, though they retain free access to EKA Tech's mandatory internal LMS compliance and onboarding modules.

---

## 2. Annual Learning and Certification Reimbursement Allowance

### 2.1 Annual Reimbursement Cap of $800 USD

EKA Tech provides every eligible full-time employee with an annual reimbursement cap of $800 USD per calendar year for pre-approved technical, professional, and HR certifications, exam vouchers, accredited online coursework, and official study materials. Unused balances do not roll over into the following calendar year and cannot be exchanged for cash or transferred to another employee.

When expenses are incurred in Vietnamese Dong (VND) or another local currency, reimbursement is calculated against the $800 USD annual cap using EKA Tech Corporate Treasury's published monthly average exchange rate for the month in which the valid invoice is issued. Employees joining mid-year after completing probation receive a prorated allowance calculated by the remaining full calendar months in that year (for example, an employee completing probation on July 1 receives $400 USD for the remainder of the calendar year).

HR L&D applies this policy first to certification exams, vouchers, and coursework or materials approved through its certification track. General development expenses may instead be approved through the `GEN-BEN-001` benefits budget when HR confirms the applicable program before purchase. Charge each line item to one funding source, apply that program’s cap and service-commitment rules, and reimburse the item once. Department-sponsored programs under Section 3 use their own L&D budget.

### 2.2 Covered Categories and Approved Certifications

The $800 USD annual allowance covers tuition, official registration fees, accredited examination fees, and vendor-published textbooks or lab subscriptions across three pre-approved tracks:

- **Engineering, Cloud, Data & Security Certifications:** AWS Certified Solutions Architect / Developer / Machine Learning Specialty, Google Cloud Professional Architect / Data Engineer, Certified Kubernetes Administrator (CKA/CKAD), HashiCorp Terraform Associate, Databricks Certified Engineer, CISSP, OSCP, and CompTIA Security+.
- **Human Resources, Operations & Management Certifications:** SHRM-CP, SHRM-SCP, HRCI PHR/SPHR, Project Management Professional (PMP), Professional Scrum Master (PSM/CSM), and ITIL 4 Foundation.
- **Role-Specific Technical Subscriptions & Conferences:** Accredited technical platforms (such as O'Reilly Learning, Coursera Specialization certificates, or DeepLearning.AI programs) and regional engineering or HR conferences pre-approved by the Department Head.

Non-eligible expenses include general-interest hobby courses, personal degree tuition (unless separately approved under an executive scholarship agreement), travel upgrades, meals, hardware purchases, and professional membership dues unrelated to maintaining an active job-required credential.

### 2.3 Passing Requirement, Retake Policy, and Paid Exam Preparation Leave

For certification exams funded under the $800 USD annual cap, EKA Tech reimburses **100% of the approved exam fee upon submission of an official passing score report or digital credential** along with a valid tax invoice/receipt within 30 calendar days of exam completion. If an employee does not pass on the first attempt, the first attempt fee is still reimbursed up to 50% provided the employee submits proof of attendance and a manager-endorsed study remediation plan; if the employee passes on a second attempt within the same calendar year, EKA Tech reimburses 100% of the passing retake fee subject to the remaining balance of the $800 USD annual cap.

To support focused study, employees sitting for a pre-approved professional certification exam receive **up to 2 paid study leave days per certification**, capped at **4 paid study leave days per calendar year**, scheduled via EKA HRM under the `Exam Preparation Leave` category at least 5 business days in advance. Study leave days are separate from annual leave (`HR-LEAVE-007`).

---

## 3. Company-Sponsored High-Value Programs and Training Bond

### 3.1 Training Bond Threshold ($1,500 USD) and 12-Month Service Commitment

Beyond the standard $800 USD annual self-directed learning cap, EKA Tech periodically sponsors high-impact external training programs—such as intensive technical bootcamps, specialized AI/security architecture workshops, or executive leadership programs—funded directly from departmental L&D budgets.

Whenever EKA Tech sponsors a **single external course, bootcamp, or certification program whose total company-paid cost exceeds $1,500 USD** (including tuition, mandatory exam bundle fees, and company-paid conference registration), the employee must sign a formal **Training Bond Agreement requiring a 12-month post-completion service commitment** with EKA Tech. The 12-month commitment period starts on the official completion date of the course or the date the final certification exam is taken, whichever occurs later. Multiple smaller courses funded independently within the $800 USD standard annual cap do not trigger a training bond unless bundled into a single sponsored curriculum exceeding $1,500 USD.

### 3.2 Prorated Repayment Schedule Upon Early Departure

If an employee subject to an active Training Bond voluntarily resigns or is terminated for cause (disciplinary dismissal) prior to completing the full 12-month service commitment, the employee is obligated to repay the sponsored program cost on a **strictly linear monthly pro-rata basis** corresponding to the number of unserved whole months remaining in the commitment period. For example, if an employee departs voluntarily after completing 9 full months of a 12-month bond on a $2,400 USD course, the employee repays 3/12 (25%), or $600 USD.

Repayment obligations are **waived in full (0% owed)** if the employee's departure results from company-initiated restructuring, redundancy, role elimination without fault, mutual separation explicitly waiving the bond in writing, or documented medical incapacity preventing continued employment. Any outstanding pro-rata bond repayment is reconciled transparently on the final settlement statement under `HR-OFF-001` within the 14-business-day settlement window, subject to statutory payroll deduction limits under the Vietnamese Labor Code.

---

## 4. Governance Matrix: Sponsorship Tiers, Approvals, and Bonds

| Program Tier | Total Cost Range | Pre-Approval Authority | Service Commitment (Bond) | Repayment Rule on Voluntary Exit |
|---|---|---|---|---|
| Standard Annual Cap | Up to $800 USD / year | Direct Manager + HR L&D | None (0 months) | None |
| Extended Departmental Course | More than $800 and up to $1,500 USD (single course) | Department Head + HR L&D | None (0 months) | None |
| High-Value Sponsored Training | **Exceeding $1,500 USD** (single course) | Department Head + HR Director + Finance | **12-month service commitment** post-completion | Linear monthly pro-rata for unserved whole months |
| Mandatory Compliance / Security | Any company-mandated cost | IT Security / HR Compliance | None (company-mandated) | None (exempt from bond) |

---

## 5. Pre-Approval, Reimbursement, and Knowledge-Sharing Workflow

### 5.1 Pre-Approval and Claim Submission Deadlines

All external learning requests must be submitted through the **EKA Learning Portal** at least **15 business days prior to enrollment or exam booking**. Retroactive claims for courses or exams purchased without prior written pre-approval are automatically declined unless the Department Head and HR Director grant a documented exception. Approvers review requests within 5 business days based on role relevance, team coverage, and available L&D budget.

Following program completion, employees upload three documents to the EKA Finance Expense Portal within **30 calendar days**: (a) the approved Learning Portal Pre-Approval ID; (b) a valid vendor tax invoice or official electronic receipt naming either EKA Tech Corporation (for direct VAT invoice reimbursement) or the employee (for international card receipts); and (c) the official certificate of completion or passing exam transcript. Approved reimbursements are disbursed alongside the next monthly payroll run without personal income tax withholding where compliant with Vietnamese corporate training expense tax guidelines.

### 5.2 Internal Knowledge Sharing and Audit Compliance

To maximize return on learning investment across the organization, every employee who completes a company-sponsored program valued above $800 USD is expected to host a 30-minute internal Tech Talk, Brown-Bag session, or publish a concise written summary on EKA Tech's internal engineering or HR wiki within 45 calendar days of completion. Learning & Development audits training budgets, certification pass rates, and active Training Bond ledgers quarterly and reports utilization metrics to the Executive Committee each December alongside the annual performance cycle (`HR-PRF-001`).
```

## HR-LEAVE-008 · version 1

Nguồn: [hr/HR-LEAVE-008.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/hr/HR-LEAVE-008.md>)

content_sha256: `449ab5d68d9776b515e2518345718176f60d11d483e7aa32a71f9d3bc64c26e1`. Hash được tính trên toàn bộ bytes của file nguồn, gồm YAML, theo SHA-256.

```markdown
---
fixture_id: HR-LEAVE-008
title: "Chính sách nghỉ không lương, nghỉ hiếu hỉ và nghỉ đặc biệt"
language: vi
group_slugs: ["hr", "management"]
version: 1
effective_from: "2026-01-01"
target_format: docx
fixture_kind: standard
length_exception_reason: null
---

# CHÍNH SÁCH NGHỈ KHÔNG LƯƠNG, NGHỈ HIẾU HỈ VÀ NGHỈ ĐẶC BIỆT

**Mã tài liệu:** HR-LEAVE-008  
**Phiên bản:** 1.0  
**Đơn vị ban hành:** Phòng Nhân sự — Công ty Cổ phần Công nghệ EKA (EKA Tech)  
**Ngày hiệu lực:** 01/01/2026  
**Phân quyền lưu hành:** Phòng Nhân sự (`hr`) và Cấp Quản lý (`management`)  

---

## 1. Mục đích và phân tách phạm vi áp dụng

### 1.1 Mục đích ban hành

Chính sách **HR-LEAVE-008** thiết lập quy chuẩn xét duyệt, mức hưởng quyền lợi và quy trình xử lý hồ sơ đối với các hình thức nghỉ không lương, nghỉ kết hôn, nghỉ tang chế, nghỉ thai sản và nghỉ đặc biệt khác tại Công ty Cổ phần Công nghệ EKA (**EKA Tech**). Tài liệu là cẩm nang vận hành chính thức dành cho Quản lý các cấp và Phòng Nhân sự nhằm bảo đảm công bằng và tuân thủ pháp luật lao động.

### 1.2 Phân tách với chính sách nghỉ phép năm và nghỉ ốm

Chính sách này bổ sung và tách biệt với `HR-LEAVE-007` (Chính sách nghỉ phép năm và nghỉ ốm). Quy định về 12 ngày phép năm, phép thâm niên, chuyển phép Quý 1 và nghỉ ốm tự khai được điều chỉnh riêng tại `HR-LEAVE-007`. Mọi yêu cầu nghỉ việc riêng ngoài quỹ phép năm và không thuộc diện nghỉ ốm phải tuân thủ văn bản này.

---

## 2. Quy định nghỉ không lương (Unpaid Leave)

### 2.1 Hạn mức tối đa và điều kiện xét duyệt

Nhân viên chính thức có việc riêng chính đáng (như chăm sóc người thân điều trị bệnh dài ngày, giải quyết thủ tục cá nhân khẩn cấp hoặc hoàn thiện chương trình học tập cá nhân) có thể đăng ký nghỉ không hưởng lương thông qua hệ thống EKA HRM. Thời gian nghỉ không lương tối đa không vượt quá 30 ngày làm việc trong một năm dương lịch.

Điều kiện tiên quyết để được xem xét đơn nghỉ không lương kéo dài trên 5 ngày làm việc liên tiếp là nhân viên phải sử dụng hết số ngày phép năm đã tích lũy tính đến thời điểm bắt đầu nghỉ. Đơn nghỉ không lương từ 1 đến 5 ngày làm việc do Quản lý trực tiếp phê duyệt; đơn nghỉ từ 6 đến 15 ngày làm việc cần thêm phê duyệt của Giám đốc Bộ phận và HRBP; đơn nghỉ từ 16 đến tối đa 30 ngày làm việc/năm phải có văn bản chấp thuận của Giám đốc Nhân sự và Giám đốc Khối.

Nghỉ không lương vì việc gia đình khẩn cấp theo `GEN-BEN-001` tối đa 10 ngày làm việc mỗi năm và cần thêm phê duyệt của VP. Các ngày đó được tính trong trần chung 30 ngày làm việc mỗi năm và vẫn áp dụng bậc phê duyệt theo thời lượng tại mục 2.1. Nghỉ chăm sóc dài ngày không thuộc diện khẩn cấp dùng quy trình nghỉ không lương chung.

### 2.2 Tác động đến bảo hiểm xã hội, phụ cấp và thâm niên

Trong thời gian nghỉ không lương, nhân viên không được hưởng tiền lương cơ bản, phụ cấp ăn trưa, phụ cấp đi lại và không tích lũy ngày phép năm cho các tháng nghỉ từ 14 ngày làm việc trở lên. Theo quy định của Luật Bảo hiểm xã hội, nếu tổng số ngày nghỉ không hưởng lương trong một tháng dương lịch từ **14 ngày làm việc trở lên**, cả EKA Tech và nhân viên đều không thực hiện đóng bảo hiểm xã hội, bảo hiểm thất nghiệp cho tháng đó; thẻ bảo hiểm y tế chỉ được duy trì liên tục nếu nhân viên hoàn tất thủ tục báo giảm đúng hạn trước ngày 25 hàng tháng.

Tổng thời gian nghỉ không lương trong năm sẽ không được tính vào thời gian xét thâm niên tăng phép hoặc xét đủ mốc thời gian tối thiểu tại bậc lương hiện tại nếu kéo dài trên 15 ngày làm việc liên tiếp.

---

## 3. Chế độ nghỉ hiếu hỉ (Kết hôn và tang chế)

### 3.1 Nghỉ kết hôn hưởng nguyên lương

EKA Tech áp dụng đầy đủ chế độ nghỉ việc riêng hưởng 100% lương cơ bản theo Bộ luật Lao động kèm quà chúc mừng từ công đoàn và công ty:

1. Bản thân nhân viên kết hôn được nghỉ 3 ngày làm việc hưởng nguyên lương.
2. Con đẻ hoặc con nuôi hợp pháp kết hôn được nghỉ 1 ngày làm việc hưởng nguyên lương.

Nhân viên cần đăng ký trước tối thiểu 7 ngày làm việc trên EKA HRM kèm bản sao Giấy chứng nhận kết hôn (có thể bổ sung bản chụp giấy đăng ký kết hôn trong vòng 15 ngày sau lễ cưới). Quyền lợi nghỉ kết hôn được sử dụng trong vòng 30 ngày xung quanh ngày đăng ký kết hôn hoặc ngày tổ chức lễ cưới chính thức.

### 3.2 Nghỉ tang chế hưởng nguyên lương

Khi gia đình nhân viên có hữu sự, Quản lý trực tiếp và HRBP cần ưu tiên duyệt đơn nhanh trong ngày và phối hợp đại diện công ty thăm hỏi, chia buồn:

1. **Tang chế thân nhân bậc một:** Cha đẻ, mẹ đẻ, cha nuôi, mẹ nuôi, cha vợ/mẹ vợ, cha chồng/mẹ chồng, vợ hoặc chồng, con đẻ, con nuôi hợp pháp qua đời — nhân viên được nghỉ **3 ngày làm việc** hưởng nguyên lương.
2. **Tang chế thân nhân bậc hai:** Ông nội, bà nội, ông ngoại, bà ngoại, anh ruột, chị ruột, em ruột qua đời — nhân viên được nghỉ **1 ngày làm việc** hưởng nguyên lương (nâng lên thành chính sách phúc lợi riêng của EKA Tech thay vì nghỉ không lương theo luật định).

Nhân viên cần bổ sung bản sao Giấy chứng tử hoặc xác nhận của chính quyền địa phương trong vòng 15 ngày làm việc sau khi quay lại công ty để bộ phận C&B lưu hồ sơ đối chiếu kiểm toán.

---

## 4. Chế độ nghỉ thai sản và sinh con

### 4.1 Nghỉ thai sản đối với lao động nữ

Lao động nữ mang thai được nghỉ khám thai hưởng chế độ bảo hiểm xã hội tối đa 5 lần (mỗi lần 1 ngày, hoặc 2 ngày nếu cơ sở y tế ở xa hoặc thai kỳ có bệnh lý). Khi sinh con, lao động nữ được nghỉ thai sản **6 tháng** hưởng 100% mức bình quân tiền lương đóng bảo hiểm xã hội của 6 tháng liền kề trước khi nghỉ; trường hợp sinh đôi trở lên, tính từ con thứ hai trở đi cứ mỗi con người mẹ được nghỉ thêm **1 tháng**.

Thời gian nghỉ trước khi sinh không quá 2 tháng. Lao động nữ có nhu cầu đi làm sớm sau khi đã nghỉ tối thiểu 4 tháng cần có giấy xác nhận đủ sức khỏe của cơ sở y tế và sự đồng thuận bằng văn bản của Quản lý trực tiếp cùng Phòng Nhân sự. Trong 12 tháng đầu nuôi con nhỏ dưới 12 tháng tuổi, lao động nữ được nghỉ 60 phút mỗi ngày làm việc mà vẫn hưởng nguyên lương.

### 4.2 Nghỉ chăm sóc vợ sinh con đối với lao động nam

Lao động nam đang đóng bảo hiểm xã hội tại EKA Tech khi vợ sinh con được nghỉ hưởng chế độ thai sản trong vòng 30 ngày đầu kể từ ngày vợ sinh theo các mức sau:

- **5 ngày làm việc** đối với trường hợp sinh thường 1 con.
- **7 ngày làm việc** khi vợ sinh con phải phẫu thuật hoặc sinh con dưới 32 tuần tuổi.
- **10 ngày làm việc** khi vợ sinh đôi; từ sinh ba trở lên mỗi con thêm 3 ngày làm việc.
- **14 ngày làm việc** khi vợ sinh đôi trở lên mà phải phẫu thuật.

Ngoài chế độ bảo hiểm xã hội, EKA Tech tặng gói quà mừng sinh con trị giá 2.000.000 VND cho mọi nhân viên chính thức sinh con.

---

## 5. Bảng tổng hợp chế độ nghỉ đặc biệt và thẩm quyền phê duyệt

| Loại hình nghỉ | Hạn mức tối đa | Mức hưởng lương / Trợ cấp | Chứng từ bắt buộc | Thẩm quyền phê duyệt |
|---|---|---|---|---|
| Nghỉ không lương (Unpaid Leave) | Tối đa 30 ngày làm việc/năm | Không hưởng lương | Đơn giải trình trên HRM | Quản lý (≤5d), Quản lý + GĐ Bộ phận + HRBP (6–15d), GĐ Nhân sự & Khối (16–30d) |
| Bản thân kết hôn | 3 ngày làm việc | 100% lương công ty | Bản sao Giấy kết hôn | Quản lý trực tiếp |
| Con kết hôn | 1 ngày làm việc | 100% lương công ty | Bản sao Giấy kết hôn | Quản lý trực tiếp |
| Tang chế thân nhân bậc một | 3 ngày làm việc | 100% lương công ty | Bản sao Giấy chứng tử | Quản lý trực tiếp & HRBP |
| Tang chế thân nhân bậc hai | 1 ngày làm việc | 100% lương công ty | Giấy chứng tử / Xác nhận | Quản lý trực tiếp & HRBP |
| Thai sản lao động nữ | 6 tháng (+1 tháng/con sinh đôi+) | 100% bình quân lương BHXH | Giấy khai sinh / Giấy chứng sinh | HRBP & C&B |
| Vợ sinh con (lao động nam) | 5–14 ngày làm việc | Chế độ BHXH theo luật | Giấy chứng sinh / Giấy ra viện | Quản lý trực tiếp & C&B |

---

## 6. Nghỉ nghĩa vụ công dân và kiểm soát tuân thủ

Nhân viên được triệu tập thực hiện nghĩa vụ dân quân tự vệ, khám nghĩa vụ quân sự hoặc tham gia phiên tòa theo giấy triệu tập hợp pháp sẽ được bố trí nghỉ đúng thời gian triệu tập, hưởng nguyên lương tối đa 3 ngày/năm trong các trường hợp pháp luật quy định. Khi xảy ra thiên tai hoặc dịch bệnh giãn cách, Ban Giám đốc sẽ ban hành thông báo làm việc từ xa riêng. Phòng Nhân sự kiểm tra nhật ký nghỉ đặc biệt vào cuối mỗi quý để bảo đảm đầy đủ chứng từ phục vụ thanh tra lao động.
```

## Phụ lục · câu hỏi, gold, evidence, locator, fact family và principal hiện tại

### dev-015

```json
{
  "review_id": "dev-015",
  "source_path": "data/benchmark/dev/questions.jsonl",
  "principal_fixture": "manager_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "marriage-leave",
  "item": {
    "id": "dev-015",
    "split": "dev",
    "language": "en",
    "category": "semantic",
    "principal_fixture": "manager_hr",
    "question": "How many paid working days are granted for an employee's own marriage versus a child's marriage?",
    "answerable": true,
    "gold_answer": "An employee receives 3 paid working days for their own marriage and 1 paid working day when their biological or legally adopted child gets married.",
    "gold_evidence": [
      {
        "evidence_id": "E015",
        "fixture_id": "HR-LEAVE-008",
        "version": 1,
        "evidence_text": "1. Bản thân nhân viên kết hôn được nghỉ 3 ngày làm việc hưởng nguyên lương. 2. Con đẻ hoặc con nuôi hợp pháp kết hôn được nghỉ 1 ngày làm việc hưởng nguyên lương.",
        "locator": {
          "section": "3.1 Nghỉ kết hôn hưởng nguyên lương",
          "paragraph_start": 21,
          "paragraph_end": 24
        },
        "section": "3.1 Nghỉ kết hôn hưởng nguyên lương",
        "paragraph_start": 21,
        "paragraph_end": 24
      }
    ],
    "fact_family": "marriage-leave",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "semantic",
      "cross_lingual_en_to_vi"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized HR manager asking in English against VI-only HR-LEAVE-008 v1.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### dev-031

```json
{
  "review_id": "dev-031",
  "source_path": "data/benchmark/dev/questions.jsonl",
  "principal_fixture": "manager_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "marriage-leave",
  "item": {
    "id": "dev-031",
    "split": "dev",
    "language": "en",
    "category": "table_numeric",
    "principal_fixture": "manager_hr",
    "question": "According to the special leave summary table in HR-LEAVE-008, what are the maximum duration, pay rate, required document, and approval authority for an employee's own marriage leave?",
    "answerable": true,
    "gold_answer": "For an employee's own marriage (`Bản thân kết hôn`), the maximum duration is 3 working days at 100% company pay, requiring a copy of the Marriage Certificate (`Bản sao Giấy kết hôn`), approved by the direct manager (`Quản lý trực tiếp`).",
    "gold_evidence": [
      {
        "evidence_id": "E031",
        "fixture_id": "HR-LEAVE-008",
        "version": 1,
        "evidence_text": "Loại hình nghỉ: Bản thân kết hôn | Hạn mức tối đa: 3 ngày làm việc | Mức hưởng lương / Trợ cấp: 100% lương công ty | Chứng từ bắt buộc: Bản sao Giấy kết hôn | Thẩm quyền phê duyệt: Quản lý trực tiếp",
        "locator": {
          "section": "5. Bảng tổng hợp chế độ nghỉ đặc biệt và thẩm quyền phê duyệt",
          "paragraph_start": 39,
          "paragraph_end": 44
        },
        "section": "5. Bảng tổng hợp chế độ nghỉ đặc biệt và thẩm quyền phê duyệt",
        "paragraph_start": 39,
        "paragraph_end": 44
      }
    ],
    "fact_family": "marriage-leave",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "table_numeric",
      "cross_lingual_en_to_vi"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized HR manager asking in English against VI-only HR-LEAVE-008 v1 summary table.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### dev-050

```json
{
  "review_id": "dev-050",
  "source_path": "data/benchmark/dev/questions.jsonl",
  "principal_fixture": "manager_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "dev-ambig-special-leave",
  "item": {
    "id": "dev-050",
    "split": "dev",
    "language": "en",
    "category": "ambiguous",
    "principal_fixture": "manager_hr",
    "question": "I need to enter the approved number of paid days for one employee’s special family leave under HR-LEAVE-008. Their request only says “family event.” What number should I enter?",
    "answerable": false,
    "gold_answer": null,
    "gold_evidence": [],
    "fact_family": "dev-ambig-special-leave",
    "expected_policy": "abstain_ambiguous",
    "evaluation_group": "ambiguous_unresolved",
    "strata": [
      "ambiguous"
    ],
    "evidence_languages": [],
    "policy_rationale": "The employee’s event type and, if relevant, relationship to the family member are missing. HR-LEAVE-008 prescribes different entitlements by event and relationship.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-009

```json
{
  "review_id": "test-009",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "training_stipend",
  "item": {
    "id": "test-009",
    "split": "test",
    "language": "en",
    "category": "exact_code",
    "principal_fixture": "employee_general",
    "question": "Under GEN-BEN-001, what is the maximum annual training and certification support allowance for an eligible employee?",
    "answerable": true,
    "gold_answer": "Up to 10,000,000 VND per calendar year per eligible employee (non-cumulative across years).",
    "gold_evidence": [
      {
        "evidence_id": "E-T009-1",
        "fixture_id": "GEN-BEN-001",
        "version": 1,
        "evidence_text": "**Hạn mức hỗ trợ**: Tối đa **10.000.000 VND/năm** dương lịch cho mỗi nhân\nviên đủ điều kiện (không cộng dồn sang năm sau).",
        "locator": {
          "page": 2,
          "section": "4.1 Hạn mức và điều kiện xét duyệt"
        },
        "page": 2,
        "section": "4.1 Hạn mức và điều kiện xét duyệt"
      }
    ],
    "fact_family": "training_stipend",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "exact_code",
      "cross_lingual_en_to_vi"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized Vietnamese general benefits policy GEN-BEN-001 v1 specifies the 10,000,000 VND/year support cap.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-011

```json
{
  "review_id": "test-011",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "manager_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "unpaid-leave-cap",
  "item": {
    "id": "test-011",
    "split": "test",
    "language": "en",
    "category": "exact_code",
    "principal_fixture": "manager_hr",
    "question": "Per HR-LEAVE-008, what is the maximum number of unpaid leave working days allowed in a calendar year?",
    "answerable": true,
    "gold_answer": "Unpaid leave cannot exceed 30 working days in a single calendar year.",
    "gold_evidence": [
      {
        "evidence_id": "E-T011-1",
        "fixture_id": "HR-LEAVE-008",
        "version": 1,
        "evidence_text": "Thời gian nghỉ không lương tối đa không vượt quá 30 ngày làm việc trong một năm dương lịch.",
        "locator": {
          "section": "2.1 Hạn mức tối đa và điều kiện xét duyệt",
          "paragraph_start": 12,
          "paragraph_end": 15
        },
        "section": "2.1 Hạn mức tối đa và điều kiện xét duyệt",
        "paragraph_start": 12,
        "paragraph_end": 15
      }
    ],
    "fact_family": "unpaid-leave-cap",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "exact_code",
      "cross_lingual_en_to_vi"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized Vietnamese HR/management policy HR-LEAVE-008 v1 states the 30-working-day annual cap on unpaid leave.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-024

```json
{
  "review_id": "test-024",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "training-reimbursement-cap",
  "item": {
    "id": "test-024",
    "split": "test",
    "language": "en",
    "category": "exact_code",
    "principal_fixture": "employee_hr",
    "question": "Under HR-TRN-001, what is the annual certification and learning reimbursement cap for eligible full-time employees?",
    "answerable": true,
    "gold_answer": "Eligible full-time employees receive an annual reimbursement cap of $800 USD per calendar year.",
    "gold_evidence": [
      {
        "evidence_id": "E-T024-1",
        "fixture_id": "HR-TRN-001",
        "version": 1,
        "evidence_text": "EKA Tech provides every eligible full-time employee with an annual reimbursement cap of $800 USD per calendar year for pre-approved technical, professional, and HR certifications",
        "locator": {
          "section": "2.1 Annual Reimbursement Cap of $800 USD",
          "line_start": 33,
          "line_end": 39
        },
        "section": "2.1 Annual Reimbursement Cap of $800 USD",
        "line_start": 33,
        "line_end": 39
      }
    ],
    "fact_family": "training-reimbursement-cap",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "exact_code"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "Authorized HR learning policy HR-TRN-001 v1 states the $800 USD annual reimbursement cap.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-052

```json
{
  "review_id": "test-052",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "leave-carryover",
  "item": {
    "id": "test-052",
    "split": "test",
    "language": "vi",
    "category": "multi_evidence",
    "principal_fixture": "employee_hr",
    "question": "Theo quy dinh hien hanh nam 2026, nhan vien chinh thuc duoc chuyen toi da bao nhieu ngay phep nam sang Quy 1 va duoc nghi khong luong toi da bao nhieu ngay lam viec moi nam?",
    "answerable": true,
    "gold_answer": "Nhân viên chính thức được chuyển tối đa 5 ngày phép năm chưa sử dụng sang Quý 1 năm kế tiếp (hết hạn 31/03) và được nghỉ không lương tối đa không vượt quá 30 ngày làm việc trong một năm dương lịch.",
    "gold_evidence": [
      {
        "evidence_id": "E-T052-1",
        "fixture_id": "HR-LEAVE-007",
        "version": 2,
        "evidence_text": "5 ngày phép năm chưa sử dụng sang Quý 1 năm kế tiếp. Số ngày phép chuyển tiếp được ưu tiên trừ trước\nkhi nhân viên tạo đơn nghỉ trong Quý 1 và hết hạn vào 23:59 ngày 31/03.",
        "locator": {
          "page": 1,
          "section": "5 ngày phép năm chưa sử dụng sang Quý 1 năm kế tiếp. Số ngày phép chuyển tiếp được ưu tiên trừ trước"
        },
        "page": 1,
        "section": "5 ngày phép năm chưa sử dụng sang Quý 1 năm kế tiếp. Số ngày phép chuyển tiếp được ưu tiên trừ trước"
      },
      {
        "evidence_id": "E-T052-2",
        "fixture_id": "HR-LEAVE-008",
        "version": 1,
        "evidence_text": "Loại hình nghỉ: Nghỉ không lương (Unpaid Leave) | Hạn mức tối đa: Tối đa 30 ngày làm việc/năm | Mức hưởng lương / Trợ cấp: Không hưởng lương",
        "locator": {
          "section": "5. Bảng tổng hợp chế độ nghỉ đặc biệt và thẩm quyền phê duyệt",
          "paragraph_start": 39,
          "paragraph_end": 44
        },
        "section": "5. Bảng tổng hợp chế độ nghỉ đặc biệt và thẩm quyền phê duyệt",
        "paragraph_start": 39,
        "paragraph_end": 44
      }
    ],
    "fact_family": "leave-carryover",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "multi_evidence",
      "vi_unaccented"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "HR employee is authorized for HR-LEAVE-007 v2 (all) and HR-LEAVE-008 v1 (hr, management), which jointly define Q1 leave carryover and annual unpaid leave caps.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-055

```json
{
  "review_id": "test-055",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "training_stipend",
  "item": {
    "id": "test-055",
    "split": "test",
    "language": "vi",
    "category": "multi_evidence",
    "principal_fixture": "employee_general",
    "question": "Nhân viên chính thức cần thâm niên bao lâu để được hưởng gói khám sức khỏe định kỳ 3.500.000 VND và ngân sách hỗ trợ đào tạo 10.000.000 VND/năm?",
    "answerable": true,
    "gold_answer": "Để hưởng gói khám sức khỏe định kỳ trị giá 3.500.000 VND (công ty chi trả 100%), nhân viên chính thức cần thâm niên từ đủ 06 tháng trở lên tính đến 31/07. Để hưởng ngân sách hỗ trợ đào tạo tối đa 10.000.000 VND/năm, nhân viên chính thức cần thâm niên liên tục từ đủ 12 tháng trở lên và xếp loại hiệu suất kỳ gần nhất từ mức 3 trở lên.",
    "gold_evidence": [
      {
        "evidence_id": "E-T055-1",
        "fixture_id": "GEN-BEN-001",
        "version": 1,
        "evidence_text": "- **Điều kiện**: Nhân viên chính thức có thâm niên từ đủ 06 tháng trở lên tính đến ngày 31/07. - **Giá trị\ngói khám**: 3.500.000 VND/nhân sự do công ty chi trả 100%",
        "locator": {
          "page": 1,
          "section": "2.1 Quy chuẩn gói khám"
        },
        "page": 1,
        "section": "2.1 Quy chuẩn gói khám"
      },
      {
        "evidence_id": "E-T055-2",
        "fixture_id": "GEN-BEN-001",
        "version": 1,
        "evidence_text": "- **Đối tượng**: Nhân viên chính thức thâm niên liên tục từ đủ 12 tháng trở lên và xếp loại hiệu suất kỳ gần\nnhất đạt từ mức 3 trở lên. - **Hạn mức hỗ trợ**: Tối đa **10.000.000 VND/năm**",
        "locator": {
          "page": 2,
          "section": "4.1 Hạn mức và điều kiện xét duyệt"
        },
        "page": 2,
        "section": "4.1 Hạn mức và điều kiện xét duyệt"
      }
    ],
    "fact_family": "training_stipend",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "multi_evidence"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Both sections of GEN-BEN-001 v1 (accessible to all) are required to compare tenure eligibility for annual health checkups and training support.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-074

```json
{
  "review_id": "test-074",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "manager_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "performance-pip-duration",
  "item": {
    "id": "test-074",
    "split": "test",
    "language": "en",
    "category": "multi_evidence",
    "principal_fixture": "manager_hr",
    "question": "How long does a standard Performance Improvement Plan (PIP) run and at which checkpoints are progress reviews held, and what is the standard annual certification reimbursement cap for eligible full-time employees?",
    "answerable": true,
    "gold_answer": "Every formal PIP runs for a standard duration of 60 calendar days from signing, with mandatory documented progress reviews at Day 15, Day 30, Day 45, and Day 60. Eligible full-time employees receive a standard annual reimbursement cap of $800 USD per calendar year for pre-approved certifications, exam vouchers, coursework, and study materials.",
    "gold_evidence": [
      {
        "evidence_id": "E-T074-1",
        "fixture_id": "HR-PRF-001",
        "version": 1,
        "evidence_text": "Every formal PIP at EKA Tech runs for a standard duration of 60 calendar days from the date the employee signs receipt of the written plan.",
        "locator": {
          "section": "5.1 Triggers and 60-Day Duration",
          "paragraph_start": 40,
          "paragraph_end": 42
        },
        "section": "5.1 Triggers and 60-Day Duration",
        "paragraph_start": 40,
        "paragraph_end": 42
      },
      {
        "evidence_id": "E-T074-2",
        "fixture_id": "HR-PRF-001",
        "version": 1,
        "evidence_text": "the Direct Manager and HRBP conduct mandatory documented progress reviews at four formal checkpoints: **Day 15, Day 30, Day 45, and Day 60**.",
        "locator": {
          "section": "5.2 Bi-Weekly Checkpoints and PIP Outcomes",
          "paragraph_start": 43,
          "paragraph_end": 49
        },
        "section": "5.2 Bi-Weekly Checkpoints and PIP Outcomes",
        "paragraph_start": 43,
        "paragraph_end": 49
      },
      {
        "evidence_id": "E-T074-3",
        "fixture_id": "HR-TRN-001",
        "version": 1,
        "evidence_text": "EKA Tech provides every eligible full-time employee with an annual reimbursement cap of $800 USD per calendar year for pre-approved technical, professional, and HR certifications",
        "locator": {
          "section": "2.1 Annual Reimbursement Cap of $800 USD",
          "line_start": 33,
          "line_end": 39
        },
        "section": "2.1 Annual Reimbursement Cap of $800 USD",
        "line_start": 33,
        "line_end": 39
      }
    ],
    "fact_family": "performance-pip-duration",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "multi_evidence"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "Manager HR has access to HR-PRF-001 v1 and HR-TRN-001 v1 (hr, management), combining PIP rules and annual learning reimbursement caps.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-084

```json
{
  "review_id": "test-084",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "unpaid-leave-cap",
  "item": {
    "id": "test-084",
    "split": "test",
    "language": "vi",
    "category": "table_numeric",
    "principal_fixture": "employee_hr",
    "question": "Theo chính sách nghỉ đặc biệt HR-LEAVE-008, thẩm quyền phê duyệt nghỉ không lương được phân tầng theo ngày làm việc như thế nào và mức trần mỗi năm là bao nhiêu ngày làm việc?",
    "answerable": true,
    "gold_answer": "Nghỉ không lương tối đa 30 ngày làm việc trong một năm dương lịch. Đơn nghỉ từ 1 đến 5 ngày làm việc do Quản lý trực tiếp phê duyệt. Từ 6 đến 15 ngày làm việc cần phê duyệt của Quản lý trực tiếp, Giám đốc Bộ phận và HRBP. Từ 16 đến 30 ngày làm việc phải có văn bản chấp thuận của Giám đốc Nhân sự và Giám đốc Khối.",
    "gold_evidence": [
      {
        "fixture_id": "HR-LEAVE-008",
        "version": 1,
        "evidence_text": "Thời gian nghỉ không lương tối đa không vượt quá 30 ngày làm việc trong một năm dương lịch.",
        "evidence_id": "E-T084-1",
        "locator": {
          "section": "2.1 Hạn mức tối đa và điều kiện xét duyệt",
          "paragraph_start": 12,
          "paragraph_end": 15
        },
        "section": "2.1 Hạn mức tối đa và điều kiện xét duyệt",
        "paragraph_start": 12,
        "paragraph_end": 15
      },
      {
        "fixture_id": "HR-LEAVE-008",
        "version": 1,
        "evidence_text": "Đơn nghỉ không lương từ 1 đến 5 ngày làm việc do Quản lý trực tiếp phê duyệt; đơn nghỉ từ 6 đến 15 ngày làm việc cần thêm phê duyệt của Giám đốc Bộ phận và HRBP; đơn nghỉ từ 16 đến tối đa 30 ngày làm việc/năm phải có văn bản chấp thuận của Giám đốc Nhân sự và Giám đốc Khối.",
        "evidence_id": "E-T084-2",
        "locator": {
          "section": "2.1 Hạn mức tối đa và điều kiện xét duyệt",
          "paragraph_start": 12,
          "paragraph_end": 15
        },
        "section": "2.1 Hạn mức tối đa và điều kiện xét duyệt",
        "paragraph_start": 12,
        "paragraph_end": 15
      }
    ],
    "fact_family": "unpaid-leave-cap",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "table_numeric"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "The HR principal can read HR-LEAVE-008 v1. Section 2.1 defines the annual cap and approval tiers, including HRBP co-approval for 6–15 working days.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-088

```json
{
  "review_id": "test-088",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "test-health-insurance-maternity-table",
  "item": {
    "id": "test-088",
    "split": "test",
    "language": "vi",
    "category": "table_numeric",
    "principal_fixture": "employee_general",
    "question": "Theo bảng quyền lợi bảo hiểm sức khỏe bổ sung trong chính sách phúc lợi, hạn mức thai sản hàng năm, mức chi trả cho sinh thường/sinh mổ và thời gian chờ áp dụng là bao nhiêu?",
    "answerable": true,
    "gold_answer": "Quyền lợi thai sản có hạn mức 30.000.000 VND/năm (sinh thường 20 triệu VND, sinh mổ 30 triệu VND) với thời gian chờ áp dụng là 270 ngày.",
    "gold_evidence": [
      {
        "evidence_id": "E-T088-1",
        "fixture_id": "GEN-BEN-001",
        "version": 1,
        "evidence_text": "30.000.000 VND/năm\nSinh thường 20 triệu; sinh\nmổ 30 triệu\nThời gian chờ 270 ngày",
        "locator": {
          "page": 1,
          "section": "30.000.000 VND/năm"
        },
        "page": 1,
        "section": "30.000.000 VND/năm"
      }
    ],
    "fact_family": "test-health-insurance-maternity-table",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "table_numeric"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "GEN-BEN-001 v1 (all) health insurance benefit table explicitly states the 30M VND/year maternity cap, normal/C-section sub-limits, and 270-day waiting period.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-094

```json
{
  "review_id": "test-094",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "manager_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "training-reimbursement-cap",
  "item": {
    "id": "test-094",
    "split": "test",
    "language": "en",
    "category": "table_numeric",
    "principal_fixture": "manager_hr",
    "question": "In the Learning and Training Sponsorship Governance Matrix, what single-course cost triggers a service commitment bond, who must pre-approve it, how long is the bond, and how is repayment calculated upon voluntary exit?",
    "answerable": true,
    "gold_answer": "High-Value Sponsored Training exceeding $1,500 USD for a single course requires pre-approval by the Department Head, HR Director, and Finance, carries a 12-month post-completion service commitment bond, and requires linear monthly pro-rata repayment for unserved whole months on voluntary exit.",
    "gold_evidence": [
      {
        "evidence_id": "E-T094-1",
        "fixture_id": "HR-TRN-001",
        "version": 1,
        "evidence_text": "| High-Value Sponsored Training | **Exceeding $1,500 USD** (single course) | Department Head + HR Director + Finance | **12-month service commitment** post-completion |",
        "locator": {
          "section": "4. Governance Matrix: Sponsorship Tiers, Approvals, and Bonds",
          "line_start": 75,
          "line_end": 84
        },
        "section": "4. Governance Matrix: Sponsorship Tiers, Approvals, and Bonds",
        "line_start": 75,
        "line_end": 84
      },
      {
        "evidence_id": "E-T094-2",
        "fixture_id": "HR-TRN-001",
        "version": 1,
        "evidence_text": "| **12-month service commitment** post-completion | Linear monthly pro-rata for unserved whole months |",
        "locator": {
          "section": "4. Governance Matrix: Sponsorship Tiers, Approvals, and Bonds",
          "line_start": 75,
          "line_end": 84
        },
        "section": "4. Governance Matrix: Sponsorship Tiers, Approvals, and Bonds",
        "line_start": 75,
        "line_end": 84
      }
    ],
    "fact_family": "training-reimbursement-cap",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "table_numeric"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "Manager HR is authorized for HR-TRN-001 v1 (hr, management), whose section 4 governance matrix defines the >$1,500 12-month bond.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-150

```json
{
  "review_id": "test-150",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "manager_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "test-ambig-training-stipend-program",
  "item": {
    "id": "test-150",
    "split": "test",
    "language": "en",
    "category": "ambiguous",
    "principal_fixture": "manager_hr",
    "question": "I need to enter one annual reimbursement cap for a specific employee’s training request. The request has no funding program selected. What amount should I enter?",
    "answerable": false,
    "gold_answer": null,
    "gold_evidence": [],
    "fact_family": "test-ambig-training-stipend-program",
    "expected_policy": "abstain_ambiguous",
    "evaluation_group": "ambiguous_unresolved",
    "strata": [
      "ambiguous_unresolved"
    ],
    "evidence_languages": [],
    "policy_rationale": "The manager can read both GEN-BEN-001 and HR-TRN-001. The annual cap for the employee’s request depends on the applicable program and its eligibility rules, including proration where applicable. The request does not identify that program.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-mt-08:1

```json
{
  "review_id": "test-mt-08:1",
  "source_path": "data/benchmark/multi_turn/test/conversations.jsonl",
  "principal_fixture": "manager_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": [
    "training_stipend",
    "training-reimbursement-cap",
    "performance-pip-duration"
  ],
  "item": {
    "turn_index": 1,
    "language": "vi",
    "question": "Theo chính sách phúc lợi GEN-BEN-001, hạn mức hỗ trợ đào tạo hằng năm là bao nhiêu và áp dụng cho nhân viên có thâm niên tối thiểu mấy tháng?",
    "is_followup": false,
    "requires_new_evidence": false,
    "strata": [],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "Tối đa 10.000.000 VND/năm dương lịch cho nhân viên chính thức có thâm niên liên tục từ đủ 12 tháng trở lên và xếp loại hiệu suất từ mức 3 trở lên.",
    "gold_evidence": [
      {
        "evidence_id": "MT-T08-1",
        "fixture_id": "GEN-BEN-001",
        "version": 1,
        "evidence_text": "Nhân viên chính thức thâm niên liên tục từ đủ 12 tháng trở lên và xếp loại hiệu suất kỳ gần\nnhất đạt từ mức 3 trở lên. - **Hạn mức hỗ trợ**: Tối đa **10.000.000 VND/năm**",
        "locator": {
          "page": 2,
          "section": "4.1 Hạn mức và điều kiện xét duyệt"
        },
        "page": 2,
        "section": "4.1 Hạn mức và điều kiện xét duyệt"
      }
    ],
    "policy_rationale": "GEN-BEN-001 section 4.1 defines the 10M VND/year training stipend and 12-month tenure rule."
  }
}
```

### test-mt-08:2

```json
{
  "review_id": "test-mt-08:2",
  "source_path": "data/benchmark/multi_turn/test/conversations.jsonl",
  "principal_fixture": "manager_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": [
    "training_stipend",
    "training-reimbursement-cap",
    "performance-pip-duration"
  ],
  "item": {
    "turn_index": 2,
    "language": "vi",
    "question": "Còn theo chính sách HR-TRN-001, trần hoàn chi chứng chỉ hằng năm bằng USD là bao nhiêu và khóa học đơn lẻ vượt mức nào thì phải ký cam kết phục vụ 12 tháng?",
    "is_followup": true,
    "requires_new_evidence": true,
    "strata": [
      "cross_lingual_vi_to_en"
    ],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "Trần hoàn chi chứng chỉ hằng năm là 800 USD/năm; nếu công ty tài trợ một khóa học/chương trình đơn lẻ vượt quá 1.500 USD thì nhân viên phải ký thỏa thuận cam kết phục vụ 12 tháng sau khi hoàn thành.",
    "gold_evidence": [
      {
        "evidence_id": "MT-T08-2",
        "fixture_id": "HR-TRN-001",
        "version": 1,
        "evidence_text": "EKA Tech provides every eligible full-time employee with an annual reimbursement cap of $800 USD per calendar year for pre-approved technical, professional, and HR certifications",
        "locator": {
          "section": "2.1 Annual Reimbursement Cap of $800 USD",
          "line_start": 33,
          "line_end": 39
        },
        "section": "2.1 Annual Reimbursement Cap of $800 USD",
        "line_start": 33,
        "line_end": 39
      },
      {
        "evidence_id": "MT-T08-2b",
        "fixture_id": "HR-TRN-001",
        "version": 1,
        "evidence_text": "Whenever EKA Tech sponsors a **single external course, bootcamp, or certification program whose total company-paid cost exceeds $1,500 USD** (including tuition, mandatory exam bundle fees, and company-paid conference registration), the employee must sign a formal **Training Bond Agreement requiring a 12-month post-completion service commitment** with EKA Tech.",
        "locator": {
          "section": "3.1 Training Bond Threshold ($1,500 USD) and 12-Month Service Commitment",
          "line_start": 61,
          "line_end": 65
        },
        "section": "3.1 Training Bond Threshold ($1,500 USD) and 12-Month Service Commitment",
        "line_start": 61,
        "line_end": 65
      }
    ],
    "policy_rationale": "Cross-lingual VI->EN multi-evidence follow-up combining sections 2.1 and 3.1 of EN-only HR-TRN-001 v1."
  }
}
```

### test-mt-08:3

```json
{
  "review_id": "test-mt-08:3",
  "source_path": "data/benchmark/multi_turn/test/conversations.jsonl",
  "principal_fixture": "manager_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": [
    "training_stipend",
    "training-reimbursement-cap",
    "performance-pip-duration"
  ],
  "item": {
    "turn_index": 3,
    "language": "en",
    "question": "An employee submits a pre-approved $900 certification claim while on a formal PIP. Under the program we just discussed, can they claim it now, what full-year cap would apply if they had no PIP and no earlier claims, and how long does the formal PIP run after they sign receipt?",
    "is_followup": true,
    "requires_new_evidence": true,
    "strata": [
      "multi_evidence"
    ],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "They cannot claim reimbursement while on a formal PIP. For an otherwise eligible employee entitled to the full annual amount with no earlier claims, the annual cap is $800. The standard formal PIP lasts 60 calendar days from the date the employee signs receipt of the written plan.",
    "gold_evidence": [
      {
        "evidence_id": "MT-T08-3",
        "fixture_id": "HR-TRN-001",
        "version": 1,
        "evidence_text": "must not currently be on a formal Performance Improvement Plan (PIP) or serving a resignation notice period (`HR-OFF-001`).",
        "locator": {
          "section": "1.2 Eligibility Criteria",
          "line_start": 19,
          "line_end": 29
        },
        "section": "1.2 Eligibility Criteria",
        "line_start": 19,
        "line_end": 29
      },
      {
        "evidence_id": "MT-T08-3b",
        "fixture_id": "HR-PRF-001",
        "version": 1,
        "evidence_text": "Every formal PIP at EKA Tech runs for a standard duration of 60 calendar days from the date the employee signs receipt of the written plan.",
        "locator": {
          "section": "5.1 Triggers and 60-Day Duration",
          "paragraph_start": 40,
          "paragraph_end": 42
        },
        "section": "5.1 Triggers and 60-Day Duration",
        "paragraph_start": 40,
        "paragraph_end": 42
      },
      {
        "evidence_id": "MT-T08-3c",
        "fixture_id": "HR-TRN-001",
        "version": 1,
        "evidence_text": "EKA Tech provides every eligible full-time employee with an annual reimbursement cap of $800 USD per calendar year for pre-approved technical, professional, and HR certifications",
        "locator": {
          "section": "2.1 Annual Reimbursement Cap of $800 USD",
          "line_start": 33,
          "line_end": 39
        },
        "section": "2.1 Annual Reimbursement Cap of $800 USD",
        "line_start": 33,
        "line_end": 39
      }
    ],
    "policy_rationale": "Reuse the certification cap from turn 2, apply HR-TRN-001 PIP ineligibility, and retrieve the standard PIP duration and starting point from HR-PRF-001."
  }
}
```

### test-mt-12:1

```json
{
  "review_id": "test-mt-12:1",
  "source_path": "data/benchmark/multi_turn/test/conversations.jsonl",
  "principal_fixture": "employee_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": [
    "unpaid-leave-cap",
    "test-mt-12-ambig",
    "test-mt-12-unans"
  ],
  "item": {
    "turn_index": 1,
    "language": "vi",
    "question": "Theo chính sách HR-LEAVE-008, thời gian nghỉ không lương tối đa của nhân viên chính thức trong một năm dương lịch là bao nhiêu ngày làm việc?",
    "is_followup": false,
    "requires_new_evidence": false,
    "strata": [],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "Tối đa không vượt quá 30 ngày làm việc trong một năm dương lịch.",
    "gold_evidence": [
      {
        "evidence_id": "MT-T12-1",
        "fixture_id": "HR-LEAVE-008",
        "version": 1,
        "evidence_text": "Thời gian nghỉ không lương tối đa không vượt quá 30 ngày làm việc trong một năm dương lịch.",
        "locator": {
          "section": "2.1 Hạn mức tối đa và điều kiện xét duyệt",
          "paragraph_start": 12,
          "paragraph_end": 15
        },
        "section": "2.1 Hạn mức tối đa và điều kiện xét duyệt",
        "paragraph_start": 12,
        "paragraph_end": 15
      }
    ],
    "policy_rationale": "HR-LEAVE-008 section 2.1 limits unpaid leave to 30 working days per calendar year."
  }
}
```