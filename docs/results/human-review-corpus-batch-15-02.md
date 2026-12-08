# Human Review Corpus — Batch 15-02 (15 tài liệu)

**Ngày xuất:** 2026-12-08 · **Trạng thái review_log:** 16 accepted / 263 pending (tổng 279 items). Toàn bộ 15 tài liệu dưới đây đang ở trạng thái `pending`.

## Bảng Inventory Batch 15-02

| # | Item ID | Version | Effective Date | ACL | `content_sha256` | Trạng thái | Ghi chú |
|---:|---|---:|---|---|---|---|---|
| 1 | `HR-LEAVE-008_v1` | 1 | `2026-01-01` | `hr, management` | `4ad77793929f5e0759fcd4b17cbba8d2d40b78551af4aff274f0649085d05491` | `pending` | REVISE mới sửa |
| 2 | `HR-PRF-001_v1` | 1 | `2026-01-01` | `hr, management` | `4b36479c134e0ed98551bad358f29f479f85c7a0507df16ae65e574fa40f1e9f` | `pending` | REVISE mới sửa |
| 3 | `FIN-SAL-001_v2` | 2 | `2026-01-01` | `finance` | `c684f2c045397103eca7189c08f7dd0cad61ad751c43aece0089f758b625c414` | `pending` | REVISE mới sửa |
| 4 | `FIN-PRC-002_v1` | 1 | `2026-01-01` | `finance` | `cd8a53c55db1a153654b3403027ae64116db7a1d81b509365fe6e80c6329104c` | `pending` | REVISE mới sửa |
| 5 | `ENG-DR-001_v1` | 1 | `2026-01-01` | `engineering` | `a60d71e33b6b8dc918c83f842618b07ac332edf8d8ca2db23c393c691bb0f178` | `pending` | REVISE mới sửa |
| 6 | `MGT-BCP-001_v1` | 1 | `2026-01-01` | `management` | `62495c34c6a204124227752b4f66372fa980b15edd6b78d69065e72d6067d30a` | `pending` | REVISE mới sửa |
| 7 | `ENG-DEP-002_v2` | 2 | `2026-01-01` | `engineering` | `031b906d4b9ba82b863e90ab13bdb5a425381731c5843d733afa229b23893436` | `pending` | Chưa duyệt |
| 8 | `ENG-INC-004_v2` | 2 | `2026-01-01` | `engineering` | `548f9d178b597b4c1fc2c555e2b712d04c35f870e29d9667ade6a3b276d3a4a3` | `pending` | Chưa duyệt |
| 9 | `GEN-IT-001_v2` | 2 | `2026-01-01` | `all` | `c0a85d36f9277f50b3eaab431f899436f719bae8adc34da4b07f2363187f662c` | `pending` | Chưa duyệt |
| 10 | `GEN-COM-001_v1` | 1 | `2026-01-01` | `all` | `84a011e7277d013d7afdbe202eff234898de3eca2ca4c3c86aae8f10fb6b5093` | `pending` | Chưa duyệt |
| 11 | `GEN-ETH-001_v1` | 1 | `2026-01-01` | `all` | `5fc41bfd556bec1dc1bc248118627747b5e2d39507c3260e24e1a55b44658e09` | `pending` | Chưa duyệt |
| 12 | `HR-LEAVE-007_v2` | 2 | `2026-01-01` | `all` | `0073958eddd9c50de5b36b45dfe47b6bd51796b0f59aaccd58d2e03c2a96c81f` | `pending` | Chưa duyệt |
| 13 | `MGT-STR-001_v2` | 2 | `2026-01-01` | `management` | `c43ebdfcf52c369efa1d1a4fb33b7ed85544fd51838dbe034757efffbfa3aa50` | `pending` | Chưa duyệt |
| 14 | `FIN-BUD-001_v1` | 1 | `2026-01-01` | `finance` | `8eef2b651b58e51b3f37b12820438a02d2c3d48f96821256d14c18f1f002bc07` | `pending` | Chưa duyệt |
| 15 | `FIN-TAX-001_v1` | 1 | `2026-01-01` | `finance` | `031e236fc799cff1a28c443a85599c88a5ea36d744aa3a2cd6f2774fb960666c` | `pending` | Chưa duyệt |

---

## 1. `HR-LEAVE-008_v1`

- **Item ID:** `HR-LEAVE-008_v1` ([HR-LEAVE-008.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/hr/HR-LEAVE-008.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: docx`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["hr", "management"]`
- **Content SHA-256:** `4ad77793929f5e0759fcd4b17cbba8d2d40b78551af4aff274f0649085d05491`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** §4.2 & §5: Bổ sung quy tắc nội bộ giả lập cho nghỉ vợ sinh nhiều con/phẫu thuật (`10 + 3×(số con − 2)`, phẫu thuật từ sinh đôi lấy `max(14, công thức theo số con)`, không cộng dồn) và dẫn chiếu §4.2 ở bảng §5.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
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
- **7 ngày làm việc** khi vợ sinh một con phải phẫu thuật hoặc sinh con dưới 32 tuần tuổi.
- **10 ngày làm việc** khi vợ sinh đôi thông thường.
- **Từ sinh ba trở lên (thông thường):** hưởng `10 + 3 × (số con − 2)` ngày làm việc (ví dụ: sinh ba thông thường 13 ngày, sinh tư thông thường 16 ngày).
- **Sinh đôi trở lên phải phẫu thuật:** áp dụng mức cao hơn giữa **14 ngày làm việc** và mức tính theo số con (`10 + 3 × (số con − 2)` ngày làm việc; ví dụ: sinh đôi hoặc sinh ba phải phẫu thuật hưởng 14 ngày, sinh tư phải phẫu thuật hưởng 16 ngày).
- Các mức quyền lợi trên không cộng dồn; nếu nhiều điều kiện cùng thỏa mãn, áp dụng mức cao nhất tương ứng. Đây là quy định nội bộ của chính sách giả lập EKA Tech.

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
| Vợ sinh con (lao động nam) | Theo §4.2 (tối thiểu 5 ngày; mức cao hơn theo số con hoặc phẫu thuật) | Chế độ BHXH theo luật | Giấy chứng sinh / Giấy ra viện | Quản lý trực tiếp & C&B |

---

## 6. Nghỉ nghĩa vụ công dân và kiểm soát tuân thủ

Nhân viên được triệu tập thực hiện nghĩa vụ dân quân tự vệ, khám nghĩa vụ quân sự hoặc tham gia phiên tòa theo giấy triệu tập hợp pháp sẽ được bố trí nghỉ đúng thời gian triệu tập, hưởng nguyên lương tối đa 3 ngày/năm trong các trường hợp pháp luật quy định. Khi xảy ra thiên tai hoặc dịch bệnh giãn cách, Ban Giám đốc sẽ ban hành thông báo làm việc từ xa riêng. Phòng Nhân sự kiểm tra nhật ký nghỉ đặc biệt vào cuối mỗi quý để bảo đảm đầy đủ chứng từ phục vụ thanh tra lao động.
````

---

## 2. `HR-PRF-001_v1`

- **Item ID:** `HR-PRF-001_v1` ([HR-PRF-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/hr/HR-PRF-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: docx`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["hr", "management"]`
- **Content SHA-256:** `4b36479c134e0ed98551bad358f29f479f85c7a0507df16ae65e574fa40f1e9f`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** §5.2: Sửa mô tả chung thành HRBP giám sát quy trình PIP và tham gia theo bảng checkpoint (Day 15 optional; Day 30/45/60 bắt buộc).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: HR-PRF-001
title: "Annual Performance Review and Promotion Calibration Guide"
language: en
group_slugs: ["hr", "management"]
version: 1
effective_from: "2026-01-01"
target_format: docx
fixture_kind: standard
length_exception_reason: null
---

# ANNUAL PERFORMANCE REVIEW AND PROMOTION CALIBRATION GUIDE

**Policy Code:** HR-PRF-001  
**Version:** 1.0  
**Owner:** People Operations & Talent Management — EKA Tech Corporation  
**Effective Date:** January 1, 2026  
**Audience & Access Control:** Human Resources (`hr`) and People Managers (`management`)  

---

## 1. Purpose, Scope, and Guiding Principles

### 1.1 Purpose

Policy **HR-PRF-001** establishes EKA Tech Corporation's governance framework for performance evaluation, rating calibration, promotion readiness, and Performance Improvement Plans (PIPs). It provides HR Business Partners (HRBPs) and people managers with consistent criteria for fair, evidence-based career progression and interventions.

### 1.2 Scope and Eligibility

This policy applies to all permanent full-time employees who completed their 60-day probation (`HR-ONB-001`) at least 60 calendar days before a review cycle closes. Contractors and interns (`HR-ONB-002`) are excluded from formal performance ratings, merit pools, and grade promotions.

### 1.3 Core Evaluation Principles

Performance is weighted equally across **Results Delivery (50%)**—impact against quarterly OKRs and role scope—and **Core Competencies & Craft (50%)**—execution quality, collaboration, security compliance, and mentorship (including Mentor Buddy contributions under `HR-ONB-001`). Managers must evaluate sustained performance across the full cycle rather than isolated recent events.

---

## 2. Semi-Annual Review Cycles and Operational Calendar

### 2.1 June and December Evaluation Cycles

EKA Tech conducts formal performance reviews on a **semi-annual cycle in June and December** of each calendar year:

1. **Mid-Year Performance Review (June Cycle):** Covers performance from January 1 through June 30. Self-assessments open on June 1, peer feedback closes on June 10, manager drafts are submitted by June 17, cross-functional calibration convenes between June 18 and June 24, and final calibrated ratings are delivered in 1:1 conversations before June 30. The June cycle supports promotion recommendations for exceptional candidates, role-scope realignments, and formal PIP initiation or closure. The Finance salary cycle governs the effective date of any resulting pay change.
2. **Year-End Annual Performance Review (December Cycle):** Covers performance from July 1 through December 31 while synthesizing full-year trajectory. Self-assessments open on December 1, peer feedback closes on December 10, manager drafts are submitted by December 16, division and executive calibration panels convene between December 17 and December 23, and final review statements are published by December 30. The December performance results inform compensation and promotion decisions. Under `FIN-SAL-001` v2.0, regular merit salary adjustments take effect on April 1, the October 1 salary adjustment cycle is reserved for approved promotions, and the annual KPI bonus is paid in January subject to that policy’s eligibility rules. The October cycle is promotion-only, not a regular company-wide merit-adjustment cycle. Any pay adjustment outside the April and October cycles requires joint written approval from the HR Director, CFO, and CEO under `FIN-SAL-001` Section 5.1; an out-of-cycle promotion approval does not waive this pay-approval requirement.

### 2.2 Multi-Rater Input and Evidence Standards

Every review packet in the EKA Performance Portal includes three artifacts: an employee self-assessment citing 3–5 measurable outcomes; structured peer feedback from 3 to 5 collaborators; and the Direct Manager's written evaluation referencing deliverables and growth actions. Anonymous upward feedback is collected for L5+ people managers with at least 4 direct reports in both cycles.

---

## 3. Five-Point Performance Rating Scale

### 3.1 Rating Definitions and Calibration Guidelines

EKA Tech uses a standardized **5-point performance rating scale** ranging from 1 (Unsatisfactory) to 5 (Exceptional). Calibration committees use expected distribution bands strictly as diagnostic health checks—never as rigid forced-ranking quotas—to detect overly lenient or overly harsh grading across departments.

| Rating | Label | Performance Definition | Typical Calibration Band | Compensation & Career Action |
|---|---|---|---|---|
| **1** | Unsatisfactory | Consistently fails to meet core role expectations, misses critical deliverables, or exhibits repeated policy/behavioral gaps despite prior coaching. | 0%–3% | Ineligible for merit/bonus; mandatory placement on a 60-day PIP. |
| **2** | Needs Improvement | Partially meets expectations; performance is inconsistent or requires disproportionate oversight to maintain quality at current grade. | 5%–10% | Reduced or zero merit increase; structured coaching plan; second consecutive 2 triggers a 60-day PIP. |
| **3** | Meets Expectations | Consistently and reliably delivers high-quality results across all core responsibilities for the current grade; valued team contributor. | 60%–70% | Standard merit adjustment and target bonus; steady growth within current grade. |
| **4** | Exceeds Expectations | Frequently delivers above-grade impact, solves complex ambiguous problems independently, and elevates peers across the department. | 18%–25% | Above-target merit/bonus; strong promotion candidate upon meeting tenure-in-grade requirements. |
| **5** | Exceptional | Transformational, company-wide or division-defining impact; sets the benchmark for technical or operational excellence across EKA Tech. | 3%–7% | Top-tier merit/bonus; accelerated promotion consideration and executive recognition. |

### 3.2 Calibration Committee Governance

All draft ratings pass through a Calibration Committee facilitated by an HRBP and chaired by a Department Head or VP before delivery. Peers are calibrated within the same job level against EKA Tech's Leveling Matrix. Proposals for rating `1` or `5` require a written one-page evidence dossier 48 hours prior. HRBPs audit outcomes for demographic, remote-status, and parental-leave fairness; employees on statutory parental leave (`HR-LEAVE-008`) are assessed strictly on active working months without penalty.

---

## 4. Promotion Eligibility and Calibration Standards

### 4.1 Minimum Tenure-in-Grade Requirement

Promotion at EKA Tech reflects sustained, demonstrated operating performance at the next career grade rather than simple length of service or retention pressure. To ensure durable readiness, an employee must complete a **minimum of 12 months in their current grade** before a standard promotion can take effect. Time spent on extended unpaid leave exceeding 15 consecutive working days (`HR-LEAVE-008`) is paused for tenure-in-grade calculations, whereas statutory maternity leave counts in full toward tenure.

### 4.2 Performance Evidence and Approval Workflow

In addition to the 12-month minimum tenure in grade, candidates nominated for promotion must satisfy the following criteria:

1. **Sustained High Performance:** Achieve at least two consecutive calibrated ratings of `4 — Exceeds Expectations` or higher across the two most recent semi-annual cycles, OR achieve a calibrated rating of `5 — Exceptional` in the current cycle supported by unanimous Calibration Committee endorsement.
2. **Demonstrated Next-Level Scope:** Present documented evidence that the employee has already operated reliably at the target grade's scope, autonomy, and complexity for at least one full six-month review cycle.
3. **Business Need and Organizational Capacity:** For transitions into people-management roles (L5 Engineering Manager, Department Lead) or Principal/Staff individual-contributor tiers (L5–L6), a verified organizational need and approved headcount budget must exist.

Promotion nominations require a structured Promotion Case Packet authored by the Direct Manager, endorsed by two cross-functional reviewers at or above the target grade, validated by the HRBP for compensation band equity, and approved by the Division Calibration Panel (and the Executive Committee for L5+ promotions). Exceptional out-of-cycle or early-tenure promotions (less than 12 months in grade) require documented business justification and joint sign-off from the Chief Human Resources Officer and Chief Executive Officer.

---

## 5. Performance Improvement Plan (PIP) Governance

### 5.1 Triggers and 60-Day Duration

EKA Tech uses the **Performance Improvement Plan (PIP)** as a transparent, supportive, and legally compliant mechanism to help underperforming employees return to solid standing. Placement on a formal PIP is mandatory when an employee receives a calibrated overall rating of `1 — Unsatisfactory` in any semi-annual cycle, or receives two consecutive calibrated ratings of `2 — Needs Improvement`. In severe cases of sustained underperformance occurring mid-cycle, a manager may initiate an out-of-cycle PIP with prior HRBP and Department Head approval after documenting at least 30 days of prior informal coaching.

Every formal PIP at EKA Tech runs for a standard duration of 60 calendar days from the date the employee signs receipt of the written plan. The PIP document must be jointly drafted by the Direct Manager and HRBP and must specify 3 to 5 objective, measurable, and role-appropriate deliverables, required behavioral standards, available training or mentorship resources, and exact success thresholds.

### 5.2 Bi-Weekly Checkpoints and PIP Outcomes

During the 60-day PIP period, documented progress reviews are conducted at four formal checkpoints—**Day 15, Day 30, Day 45, and Day 60**—with HRBP overseeing overall PIP compliance and participating directly per the checkpoint table below (optional at Day 15; mandatory at Day 30, Day 45, and Day 60). After each checkpoint, the manager uploads a concise written summary noting completed milestones, outstanding gaps, and coaching actions, which the employee may annotate with their own comments.

| PIP Milestone | Review Focus | Participants | Required Documentation |
|---|---|---|---|
| Day 0 (Launch) | Deliver written PIP goals, success criteria, and support plan | Manager, HRBP, Employee | Signed PIP Notice on EKA HRM |
| Day 15 Checkpoint | Early progress check and blocker removal | Manager, Employee (HRBP optional) | Written Checkpoint 1 Summary |
| Day 30 Mid-Point | Formal mid-PIP assessment; confirm on-track or at-risk status | Manager, HRBP, Employee | Mid-PIP Written Assessment |
| Day 45 Checkpoint | Pre-final verification of sustained behavioral/output improvement | Manager, HRBP, Employee | Written Checkpoint 3 Summary |
| Day 60 Closure | Final Pass / Extend / Termination determination | Manager, HRBP, Dept Head | Final PIP Outcome Determination |

At Day 60, one of three formal outcomes is recorded:

- **Successful Completion (Pass):** The employee meets all stated PIP criteria, exits the PIP in good standing, and continues regular quarterly check-ins to confirm sustained performance over the subsequent 90 days.
- **Single Extension (Exceptional Cases Only):** If the employee demonstrates substantial progress but external project disruptions prevented verification of one deliverable, HRBP and the Department Head may approve a single 30-day extension.
- **Unsuccessful Completion:** If the employee fails to achieve the required performance standards by Day 60, EKA Tech initiates structured separation in compliance with the Vietnamese Labor Code and executes offboarding procedures under `HR-OFF-001`.

---

## 6. Appeals and Record Retention

Employees disputing factual accuracy or procedural fairness in a calibrated rating or PIP decision may file a written appeal to the Head of HRBP within 10 business days. An independent panel (neutral senior HR lead and peer-division director) issues a written decision within 15 business days. All performance records, calibration minutes, and PIP documentation are retained securely in EKA HRM for 5 years under `hr` and `management` access controls.
````

---

## 3. `FIN-SAL-001_v2`

- **Item ID:** `FIN-SAL-001_v2` ([FIN-SAL-001_v2.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/finance/FIN-SAL-001_v2.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: docx`
- **Version:** `2`
- **Effective date:** `2026-01-01`
- **ACL:** `["finance"]`
- **Content SHA-256:** `c684f2c045397103eca7189c08f7dd0cad61ad751c43aece0089f758b625c414`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** §3.1: Đổi công thức sang `Lương gộp bình quân tháng × Hệ số xếp loại KPI × Hệ số hoàn thành mục tiêu công ty × Tỷ lệ thời gian làm việc đủ điều kiện` (không chia thêm 365).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: FIN-SAL-001
title: "Khung bậc lương giả lập và chu kỳ xét thưởng EKA Tech"
language: vi
group_slugs: ["finance"]
version: 2
effective_from: "2026-01-01"
target_format: docx
fixture_kind: standard
length_exception_reason: null
---

# Khung bậc lương giả lập và chu kỳ xét thưởng EKA Tech (Phiên bản 2.0)

**Mã tài liệu:** FIN-SAL-001  
**Phiên bản:** 2.0 (Thay thế phiên bản 1.0 hiệu lực từ 01/01/2025)  
**Ngày hiệu lực:** 01/01/2026  
**Đơn vị ban hành:** Phòng Tài chính – Kế toán phối hợp Phòng Nhân sự, EKA Tech  
**Phạm vi truy cập:** Nội bộ nhóm Tài chính (`finance`)

> **Tuyên bố dữ liệu mẫu giả lập:** Mọi dải khung bậc L1–L6, hệ số thưởng KPI và quỹ đãi ngộ trong tài liệu này là **khung bậc lương mẫu giả lập** (synthetic corporate policy bands) của EKA Tech, hoàn toàn không chứa thông tin thu nhập thực tế của bất kỳ cá nhân có thật nào.

## 1. Mục đích, phạm vi và tóm tắt thay đổi năm 2026

### 1.1 Mục đích ban hành phiên bản 2.0
Nhằm gắn kết chính sách đãi ngộ với hiệu suất cá nhân và lộ trình thăng tiến, Công ty Cổ phần Công nghệ EKA Tech (**EKA Tech**) ban hành phiên bản 2.0 áp dụng từ ngày 01/01/2026 cho toàn thể nhân viên chính thức. Bản cập nhật nâng cấp dải khung bậc L1–L6 giả lập, bổ sung cơ chế thưởng hiệu suất theo KPI từ 0 đến 2 tháng lương chi trả vào tháng 1, và mở rộng chu kỳ xét điều chỉnh lương thành hai kỳ gồm tháng 4 và tháng 10.

### 1.2 So sánh thay đổi trọng yếu so với Phiên bản 1.0

| Hạng mục chính sách | Phiên bản 1.0 (2025) | Phiên bản 2.0 (2026) | Ghi chú |
|---|---|---|---|
| Khung bậc lương giả lập | Bậc L1–L6 mặt bằng 2025 | Khung bậc L1–L6 giả lập nâng cấp 2026 | Áp dụng cả nhánh Chuyên gia & Quản lý |
| Thưởng hiệu suất theo KPI | Chưa chuẩn hóa khung thưởng KPI | 0–2 tháng lương theo KPI, chi trả tháng 1 | Tách biệt hoàn toàn với lương tháng 13 |
| Lương tháng 13 cố định | 100% lương gộp tháng 12 | Duy trì 100% lương gộp tháng 12 | Tính pro-rata nếu dưới 12 tháng |
| Chu kỳ xét điều chỉnh lương | 1 lần/năm vào tháng 4 | Tháng 4 (định kỳ) và tháng 10 (thăng bậc) | Kỳ tháng 10 chỉ xét trường hợp thăng bậc |

## 2. Khung bậc lương L1–L6 giả lập năm 2026

### 2.1 Bảng khung bậc L1–L6 giả lập
Hệ thống chức danh EKA Tech chuẩn hóa sáu cấp bậc từ **L1 đến L6** cho cả nhánh Chuyên gia độc lập và nhánh Quản lý (đơn vị: triệu VND/tháng, dữ liệu mẫu giả lập):

| Cấp bậc giả lập | Nhánh Chuyên gia / Nhánh Quản lý | Mức tối thiểu (Triệu VND) | Mức trung vị (Triệu VND) | Mức tối đa (Triệu VND) |
|---|---|---|---|---|
| L1 | Associate Engineer / Junior Specialist | 13,5 | 17,0 | 20,5 |
| L2 | Software Engineer / Specialist | 20,0 | 26,5 | 33,0 |
| L3 | Senior Engineer / Senior Specialist | 33,0 | 44,0 | 55,0 |
| L4 | Staff Engineer / Team Manager | 52,0 | 66,0 | 80,0 |
| L5 | Principal Engineer / Senior Manager | 76,0 | 95,0 | 114,0 |
| L6 | Distinguished Architect / Director | 110,0 | 138,0 | 166,0 |

### 2.2 Nguyên tắc định vị trong dải lương (Compa-Ratio)
Phòng Nhân sự và Tài chính định vị thu nhập theo tỷ lệ so với mức trung vị (Compa-ratio): mức 80%–92% dành cho nhân sự mới tuyển hoặc mới thăng bậc; mức 93%–107% dành cho nhân sự đạt chuẩn ổn định; và mức 108%–120% dành cho nhân sự có năng lực chuyên sâu vượt trội hoặc nắm giữ kỹ năng khan hiếm chiến lược.

## 3. Chính sách thưởng hiệu suất KPI và lương tháng 13

### 3.1 Thưởng hiệu suất theo KPI từ 0–2 tháng lương chi trả tháng 1
Từ năm tài chính 2026, bên cạnh lương tháng 13 cố định, EKA Tech áp dụng **thưởng hiệu suất theo KPI từ 0 đến 2 tháng lương**, được chi trả tập trung vào **tháng 1** hàng năm sau khi hoàn tất kỳ đánh giá cuối năm. Công thức tính: `Thưởng KPI = Lương gộp bình quân tháng × Hệ số xếp loại KPI × Hệ số hoàn thành mục tiêu công ty × Tỷ lệ thời gian làm việc đủ điều kiện`, trong đó `Lương gộp bình quân tháng` là mức lương gộp bình quân tháng (không phải tổng lương cả năm), `Hệ số xếp loại KPI` lấy theo bảng bên dưới (`0; 0,5; 1,0; 1,5; 2,0`), `Hệ số hoàn thành mục tiêu công ty` là hệ số không có đơn vị theo quy định công ty, và `Tỷ lệ thời gian làm việc đủ điều kiện` là tỷ lệ không có đơn vị từ `0` đến `1` (tính bằng số ngày làm việc đủ điều kiện trên tổng số ngày làm việc tiêu chuẩn tương ứng của năm đánh giá, không chia thêm cho 365).

| Xếp loại KPI cuối năm | Tỷ lệ phân bổ mục tiêu | Hệ số thưởng hiệu suất | Ghi chú quản trị |
|---|---|---|---|
| Không đạt (Below Expectations) | 0% – 5% | 0,0 tháng lương | Lập kế hoạch cải thiện hiệu suất (PIP) |
| Cần cải thiện (Partially Meets) | 10% – 15% | 0,5 tháng lương | Theo dõi kèm cặp trong quý I |
| Đạt yêu cầu (Meets Expectations) | 55% – 65% | 1,0 tháng lương | Hoàn thành 100% chỉ tiêu giao |
| Vượt mục tiêu (Exceeds Expectations) | 15% – 20% | 1,5 tháng lương | Tạo kết quả vượt phạm vi vai trò |
| Xuất sắc (Outstanding) | 5% – 10% | 2,0 tháng lương | Thẩm định bởi Hội đồng Hiệu chuẩn |

### 3.2 Điều kiện chi trả thưởng tháng 1 và duy trì lương tháng 13
Nhân viên nhận thưởng hiệu suất KPI cần có tối thiểu 03 tháng làm việc chính thức trong năm đánh giá, không bị kỷ luật từ mức khiển trách trở lên và còn đang làm việc chính thức (chưa nộp đơn nghỉ việc) tại thời điểm chi trả tháng 1. Lương tháng 13 cố định (100% lương gộp tháng 12 cho nhân viên đủ năm) vẫn được trích trước hàng tháng và chi trả độc lập; cả hai khoản đều chịu khấu trừ thuế TNCN đúng quy định pháp luật.

## 4. Chu kỳ xét điều chỉnh lương tháng 4 và tháng 10

### 4.1 Hai kỳ xét điều chỉnh lương trong năm
Phiên bản 2.0 quy định hai đợt xét điều chỉnh lương cố định hàng năm:
1. **Kỳ tháng 4 (Xét điều chỉnh định kỳ toàn công ty):** Áp dụng cho toàn thể nhân viên chính thức đủ tối thiểu 06 tháng thâm niên tính đến 31/03, bao gồm tăng lương theo hiệu suất (Merit Increase), điều chỉnh thị trường và thăng bậc thường niên. Hiệu lực từ ngày 01 tháng 04.
2. **Kỳ tháng 10 (Kỳ giữa năm dành riêng cho trường hợp thăng bậc):** Chỉ áp dụng cho nhân sự đã chứng minh năng lực ổn định ở bậc kế tiếp tối thiểu 02 quý liên tiếp và có hồ sơ thăng bậc (Promotion Packet) được Hội đồng Chuyên môn phê duyệt. Hiệu lực từ ngày 01 tháng 10 và không mở rộng tăng lương đại trà cho các trường hợp không thăng bậc.

### 4.2 Khống chế ngân sách và biên độ thăng bậc
Tổng quỹ điều chỉnh của cả kỳ tháng 4 và tháng 10 phải nằm trong hạn mức ngân sách đã khóa ngày 15 tháng 11 năm trước (`FIN-BUD-001`). Mức tăng lương khi thăng bậc thông thường từ 10% đến 18%, bảo đảm mức thu nhập mới tối thiểu bằng mức sàn của cấp bậc mới trong bảng L1–L6 giả lập.

## 5. Kiểm soát nội bộ, bảo mật và ngoại lệ

### 5.1 Phân tách nhiệm vụ và xử lý ngoại lệ
Toàn bộ dữ liệu khung bậc, kết quả hiệu chuẩn KPI và danh sách thăng bậc tháng 4 / tháng 10 thuộc quyền truy cập giới hạn nhóm `finance`. Quy trình giải ngân tách biệt chặt chẽ giữa Phòng Nhân sự (xác nhận biến động, KPI), Kế toán tiền lương (kiểm toán số liệu, thuế) và Giám đốc Tài chính (duyệt lệnh chuyển khoản). Mọi đề xuất điều chỉnh ngoài kỳ tháng 4 và tháng 10 phải có chữ ký đồng thuận của Giám đốc Nhân sự, CFO và Tổng Giám đốc.
````

---

## 4. `FIN-PRC-002_v1`

- **Item ID:** `FIN-PRC-002_v1` ([FIN-PRC-002.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/finance/FIN-PRC-002.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["finance"]`
- **Content SHA-256:** `cd8a53c55db1a153654b3403027ae64116db7a1d81b509365fe6e80c6329104c`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** §3.2: Sửa công thức khấu hao tổng quát `(acquisition_cost - approved_residual_value) / useful_life_months` và làm rõ `$2,500` chỉ áp dụng cho Leasehold Improvements.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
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
Tangible assets with a single-unit acquisition cost (including non-refundable taxes and direct setup charges) of **$1,000 USD or more** and an expected useful life exceeding 12 months are capitalized on EKA Tech's balance sheet as Fixed Assets. For purchases denominated in VND or other currencies, convert to USD at the corporate Treasury rate effective on the asset recognition date using exact decimal arithmetic (avoiding binary floating-point rounding) and compare the **unrounded** converted USD amount against the $1,000 threshold (exactly $1,000.00 qualifies if useful life exceeds 12 months; 25,000,000 VND is only an illustrative equivalent at 25,000 VND/USD, not an independent threshold). Rounding to two decimal places (`ROUND_HALF_UP`) applies only for display in policies and financial reports and never changes capitalization classification. Peripherals, cables, keyboards, headsets, and minor office fixtures costing under $1,000 per unit (or with a useful life of 12 months or less) are expensed immediately to departmental OpEx upon receipt, though trackable IT peripherals above $250 remain logged in the IT inventory register for theft prevention.

### 3.2 Straight-Line Depreciation Schedule
Capitalized hardware and office assets are depreciated using the straight-line method beginning in the month the asset is placed into service, assuming zero residual salvage value unless otherwise approved by the Finance Controller. Standard useful-life schedules are strictly enforced as follows:

| Asset Category | Typical Examples | Capitalization Threshold | Depreciation Period | Monthly Straight-Line Rate |
|---|---|---|---|---|
| Laptops & Personal Workstations | MacBook Pro, ThinkPad, Linux workstations, tablets | >= $1,000 per unit | 36 months (3 years) | 2.78% / month |
| Servers & Core Network Gear | Rack servers, enterprise firewalls, core switches | >= $1,000 per unit | 48 months (4 years) | 2.08% / month |
| Office Furniture & Fixtures | Ergonomic desks, task chairs, conference tables, cabinets | >= $1,000 per unit/set | 60 months (5 years) | 1.67% / month |
| Audio-Visual & Office Appliances | Conference room displays, projectors, commercial printers | >= $1,000 per unit | 48 months (4 years) | 2.08% / month |
| Leasehold Improvements | Partition build-outs, structured cabling, access doors | >= $2,500 per project | Shorter of 60 months or remaining lease term | Varies by lease term |

Consistent with this table, EKA Tech enforces a standard depreciation period of 36 months for laptops and 60 months for office furniture across all corporate subsidiaries. The monthly rates shown in the table (2.78%, 2.08%, and 1.67%) are rounded two-decimal display figures only (illustrative of the default zero-residual case); actual depreciation is computed from the exact straight-line formula `(acquisition_cost - approved_residual_value) / useful_life_months` (which simplifies to `acquisition_cost / useful_life_months` when `approved_residual_value = 0`) rather than using the rounded display percentage as an authoritative multiplier. The $2,500 per-project threshold in the table applies specifically to Leasehold Improvements, not as a general capitalization threshold across other asset categories. Any deviation from these useful lives requires written authorization from the Finance Controller and disclosure in annual financial statement footnotes.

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
````

---

## 5. `ENG-DR-001_v1`

- **Item ID:** `ENG-DR-001_v1` ([ENG-DR-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/engineering/ENG-DR-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: docx`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["engineering"]`
- **Content SHA-256:** `a60d71e33b6b8dc918c83f842618b07ac332edf8d8ca2db23c393c691bb0f178`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** §2 & §2.1: Phân tách `T_disaster` (đo realized RPO, acceptance boundary <=15 phút) với `T_DR_activate`/`T_declare` (đo RTO: `T_DR_activate + 60m` / `+ 8h`, không dùng để nới RPO).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: ENG-DR-001
title: "Disaster Recovery, RPO/RTO Targets and Failover Drill Guide"
language: en
group_slugs: ["engineering"]
version: 1
effective_from: "2026-01-01"
target_format: docx
fixture_kind: standard
length_exception_reason: null
---

# ENG-DR-001: Disaster Recovery, RPO/RTO Targets and Failover Drill Guide

**Document Code:** ENG-DR-001  
**Owner:** Site Reliability Engineering & Cloud Infrastructure (EKA Tech)  
**Scope:** All production compute clusters, PostgreSQL databases, object storage buckets, Redis caches, and DNS/ingress routing operated across primary region `ap-southeast-1` (Singapore) and warm disaster recovery region `ap-northeast-1` (Tokyo).  
**Related Policies:** ENG-INC-004 (Incident Response and On-Call Playbook), ENG-DB-001 (PostgreSQL Schema Migration, Locking and Backup Standard), ENG-DEP-002 (Production Deployment and Release Runbook), ENG-OBS-001 (Monitoring, Logging and Alerting Standard).

## 1. Purpose and Disaster Classification

This guide establishes EKA Tech's Recovery Point Objective (RPO) and Recovery Time Objective (RTO) commitments by service criticality tier, documents the technical failover architecture between `ap-southeast-1` and `ap-northeast-1`, and specifies the mandatory quarterly game-day drill cadence required to prove recoverability under real operational pressure.

A **Disaster Event** is distinct from a localized single-AZ pod crash or single-service software bug. Disaster Recovery (DR) activation is reserved for catastrophic infrastructure loss—such as prolonged multi-AZ outage in `ap-southeast-1`, irreparable corruption of the primary PostgreSQL cluster, regional network blackhole, or regional cloud control-plane unavailability exceeding 20 minutes with no provider ETA.

## 2. Service Criticality Tiers and RPO/RTO Targets

Every production microservice and data store must register an explicit DR tier in `catalog-info.yaml`. `MGT-BCP-001` governs corporate crisis declaration, coordination, and business recovery, and its Crisis Tiers are assigned independently of the technical Service DR Tiers below (Crisis Tier-1 is not automatically equivalent to Service DR Tier-1). Because the two plans have separate scopes and start events (for DR: `T_disaster` at primary region failure for realized RPO and formal `DR-ACTIVATE` / `T_declare` for RTO; for BCP: formal crisis declaration), compute each plan's absolute deadline from its own start event rather than blindly taking `min(RTO_BCP, RTO_DR)`. Where both plans measure the same service or dataset and the same recovery outcome, satisfy all commitments simultaneously by meeting the earliest applicable deadline; BCP RTO targets never relax technical DR requirements. Recovery budgets are enforced strictly by tier:

| DR Service Tier | Representative EKA Tech Services | RPO Target (Max Data Loss) | RTO Target (Max Downtime) | Replication Topology | DR Verification Cadence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tier-1 (Mission Critical)** | `auth-gateway`, `rag-api`, primary PostgreSQL (`documents`, ACLs, published chunks), Envoy global ingress | **15 minutes** | **1 hour** (`60 minutes`) | Warm standby in `ap-northeast-1` + continuous async WAL shipping (<60s lag) + S3 CRR | **Quarterly game-day drill** (full failover) |
| **Tier-2 (Business Important)** | `doc-parser`, `embed-worker`, `admin-console`, asynchronous ingestion queues, usage billing aggregator | **4 hours** | **8 hours** | Pilot-light cluster + 4-hour snapshot replication + rebuildable stateless workers | **Quarterly game-day drill** (staged recovery) |
| **Tier-3 (Internal / Analytical)** | Internal BI warehouse sync, offline evaluation dashboards, staging synthetic generators | **24 hours** | **48 hours** | Cold backup restore from daily S3 encrypted archive | Semi-annual tabletop & restore check |

### 2.1 Interpreting RPO and RTO Measurements

For Tier-1 PostgreSQL, under 60 seconds is the normal WAL-shipping lag target. Lag above 3 minutes triggers the early warning `DR-LAG-101` for WAL or S3 CRR. The 15-minute RPO is the realized RPO acceptance boundary (aligned with drill pass criteria) measured at failure (`T_disaster`); any stricter operational goal below 15 minutes is an operational target rather than the acceptance boundary.

- **Recovery Point Objective (RPO):** Measured as the elapsed time between the last durable committed transaction replicated safely into `ap-northeast-1` and the exact timestamp of the primary region failure (`T_disaster`). Never use the `DR-ACTIVATE` (`T_declare`) timestamp to recalculate or relax RPO. For **Tier-1 services**, asynchronous WAL shipping plus cross-region S3 replication must keep realized RPO strictly within **15 minutes** (operational alert fires early at 3 minutes lag, code `DR-LAG-101`). For **Tier-2 services**, state checkpointing guarantees maximum loss of **4 hours**.
- **Recovery Time Objective (RTO):** Measured from the formal `DR-ACTIVATE` (`T_declare`) declaration timestamp until the promoted `ap-northeast-1` region passes synthetic multi-tenant health verification and serves live production traffic (`5xx < 0.5%`, `p95 < 800ms`). Total incident downtime from `T_disaster` is tracked separately from the formal RTO measured from `T_DR_activate`. **Tier-1 RTO is 1 hour (60 minutes)**; **Tier-2 RTO is 8 hours** (Tier-1 RTO deadline = `T_DR_activate + 60 minutes`; Tier-2 RTO deadline = `T_DR_activate + 8 hours`).

## 3. Regional Failover Architecture (`ap-southeast-1` -> `ap-northeast-1`)

### 3.1 Compute and Stateless Service Layer

The DR Kubernetes cluster (`eks-eka-dr-ap-northeast-1`) runs continuously in **warm standby** mode at 25% of baseline Tier-1 pod capacity with pre-pulled immutable OCI images synchronized automatically whenever `ENG-DEP-002` completes a production promotion. During failover, Cluster Autoscaler and Karpenter scale Tier-1 deployments from 25% to 100% capacity within 6 minutes.

### 3.2 Data Layer and Split-Brain Prevention

1. **PostgreSQL Warm Replica:** `pg-dr-standby.ap-northeast-1` continuously replays WAL segments from the primary cluster and falls back to cross-region S3 `pgBackRest` archives (`ENG-DB-001`) if direct streaming breaks.
2. **Object Storage (Documents & Artifacts):** Bucket `eka-prod-documents-ap-southeast-1` uses S3 Cross-Region Replication (CRR) with Replication Time Control (RTC) targeting `99.99%` object replication within **15 minutes** into `eka-prod-documents-ap-northeast-1`.
3. **Fencing Against Split-Brain (`DR-FENCE-502`):** Before promoting `pg-dr-standby` to read-write primary, the failover orchestrator executes mandatory fencing—revoking primary ingress DNS routes, applying an emergency VPC NACL deny rule on the primary database subnet (if reachable), and incrementing the global fencing epoch token in the neutral multi-region coordination store. Promoting the DR database without confirmed fencing is blocked (`DR-FENCE-502`) to prevent divergent writes if `ap-southeast-1` recovers mid-failover.

### 3.3 DNS Routing and TTL Hygiene

External endpoints (`api.eka.tech`, `app.eka.tech`) are fronted by Route 53 latency/health-checked records configured with a strict **60-second TTL**. Automated health checks probe `/health/ready` from three independent regions every 10 seconds, preventing stale client DNS caches from dragging out the 1-hour Tier-1 RTO window.

## 4. Step-by-Step Regional Failover Runbook

Activation of a full regional failover requires joint authorization from the **Incident Commander (`ENG-INC-004`)** and **VP of Engineering (or CTO)** logged in the active `SEV-1` war room.

### 4.1 Phase 1 — Declare DR and Fence Primary (T+0 to T+10 min)

```bash
eka-dr declare \
  --incident "$SEV1_INCIDENT_ID" \
  --from-region ap-southeast-1 \
  --to-region ap-northeast-1 \
  --tier tier-1 \
  --authorize-token "$EXEC_APPROVAL_TOKEN"
```

This command records `T_declare`, activates the `#inc-*` DR timeline tracker, fences primary region write ingress, and captures the exact last replicated LSN (`pg_last_wal_replay_lsn()`) to measure realized RPO.

### 4.2 Phase 2 — Promote Database and Scale Compute (T+10 to T+30 min)

```bash
eka-dr promote-db \
  --target-region ap-northeast-1 \
  --verify-fence \
  --max-rpo-minutes 15

eka-dr scale-compute \
  --target-region ap-northeast-1 \
  --tier tier-1 \
  --capacity-percent 100
```

Once `pg-dr-standby` opens for read-write traffic, `eka-dr` updates HashiCorp Vault dynamic database endpoints in `ap-northeast-1`, flushes stale Redis session prefixes, and scales `auth-gateway` and `rag-api` to 100% production replica counts.

### 4.3 Phase 3 — Synthetic Verification and DNS Cutover (T+30 to T+50 min)

Before shifting live customer traffic, the Operations Lead runs the full Tier-1 verification suite against the private DR ingress endpoint (`dr-verify.internal.eka.tech`), confirming authentication, ACL document isolation, hybrid search accuracy, and write persistence. Upon green verification, execute DNS traffic shift:

```bash
eka-dr cutover-dns \
  --target-region ap-northeast-1 \
  --weight 100 \
  --verify-ssl
```

Confirm live production traffic flows cleanly to `ap-northeast-1` before `T+60 min` (meeting the **1-hour Tier-1 RTO**).

### 4.4 Phase 4 — Tier-2 Recovery (`Within 8 Hours`)

After Tier-1 services stabilize for 30 minutes, Platform Engineering triggers staged recovery of **Tier-2** services (`doc-parser`, `embed-worker`, `admin-console`) from the most recent 4-hour checkpoint (`eka-dr scale-compute --tier tier-2`), replaying pending document ingestion jobs from the replicated dead-letter/pending manifest table within the **8-hour Tier-2 RTO**.

## 5. Quarterly Game-Day Failover Drills

Written DR plans decay rapidly as microservices, IAM policies, and database extensions evolve. Therefore, EKA Tech conducts mandatory **quarterly game-day drills** (scheduled on the second Thursday of Q1, Q2, Q3, and Q4, alternating between shadow-traffic failover and live-region evacuation).

### 5.1 Quarterly Drill Scope and Success Criteria

1. **Q1 & Q3 (Live Staging-Mirror / Shadow Production Game-Day):** Exercises complete automated scripts (`eka-dr declare`, database fencing, promotion, compute autoscaling, and synthetic traffic replay) using isolated production-scale datasets without customer downtime.
2. **Q2 & Q4 (Controlled Production Region Evacuation):** Shifts live production traffic from `ap-southeast-1` to `ap-northeast-1` for a 2-hour soak window during low-traffic hours (`Sunday 02:00–04:00 ICT`), followed by controlled failback once replication re-syncs.
3. **Pass Criteria:** Realized **Tier-1 RPO <= 15 minutes**, realized **Tier-1 RTO <= 60 minutes**, realized **Tier-2 RPO <= 4 hours**, realized **Tier-2 RTO <= 8 hours**, zero cross-tenant ACL regressions, and zero manual ad-hoc console edits outside Terraform/CLI scripts.

### 5.2 Failback Procedure

Never fail back immediately to a newly recovered primary region. After `ap-southeast-1` stability is confirmed by the cloud provider for at least 24 hours, SRE re-initializes `ap-southeast-1` PostgreSQL as a streaming replica of `ap-northeast-1` (`pg_basebackup` + WAL catchup), drains S3 reverse replication until zero delta remains, and executes a planned zero-data-loss switchover during a scheduled maintenance window.

## 6. DR Error Codes and Compliance Reporting

| Error Code | Condition | Required Engineering Action |
| :--- | :--- | :--- |
| `DR-LAG-101` | Tier-1 PostgreSQL WAL or S3 CRR lag > 3 min (approaching 15-min RPO) | Page SRE/DB On-Call (`SEV-2`); throttle batch backfills immediately |
| `DR-FENCE-502` | Attempted DB promotion without verified primary fencing | Halt promotion; manually verify primary VPC NACL and Route 53 detachment |
| `DR-FO-501` | Tier-1 failover script failed verification or exceeded 45-min warning mark | Engage Incident Commander and Cloud Infrastructure Lead for manual override |
| `DR-DRILL-601` | Quarterly game-day drill breached RPO/RTO target or missed quarter window | Mandatory blameless postmortem within 48 hours (`ENG-INC-004`) + repeat drill within 30 days |

Signed quarterly game-day drill reports—capturing exact measured RPO, RTO, command transcripts, and remediation tickets—are archived in `s3://eka-prod-audit/dr-drills/` for 3 years to satisfy enterprise customer due-diligence questionnaires and ISO 27001 business continuity audits.
````

---

## 6. `MGT-BCP-001_v1`

- **Item ID:** `MGT-BCP-001_v1` ([MGT-BCP-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/management/MGT-BCP-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["management"]`
- **Content SHA-256:** `62495c34c6a204124227752b4f66372fa980b15edd6b78d69065e72d6067d30a`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** §2: Phân biệt Command Center Activation SLA với BCP RTO; chốt BCP RTO tính từ formal crisis declaration (quyết định bổ sung), RPO đo từ failure, và lấy deadline tuyệt đối sớm hơn khi trùng service/outcome.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: MGT-BCP-001
title: "Executive Business Continuity and Crisis Communication Plan"
language: en
group_slugs: ["management"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Executive Business Continuity and Crisis Communication Plan

**Document Control:** `MGT-BCP-001` | **Version:** 1.0 | **Effective Date:** January 1, 2026 | **Owner:** Chief Operating Officer & Chief Information Security Officer | **Audience:** Executive Management (`management`)

## 1. Purpose, Scope, and Resilience Mandate

This Executive Business Continuity and Crisis Communication Plan (`MGT-BCP-001`) establishes EKA Tech's formal command architecture, recovery service levels, external messaging controls, and readiness testing cadence for high-impact operational, cybersecurity, legal, or physical disruptions. Because enterprise clients rely on EKA Tech for mission-critical knowledge retrieval and compliance governance, leadership must execute coordinated response protocols rapidly and without improvised messaging.

The plan applies across all EKA Tech corporate offices, multi-region cloud production environments, executive leadership functions, and Tier-A sub-processors supporting core platform availability. Routine software defects and isolated customer support escalations remain governed by standard Site Reliability Engineering (SRE) runbooks unless upgraded to a formal corporate crisis under the severity criteria below.

### 1.1 Strategic Continuity Objectives

1. **Life Safety and Personnel Welfare First:** In any physical facility disruption, natural disaster, or civil emergency, confirming employee safety and activating remote work contingencies take precedence over commercial system restoration.
2. **Rapid Executive Mobilization:** EKA Tech guarantees formal crisis command center activation within 60 minutes of declaring any Severity-1 (SEV-1) or Tier-1 corporate crisis event.
3. **Single-Voice External Integrity:** All public communications, customer security advisories, media responses, and regulatory disclosures flow through a single verified approval chain to prevent contradictory statements or premature legal admissions.
4. **Continuous Readiness Verification:** Continuity capabilities are validated proactively through mandatory quarterly tabletop exercises rather than assumed from static binder documentation.

## 2. Crisis Classification and Recovery Service Objectives

EKA Tech classifies operational disruptions into three corporate crisis tiers based on customer blast radius, data confidentiality exposure, financial materiality, and regulatory reporting obligations. Only the Chief Executive Officer, Chief Operating Officer, Chief Technology Officer, or Chief Information Security Officer may formally declare or downgrade a Tier-1 or Tier-2 corporate crisis.

| Crisis Tier | Defining Trigger Conditions | Command Center Activation SLA | Target Recovery Time Objective (RTO) | Target Recovery Point Objective (RPO) | Executive Incident Commander |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Tier-1 (Critical / SEV-1) | Multi-tenant production outage > 30 min, confirmed unauthorized data disclosure, ACL bypass incident, ransomware, or catastrophic headquarters loss | Within 60 minutes of declaration | <= 4 hours (core retrieval & auth) | <= 15 minutes (transactional DB & ACL index) | Chief Operating Officer (CEO oversight) |
| Tier-2 (High / SEV-2) | Single-region degradation > 2 hours, critical third-party LLM/cloud provider outage, major payroll/ERP failure, or credible public reputational threat | Within 2 hours of declaration | <= 8 hours | <= 1 hour | VP Engineering or Functional VP |
| Tier-3 (Localized / SEV-3) | Isolated customer connector failure, non-production environment outage, or localized office utility disruption without customer SLA breach | Virtual triage within 4 hours | <= 24 hours | <= 4 hours | On-Call Engineering Lead / Operations Manager |

The table classifies corporate crises independently of Engineering's technical Service DR Tiers under `ENG-DR-001` (Crisis Tier-1 does not automatically imply Service DR Tier-1). Command Center Activation SLA is distinct from BCP RTO. Each plan has its own scope, start event, and accountability: BCP RTO is measured from the formal crisis declaration timestamp (a supplemental rule of this simulated policy), technical DR RTO is measured from formal `DR-ACTIVATE` under `ENG-DR-001`, and RPO is measured from the corresponding failure timestamp to the recovery point rather than from activation/declaration. Compute each absolute deadline from its respective start event rather than simply taking `min(RTO_BCP, RTO_DR)`. Where both plans apply to the same service or dataset and measure the same recovery outcome, satisfy both commitments simultaneously by meeting the earlier absolute deadline; corporate BCP targets never relax technical DR recovery limits.

### 2.1 Crisis Command Center Activation Protocol

Upon declaration of a Tier-1 crisis, the Executive Crisis Coordinator triggers the automated out-of-band alerting bridge (independent of EKA Tech's primary corporate identity and chat infrastructure in case primary credentials are compromised). The virtual and physical crisis command center must reach full operational activation within 60 minutes, staffed by the following core Executive Crisis Team (ECT) roles:

- **Executive Incident Commander (COO):** Chairs command calls, arbitrates cross-functional resource reallocations, approves recovery trade-offs, and maintains the live Executive Situation Log.
- **Technical Recovery Lead (CTO / VP Engineering):** Directs engineering war rooms, cloud failover execution, forensic snapshotting, and service restoration verification.
- **Security & Forensic Lead (CISO):** Leads containment, credential rotation, evidence preservation, root-cause scoping, and liaison with external incident response retainers.
- **Legal & Regulatory Lead (General Counsel):** Evaluates contractual SLA remedies, Data Processing Agreement breach clocks (including the 72-hour notification window), cyber-insurance notice requirements, and statutory filings.
- **Communications & Customer Trust Lead (VP Marketing / Customer Success):** Drafts internal updates, customer status bulletins, executive talking points, and press holding statements.

During active Tier-1 response, the ECT convenes synchronized 15-minute command briefings every two hours until containment is confirmed, transitioning to twice-daily executive checkpoints during full remediation and post-incident recovery.

## 3. Business Continuity and Technical Failover Architecture

To satisfy Tier-1 RTO and RPO commitments, EKA Tech maintains active-passive multi-availability-zone production clusters with encrypted cross-region point-in-time database replication. Critical authentication directories, customer Access Control Lists, document storage buckets, and vector/lexical index snapshots are backed up continuously to immutable, air-gapped object vaults protected by hardware-enforced retention locks.

### 3.1 Continuity of Core Corporate Functions

Beyond production SaaS infrastructure, EKA Tech preserves continuity for four non-engineering corporate functions during prolonged disruptions:

1. **Finance and Treasury Operations:** Dual-bank disbursement authority, offline encrypted payroll rosters, and pre-authorized emergency liquidity credit lines allow payroll and Tier-A cloud infrastructure invoices to clear uninterrupted for up to 30 calendar days.
2. **Customer Support and Enterprise Tamponade:** Follow-the-sun support routing shifts ticket queues automatically between domestic operations and APAC regional staff using an independent helpdesk identity fallback.
3. **Corporate Access and Endpoint Continuity:** Pre-provisioned hardware security keys and zero-trust VPN fallback profiles ensure the Executive Crisis Team can access forensic tools and out-of-band communication channels even if primary SSO experiences an outage.
4. **Key Personnel Succession:** Every ECT primary member designates a trained named deputy who participates in quarterly drills and holds pre-vetted administrative credentials held in break-glass vaults.

## 4. Crisis Communication Governance and Approval Controls

Unmanaged communication during a crisis frequently amplifies reputational, legal, and contractual damage far beyond the underlying technical incident. EKA Tech enforces strict channel discipline and mandatory executive sign-off across all stakeholder audiences.

### 4.1 External Press Statements and Mandatory Dual Approval

All external press statements, media interviews, social media advisories, public blog post-mortems, and formal regulatory breach disclosures strictly require joint CEO + Legal approval prior to release. No employee, executive, advisor, or external public relations agency is authorized to issue public commentary, confirm unverified root causes, speculate on financial liability, or respond off-the-record to journalists without documented written clearance from both the Chief Executive Officer and General Counsel.

Where an incident involves confirmed customer data impact, Legal coordinates individualized customer notices aligned with contractual DPA commitments while simultaneously preparing a synchronized holding statement approved by CEO + Legal in case details reach external press channels.

### 4.2 Stakeholder Communication Escalation Matrix

| Stakeholder Group | Primary Communication Owner | Approval Authority Required | Initial Notification Target | Update Cadence (Tier-1 Active) | Approved Delivery Channel |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Board of Directors | Chief Executive Officer | CEO (Legal review if security/regulatory) | Within 4 hours of Tier-1 declaration | Every 12 hours or major milestone | Encrypted executive email & Board portal |
| Affected Enterprise Customers | VP Customer Success & CISO | Legal + COO (CEO for Tier-1 breach) | Within 2 hours (outage) / per DPA clock (<= 72h for breach) | Every 2 hours (outage) / daily (remediation) | Authenticated Trust Status Page & named TAM notice |
| External Press & Public Media | Communications Lead | Joint CEO + Legal approval (mandatory) | Only upon approved release trigger | As authorized per milestone | Official EKA Tech Newsroom & designated spokesperson |
| Regulators & Data Protection Authorities | General Counsel (Legal) | Joint CEO + Legal approval | Within statutory deadline (typically <= 72 hours) | Per regulatory inquiry schedule | Official regulatory filing portal |
| All EKA Tech Employees | Chief Operating Officer & HR | COO + Legal | Within 2 hours of Tier-1 declaration | Every 8 hours during active crisis | Out-of-band internal broadcast & verified company Slack |

## 5. Readiness Testing, Quarterly Tabletop Exercises, and Audits

A continuity plan that is not regularly tested degrades rapidly as architecture, cloud topology, and personnel evolve. EKA Tech mandates structured **quarterly tabletop exercises** led jointly by the COO and CISO with mandatory attendance from all Executive Crisis Team primaries and designated deputies.

### 5.1 Annual Quarterly Tabletop Rotation Schedule

Each calendar year executes four distinct crisis scenarios so leadership validates both technical failover and executive communication discipline under realistic time pressure:

- **Q1 Exercise:** Multi-tenant cloud availability outage and regional failover simulation testing the 60-minute command center activation SLA and customer status page cadence.
- **Q2 Exercise:** Simulated cybersecurity intrusion and suspected cross-tenant ACL exposure testing forensic containment, 72-hour DPA notice drafting, and joint CEO + Legal press statement approval workflows.
- **Q3 Exercise:** Critical Tier-A third-party vendor / AI foundation model outage combined with APAC regional customer escalation.
- **Q4 Exercise:** Compounding corporate crisis combining executive impersonation/ransomware extortion and hostile media inquiry, validated alongside an annual external penetration test review.

Within ten business days following each quarterly tabletop exercise, the CISO and COO issue a formal After-Action Report (AAR) cataloging response time gaps, tool friction, updated contact trees, and binding remediation tickets tracked to closure in the Monthly Executive Risk Committee.

## 6. Post-Incident Review and Plan Maintenance

Following any real Tier-1 or Tier-2 crisis, the Executive Crisis Team conducts a blameless Post-Incident Review within five business days of service restoration. Root causes, timeline deviations, communication bottlenecks, and customer SLA credit obligations are documented and presented at the next Board Risk briefing.

This Business Continuity and Crisis Communication Plan is reviewed and re-ratified annually by the Executive Leadership Team, or immediately following any material acquisition, new regional cloud deployment, or executive team reorganization. Out-of-band contact rosters and break-glass credential audits are verified on the first business day of every quarter.
````

---

## 7. `ENG-DEP-002_v2`

- **Item ID:** `ENG-DEP-002_v2` ([ENG-DEP-002_v2.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/engineering/ENG-DEP-002_v2.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: md`
- **Version:** `2`
- **Effective date:** `2026-01-01`
- **ACL:** `["engineering"]`
- **Content SHA-256:** `031b906d4b9ba82b863e90ab13bdb5a425381731c5843d733afa229b23893436`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** G7: Giữ nguyên quy định rollback (2 cửa sổ 60s >=200 req/cửa sổ cho 5xx; 3 cửa sổ cho p95) đồng bộ bảng và §5.1.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: ENG-DEP-002
title: "Production Deployment and Release Runbook"
language: en
group_slugs: ["engineering"]
version: 2
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# ENG-DEP-002: Production Deployment and Release Runbook (Version 2)

**Document Code:** ENG-DEP-002  
**Version:** 2.0 (Effective `2026-01-01` — supersedes Version 1.0 effective `2025-01-01`)  
**Owner:** Platform Engineering & Release Operations (EKA Tech)  
**Scope:** All production backend services, ingestion workers, web applications, and database migrations deployed to `eks-eka-prd-ap-southeast-1`.  
**Related Policies:** ENG-DEP-001 (Staging Environment Deployment Runbook), ENG-INC-004 (Incident Response and On-Call Playbook), ENG-DB-001 (PostgreSQL Schema Migration, Locking and Backup Standard), ENG-OBS-001 (Monitoring, Logging and Alerting Standard).

## 1. Purpose and Summary of Version 2 Changes

This runbook defines the authoritative governance, progressive canary rollout mechanics, dual-approval controls, automated rollback thresholds, and Friday freeze policy for deploying software to the EKA Tech **production** environment. Effective `2026-01-01`, Version 2 replaces the legacy Tuesday/Thursday batch-window and manual rollback workflow defined in Version 1.

Key operational upgrades introduced in Version 2:

- **Progressive Canary Delivery:** Replaces single-step rolling updates with automated traffic shifting across **10% -> 50% -> 100%** canary stages backed by Argo Rollouts and Envoy weighted routing.
- **Dual Approval Gate:** Increases production release sign-off from 1 senior engineer to **2 approvals, including the designated service owner**.
- **Automated Rollback Guardrails:** Replaces manual 30-minute rollback targets with automated rollback completed within **10 minutes** of a trigger in Section 4.1. Canary HTTP `5xx` must exceed **0.5%** in two consecutive 60-second windows with at least 200 requests each. Core synchronous endpoint p95 latency must exceed **800ms** in three consecutive 60-second windows. The canary-stage crash and OOM triggers apply independently.
- **Continuous Weekday Delivery with Friday Freeze:** Replaces fixed Tue/Thu windows with weekday releases subject to a mandatory **Friday deploy freeze after 15:00 ICT**.

## 2. Deployment Eligibility, Freeze Windows, and Approvals

Production releases may execute Monday through Friday during normal engineering hours, provided all pre-flight checks, canary metrics templates, and dual approvals are present.

### 2.1 Mandatory Friday Deploy Freeze (`After 15:00 ICT`)

To protect weekend reliability and prevent unmonitored regressions from entering off-hours on-call shifts, a strict **Friday deploy freeze takes effect at 15:00 ICT** (`08:00 UTC`) every Friday and remains active until Monday `09:00 ICT`. No standard production rollout may be initiated or promoted past a canary pause gate after Friday `15:00 ICT`. The `eka-deploy` CLI and Argo Rollouts admission controller enforce this block automatically (`DEP-PRD-201`).

The same freeze rule applies starting at `15:00 ICT` on the last business day before any official Vietnam public holiday. Only declared `SEV-1` emergency hotfixes approved by the Incident Commander and VP of Engineering may bypass the freeze using `--break-glass-incident`.

### 2.2 Dual Approval Requirement

Every production release promotion pull request requires **2 independent approvals**, and one of those two approvers MUST be the registered **service owner** listed in `catalog-info.yaml` for the target microservice. Self-approval is disabled. Reviewers must confirm:

1. The exact immutable OCI image digest passed staging synthetic smoke checks (`ENG-DEP-001`) with zero warnings.
2. Any database migrations follow the expand-contract zero-downtime rules in `ENG-DB-001`.
3. Canary Prometheus analysis queries (`AnalysisTemplate`) cover all newly introduced API routes.

### 2.3 Production Deployment Control Matrix (Version 2)

| Control Dimension | Production Policy (`ENG-DEP-002` v2) | Enforcement Mechanism | Failure Code |
| :--- | :--- | :--- | :--- |
| Deployment Schedule | Mon–Fri continuous; **Friday deploy freeze after 15:00 ICT** | ArgoCD sync window + CLI gate | `DEP-PRD-201` |
| Minimum Approvals | **2 approvals including the service owner** | GitHub CODEOWNERS + Policy Bot | `DEP-PRD-202` |
| Canary Traffic Stages | Progressive **10% -> 50% -> 100%** traffic split | Argo Rollouts + Envoy ingress | `DEP-PRD-203` |
| Canary Bake Duration | 10 min at 10%, 15 min at 50%, full promotion at 100% | `Rollout.spec.strategy.canary` | `DEP-PRD-204` |
| Error Rate Auto-Rollback | HTTP 5xx error rate **> 0.5%** (2 consecutive 1-min intervals with ≥200 canary requests each; see Section 4.1) | Prometheus `AnalysisRun` | `DEP-PRD-205` |
| Latency Auto-Rollback | Endpoint **p95 latency > 800ms** (3 consecutive 1-min intervals on core synchronous endpoints; see Section 4.1) | Prometheus `AnalysisRun` | `DEP-PRD-206` |
| Auto-Rollback Completion SLA | Automated abort & drain within **10 minutes** | Argo Rollouts abort controller | `DEP-PRD-207` |
| Emergency Freeze Override | SEV-1 only with Incident Commander + VP Eng approval | `--break-glass-incident` | `DEP-PRD-208` |

## 3. Progressive Canary Rollout Mechanics (`10% -> 50% -> 100%`)

Production services deploy via Argo Rollouts declarative canary specifications. Traffic splitting operates at Layer 7 via the Envoy ingress gateway using weighted virtual services so canary pods receive representative live tenant requests.

### 3.1 Stage Breakdown and Bake Gates

1. **Pre-Rollout Migration Hook:** If new migrations exist, the `PreSync` Kubernetes Job runs `alembic upgrade head` under `lock_timeout=5s` and `statement_timeout=15s` before any canary traffic shifts.
2. **Canary Step 1 — 10% Traffic (10-Minute Bake):** Argo Rollouts spawns canary pods matching 10% of baseline capacity and shifts `10%` of live ingress traffic to the new revision. Every 60 seconds, the automated `AnalysisRun` queries Prometheus comparing canary `5xx` rate, `p95` latency, and pod crash counters against strict absolute thresholds.
3. **Canary Step 2 — 50% Traffic (15-Minute Bake):** If all 10 analysis intervals at 10% pass cleanly, traffic shifts automatically to `50%` for a 15-minute soak window. During this stage, downstream PostgreSQL connection utilization, Redis cache hit ratio, and retrieval worker queue latency are also evaluated.
4. **Canary Step 3 — 100% Full Promotion:** Upon passing all 15 intervals at 50%, traffic shifts to `100%` on the new revision. Stable replica pods from the prior revision remain scaled down (not deleted) for 60 minutes to enable sub-minute manual rollback if a delayed business-logic bug surfaces.

### 3.2 Initiating a Production Canary Release

After the promotion PR collects 2 approvals including the service owner, the release engineer triggers the rollout using:

```bash
eka-deploy rollout start \
  --env production \
  --service rag-api \
  --revision "$RELEASE_SHA" \
  --strategy canary-10-50-100 \
  --verify-approvals strict
```

Operators monitor live canary progression via `eka-deploy rollout watch --env production --service rag-api`, which streams step transitions, Prometheus metric values, and remaining bake timers directly in the terminal and mirrors status cards to `#eng-prod-releases`.

## 4. Automated Rollback Thresholds and 10-Minute Recovery SLA

Version 2 removes human hesitation during degraded releases by coupling canary telemetry directly to automated traffic reversion.

### 4.1 Automatic Abort Triggers

Argo Rollouts immediately aborts an active canary and shifts `100%` of production traffic back to the prior stable revision if any of the following automated conditions trigger:

- **HTTP 5xx Error Budget Breach (`DEP-PRD-205`):** Canary HTTP `5xx` responses exceed **0.5%** of canary requests across 2 consecutive 60-second evaluation windows (minimum 200 requests per window to avoid low-volume noise).
- **p95 Latency Breach (`DEP-PRD-206`):** Canary HTTP **p95 latency exceeds 800ms** across 3 consecutive 60-second evaluation windows on core synchronous endpoints (`/api/v1/query`, `/api/v1/documents`, `/api/v1/auth/*`).
- **Container Crash / OOM Instability:** More than 2 canary pod restarts or any `OOMKilled` termination within a single canary stage.

### 4.2 Rollback Completion Guarantee (`Within 10 Minutes`)

From the instant a breach condition is detected by Prometheus, the automated rollback workflow—comprising Envoy route weight reset to `0%` canary / `100%` stable, active connection draining, canary replica scale-down, and post-revert health verification—must complete within **10 minutes** (typical execution time is 90 to 180 seconds). If automated rollback fails to converge within 10 minutes (`DEP-PRD-207`), PagerDuty immediately pages the primary on-call engineer at `SEV-2` severity under `ENG-INC-004`.

### 4.3 Manual Emergency Abort Command

Operators observing an uninstrumented functional anomaly (such as garbled citation formatting or missing UI components) may manually trigger the same automated rollback path at any point during or within 60 minutes after a rollout:

```bash
eka-deploy rollout abort \
  --env production \
  --service rag-api \
  --reason "Citation anchor rendering regression reported in QA"
```

## 5. Error Code and Triage Reference

| Error Code | Condition | Automated System Behavior | Follow-Up Engineering Action |
| :--- | :--- | :--- | :--- |
| `DEP-PRD-201` | Rollout triggered after Friday `15:00 ICT` | Command blocked prior to sync | Wait until Monday `09:00 ICT` or escalate SEV-1 break-glass |
| `DEP-PRD-202` | Fewer than 2 approvals or missing service owner | GitOps merge & CLI blocked | Request approval from listed `catalog-info.yaml` service owner |
| `DEP-PRD-204` | Missing Prometheus `AnalysisTemplate` metrics | Canary halts at 10% step | Verify service metrics scrape targets in `ENG-OBS-001` |
| `DEP-PRD-205` | Canary 5xx rate > `0.5%` in 2 consecutive 60-second windows with ≥200 requests each (Section 4.1) | Auto-rollback completes within 10 minutes of trigger detection | Inspect canary trace IDs in Tempo/Loki; fix before re-promoting |
| `DEP-PRD-206` | Canary p95 latency > `800ms` on core synchronous endpoints in 3 consecutive 60-second windows (Section 4.1) | Auto-rollback completes within 10 minutes of trigger detection | Profile slow DB queries or embedding batch stalls in staging |
| `DEP-PRD-207` | Automated rollback exceeded 10-minute SLA | PagerDuty SEV-2 page fired | Manually shift Envoy weight to `stable` and open incident channel |
| `DEP-PRD-208` | Break-glass override used without SEV-1 ID | Command rejected by admission hook | Attach verified SEV-1 incident ID and VP Eng approval token |

## 6. Post-Rollback Hygiene and Audit Compliance

Whenever an automated rollback triggers (`DEP-PRD-205` or `DEP-PRD-206`), the release pipeline automatically opens a high-priority follow-up ticket linked to the failed commit SHA and blocks re-deployment of the exact same container digest. Engineers must identify the root cause, add a regression test covering the failure mode, and promote a new SHA through staging before re-entering the production canary pipeline.

All rollout events, approval signatures, Prometheus analysis snapshots, and rollback timings are archived in the immutable `eka-prod-audit` ledger for 365 days to support SOC 2 Type II change-management audits.
````

---

## 8. `ENG-INC-004_v2`

- **Item ID:** `ENG-INC-004_v2` ([ENG-INC-004_v2.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/engineering/ENG-INC-004_v2.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: md`
- **Version:** `2`
- **Effective date:** `2026-01-01`
- **ACL:** `["engineering"]`
- **Content SHA-256:** `548f9d178b597b4c1fc2c555e2b712d04c35f870e29d9667ade6a3b276d3a4a3`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** G7/G8.1: PagerDuty acknowledgment SLA <= 5 phút cho SEV-1/P1, <= 15 phút cho SEV-2; T+5/10/15 là escalation.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: ENG-INC-004
title: "Incident Response and On-Call Playbook"
language: en
group_slugs: ["engineering"]
version: 2
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# ENG-INC-004: Incident Response and On-Call Playbook (Version 2)

**Document Code:** ENG-INC-004  
**Version:** 2.0 (Effective `2026-01-01` — supersedes Version 1.0 effective `2025-01-01`)  
**Owner:** Site Reliability Engineering & Platform Operations (EKA Tech)  
**Scope:** All production infrastructure, core backend microservices, ingestion workers, AI inference gateways, and customer-facing web portals operated by EKA Tech.  
**Related Policies:** ENG-DEP-002 (Production Deployment and Release Runbook), ENG-SEC-001 (Engineering Security Incident Escalation and Vulnerability SLA Playbook), ENG-OBS-001 (Monitoring, Logging and Alerting Standard), ENG-DR-001 (Disaster Recovery, RPO/RTO Targets and Failover Drill Guide).

## 1. Purpose and Summary of Version 2 Revisions

This playbook governs production incident classification, rapid response SLAs, stakeholder communication cadences, blameless postmortem execution, and on-call compensation across EKA Tech engineering teams. Effective `2026-01-01`, Version 2 upgrades our operational commitments to align with enterprise SLA contracts signed in late 2025.

Key revisions from Version 1 (`2025-01-01`):

- **Faster SEV-1 Acknowledgment:** Tightens `SEV-1` PagerDuty acknowledgment SLA from 15 minutes down to **5 minutes** (`INC-ACK-201`).
- **Higher-Frequency Status Updates:** Requires stakeholder and status page updates every **30 minutes** during active `SEV-1` incidents (up from every 60 minutes).
- **Accelerated Blameless Postmortems:** Reduces postmortem turnaround from 5 business days to **48 hours** following incident resolution, explicitly enforcing a **blameless postmortem** methodology.
- **Formalized On-Call Stipend & Recovery:** Introduces a flat primary on-call standby stipend of **1,500,000 VND per week** (`1.5M VND/week`) plus **1 compensatory day off (comp day)** whenever a responder handles a **weekend SEV-1** incident.

## 2. Severity Matrix and Response SLAs (Version 2)

Every production anomaly impacting tenant availability, retrieval correctness, or access control isolation must be classified immediately upon declaration. A production SRE alert labeled P1 in communications is handled as SEV-1 when the production severity criteria below are met. Internal IT P1 uses the separate response SLA in `GEN-IT-001` v2.0.

| Severity | Customer & System Impact | Acknowledgment SLA | Status Update Cadence | Blameless Postmortem SLA |
| :--- | :--- | :--- | :--- | :--- |
| **SEV-1** | Full service outage, ACL/data boundary leak, or >10% API 5xx / p95 > 5s across tenants | **5 minutes** | Every **30 minutes** | Mandatory within **48 hours** |
| **SEV-2** | Partial feature loss, ingestion backlog > 2 hours, or single-region degradation | **15 minutes** | Every **60 minutes** | Mandatory within **72 hours** |
| **SEV-3** | Non-critical internal pipeline delay or isolated UI regression with documented workaround | **2 business hours** | Daily in Slack | Optional (mandatory if >2 repeats/quarter) |
| **SEV-4** | Minor visual defect or dev-tooling warning without customer visibility | **1 business day** | Jira comment only | Not required |

### 2.1 Rapid Escalation Ladder

PagerDuty enforces strict multi-tier escalation for `SEV-1` alerts:

1. **T+0 min:** Primary on-call engineer paged via mobile push, SMS, and automated voice call.
2. **T+5 min (`INC-ACK-201`):** If unacknowledged after **5 minutes**, PagerDuty simultaneously escalates to the secondary on-call engineer and posts a high-priority warning in `#eng-oncall-escalation`.
3. **T+10 min (`INC-ACK-202`):** If still unacknowledged, PagerDuty pages the Engineering Manager on duty and SRE Lead.
4. **T+15 min (`INC-ACK-203`):** Escalates to VP of Engineering for executive bridge activation.

## 3. Incident Command System (ICS) Roles

For every `SEV-1` and `SEV-2` declaration, the incident bot assigns three explicit roles inside the dedicated war-room channel (`#inc-YYYYMMDD-<id>`):

### 3.1 Incident Commander (IC)

The IC owns decision authority, time-boxes debugging hypotheses to 10-minute intervals, coordinates cross-squad specialists, and authorizes production emergency actions (such as canary aborts under `ENG-DEP-002` or regional failover under `ENG-DR-001`). The IC never runs ad-hoc diagnostic queries personally once a dedicated Operations Lead joins the bridge.

### 3.2 Operations Lead (Ops Lead)

The Ops Lead executes technical investigation, correlates recent deployment markers, inspects distributed traces in Grafana Tempo, and performs approved mitigations. All terminal mutations affecting production pods, feature flags, or database sessions must be announced in the incident channel immediately before execution (`[EXEC] ...`).

### 3.3 Communications Lead (Comms Lead)

For `SEV-1` incidents, the Comms Lead ensures internal stakeholders (`#incidents-announce`) and the public customer status portal (`status.eka.tech`) receive clear, non-speculative updates **every 30 minutes** (`INC-COM-204`). Even when no technical breakthrough has occurred since the last update, a `"Still investigating — next update in 30 minutes"` message is mandatory so customers and support teams never face radio silence.

## 4. Incident Response Workflow and Diagnostic Commands

### 4.1 Automated Incident Declaration and Telemetry Bundle

Any engineer or automated Alertmanager webhook triggers incident response via Slack or CLI:

```bash
eka-inc declare \
  --severity SEV-1 \
  --service rag-api \
  --title "Elevated 5xx and ACL filter timeout on /api/v1/query" \
  --page-comms-lead
```

Within 15 seconds, the automation opens `#inc-YYYYMMDD-<id>`, invites the primary/secondary responders, launches the Zoom/Meet war room, captures a 30-minute snapshot of recent `ENG-DEP-002` rollouts, and starts the automated 30-minute stakeholder update countdown timer.

### 4.2 Structured Mitigation Playbook

1. **Check Active Canaries First:** Run `eka-deploy rollout status --env production --all`. If any service deployed within the last 60 minutes exhibits elevated error rates, execute `eka-deploy rollout abort` immediately—do not debug forward while customers are impacted.
2. **Isolate Noisy Neighbors or Bad Traffic:** Check Envoy ingress dashboards for abusive tenant bursts or malformed batch uploads. Apply emergency per-tenant rate limits via `eka-api ratelimit set --tenant <id> --rpm 60 --ttl 30m`.
3. **Database & Dependency Health:** Inspect PostgreSQL lock waits (`pg_stat_activity` where `wait_event_type = 'Lock'`) and Redis memory eviction rates. Terminate runaway read queries exceeding `statement_timeout` safely using `pg_cancel_backend`.
4. **Security Escalation Crossover:** If logs reveal unauthorized cross-tenant data access, leaked credentials, or active exploitation, immediately invoke `ENG-SEC-001` (`eka-inc link-security --incident <id>`) and transfer legal/forensic coordination to AppSec.

### 4.3 Verification and Clean Closure

An incident moves from `Investigating` to `Monitoring` once customer-facing SLIs return within SLO thresholds (`5xx < 0.1%`, `p95 < 800ms`) for 15 consecutive minutes, and transitions to `Resolved` after 30 minutes of clean telemetry. The Comms Lead publishes the final resolution summary, and the bot opens the 48-hour blameless postmortem draft automatically.

## 5. On-Call Rotation, Stipend, and Compensatory Time Off

EKA Tech maintains a **1-week primary and secondary on-call rotation** running Monday `09:00 ICT` through the following Monday `09:00 ICT`. No engineer may be scheduled for primary rotation more than once every 4 weeks unless explicitly approved by their Engineering Manager during temporary staffing gaps.

### 5.1 On-Call Stipend (`1.5M VND/week`)

Every engineer completing a full 7-day **primary on-call shift** receives a flat standby stipend of **1,500,000 VND per week** (`1.5M VND/week`), paid automatically through monthly payroll without requiring separate overtime claim spreadsheets. Engineers serving on the **secondary (backup) rotation** receive `500,000 VND/week`. If a shift is split mid-week via PagerDuty override, the stipend prorates strictly by whole calendar days covered (`~214,286 VND/day` primary).

### 5.2 Compensatory Day Off for Weekend SEV-1

To prevent responder burnout, any primary or secondary on-call engineer who actively participates in mitigating a **weekend `SEV-1` incident** (occurring between Friday `18:00 ICT` and Monday `09:00 ICT`, or on an official Vietnam public holiday) is automatically entitled to **1 paid compensatory day off (comp day)** (`INC-COMP-209`).

- The comp day is credited automatically in the HR leave system once the Jira Incident ticket transitions to `Resolved` with verified weekend `SEV-1` timestamps.
- Responders should take their comp day within **14 calendar days** of the incident (typically the immediately following Monday or Tuesday) after coordinating handoff with their squad lead.
- Comp days granted for weekend `SEV-1` response do not deduct from the employee's statutory annual leave balance.

## 6. Blameless Postmortem Standard (`48 Hours` SLA)

Version 2 codifies a strictly **blameless postmortem** culture. Human mistakes during stressful outages are treated as symptoms of inadequate guardrails, missing automation, unclear runbooks, or noisy alerts—never as grounds for individual blame or disciplinary action.

### 6.1 48-Hour Delivery and Review Process

For every `SEV-1` incident, the Incident Commander must publish a complete **blameless postmortem within 48 hours** of incident resolution (`INC-PM-205`). For `SEV-2` incidents, the deadline is 72 hours. Drafts are created in the `Postmortems/2026/` repository via PR so peer engineers can comment inline on timeline accuracy and systemic fixes.

### 6.2 Mandatory Blameless Postmortem Template

1. **Impact Summary:** Exact start/end timestamps (ICT & UTC), duration, affected endpoints, percentage of error budget consumed (`ENG-OBS-001`), and customer tickets linked.
2. **Timeline & Detection Analysis:** Objective log of automated alerts, operator decisions, and tool outputs. Explicitly note how many minutes elapsed between trigger, alert firing, acknowledgment, and mitigation.
3. **Systemic Contributing Factors:** Technical root causes and missing guardrails (e.g., absent canary metric, unindexed query, undocumented fallback flag). Prohibits language attributing root cause to `"engineer forgot"` or `"human carelessness"`.
4. **Corrective and Preventive Actions (CAPA):** Prioritized Jira tickets (`P0` due in 7 days, `P1` due in 21 days) tracked in the Tuesday Engineering Reliability Review. A `SEV-1` postmortem is not marked closed until all `P0` actions have assigned owners and committed sprint dates.

## 7. Incident Policy Codes and Operational Health Targets

| Policy / Alert Code | Condition | Automated System / Management Action |
| :--- | :--- | :--- |
| `INC-ACK-201` | SEV-1 page unacknowledged past **5 minutes** | Escalate to secondary on-call + alert `#eng-oncall-escalation` |
| `INC-ACK-202` | SEV-1 page unacknowledged past **10 minutes** | Escalate to Engineering Manager + SRE Lead |
| `INC-COM-204` | SEV-1 status update overdue past **30 minutes** | Automated Slack ping to IC and Comms Lead every 5 min |
| `INC-PM-205` | SEV-1 blameless postmortem overdue past **48 hours** | Escalate to VP Engineering; block non-urgent feature releases for owning squad |
| `INC-COMP-209` | Weekend SEV-1 mitigation logged | Auto-grant **1 comp day** in HRIS and log `1.5M VND/week` payroll ledger |
| `INC-NOISE-210` | >2 false-positive off-hours pages in one 7-day shift | Mandatory alert tuning ticket auto-filed before next Monday handover |

SRE reviews alert hygiene, MTTA (< 5 min for SEV-1), MTTM (< 30 min for SEV-1), and responder sleep-interruption rates monthly to ensure on-call remains sustainable as EKA Tech scales.
````

---

## 9. `GEN-IT-001_v2`

- **Item ID:** `GEN-IT-001_v2` ([GEN-IT-001_v2.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/general/GEN-IT-001_v2.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: txt`
- **Version:** `2`
- **Effective date:** `2026-01-01`
- **ACL:** `["all"]`
- **Content SHA-256:** `c0a85d36f9277f50b3eaab431f899436f719bae8adc34da4b07f2363187f662c`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** G5/G7/G8: Giữ nguyên laptop 36 tháng, P1 initial response <= 30 phút (resolution 4h), hạn bàn giao thiết bị 16:00.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: GEN-IT-001
title: "Hướng dẫn hỗ trợ IT nội bộ và cấp phát laptop (Phiên bản 2.0)"
language: vi
group_slugs: ["all"]
version: 2
effective_from: "2026-01-01"
target_format: txt
fixture_kind: standard
length_exception_reason: null
---

# Hướng dẫn hỗ trợ IT nội bộ và cấp phát laptop — Phiên bản 2.0

Mã tài liệu: `GEN-IT-001` | Phiên bản: `2.0` | Hiệu lực: `01/01/2026` | Thay thế: Phiên bản `1.0` (01/01/2025) | Đơn vị ban hành: Phòng IT Nội bộ (IT Helpdesk) | Phạm vi: Toàn thể nhân sự EKA Tech.

## 1. Mục đích và tóm tắt thay đổi phiên bản 2.0

### 1.1 Bốn cập nhật trọng yếu so với phiên bản 1.0

Phiên bản 2.0 nâng cấp tiêu chuẩn phần cứng, cam kết phản hồi SLA và bảo mật Zero Trust cho mô hình làm việc Hybrid-First từ ngày 01/01/2026:

1. **Rút ngắn chu kỳ đổi mới laptop**: Giảm từ 04 năm (48 tháng) xuống còn **03 năm (36 tháng)**.
2. **Nâng cấp cam kết SLA sự cố P1**: Rút ngắn thời gian phản hồi P1 từ 02 giờ xuống còn **30 phút** (xử lý mục tiêu giảm từ 08 giờ xuống 04 giờ), đồng thời rút ngắn SLA các mức P2–P4.
3. **Mật khẩu tối thiểu 12 ký tự và MFA bắt buộc**: Nâng độ dài mật khẩu tối thiểu từ 10 ký tự lên **12 ký tự**, áp dụng **MFA bắt buộc** cho 100% nhân sự không ngoại lệ và bãi bỏ quy định ép đổi mật khẩu mỗi 90 ngày (chỉ đổi ngay khi lộ lọt).
4. **Siết khóa màn hình tự động**: Giảm thời gian chờ khóa màn hình (Screen Lock) từ 10 phút xuống **05 phút**.

### 1.2 Kênh tiếp nhận hỗ trợ IT

Tạo ticket chuẩn tại `helpdesk.ekatech.example.com` (mã `IT-2026-XXXXX`). Với sự cố khẩn cấp P1, gọi đường dây nóng 24/7 `ext. 4111` hoặc nhắn `#it-emergency-p1`. Quầy hỗ trợ trực tiếp mở cửa 08:00–18:00 (Thứ Hai – Thứ Sáu).

## 2. Chính sách cấp phát và chu kỳ đổi mới laptop 03 năm

### 2.1 Cấu hình laptop tiêu chuẩn năm 2026

- **Nhóm Văn phòng & Kinh doanh**: Windows 14 inch Core Ultra 5 / RAM 16 GB / SSD 512 GB hoặc MacBook Air dòng M mới RAM 16 GB / SSD 512 GB.
- **Nhóm Kỹ thuật, Dữ liệu, AI & Thiết kế**: MacBook Pro 14 inch (chip M Pro, RAM 32–48 GB, SSD 1 TB) hoặc máy trạm Linux/Windows RAM 32 GB / SSD 1 TB. Trang bị làm việc tại nhà áp dụng trợ cấp công thái học tại `GEN-REM-001`.

### 2.2 Chu kỳ đổi mới thiết bị — 03 năm (36 tháng)

Kể từ 01/01/2026, chu kỳ đổi mới máy tính xách tay tiêu chuẩn tại EKA Tech là **03 năm (36 tháng)** tính từ ngày cấp phát mới trên `EKA-Asset`.

- Laptop đã đạt hoặc vượt 36 tháng tính đến quý I/2026 được xếp lịch đổi mới cuốn chiếu trong vòng 60 ngày.
- Máy cũ đủ 36 tháng sau khi xóa dữ liệu (Secure Wipe) và gỡ MDM được nhân viên ưu tiên mua lại với giá thanh lý 20% nguyên giá ban đầu (tối đa 01 máy mỗi chu kỳ 03 năm).
- Máy dự phòng (Loaner Laptop) khi bảo hành tiếp tục cho mượn tối đa **14 ngày dương lịch**, sẵn sàng làm việc sau 30 phút đồng bộ đám mây.

## 3. Phân loại sự cố và cam kết SLA phiên bản 2.0

### 3.1 Cam kết SLA nâng cao

- **P1 — Nghiêm trọng (Critical)**: Ngừng mạng lõi, gián đoạn `EKA-SSO`/email diện rộng, sự cố bảo mật khẩn cấp (lộ tài khoản, mã độc, mất thiết bị) hoặc ảnh hưởng từ 05 người trở lên.
  - Thời gian phản hồi cam kết (Response SLA): Trong vòng **30 phút** (trực phản ứng 24/7 cho bảo mật và hệ thống lõi).
  - Thời gian xử lý mục tiêu: Trong vòng **04 giờ**.
- **P2 — Cao (High)**: Laptop treo cứng không khởi động, lỗi VPN `EKA-WireGuard` khi WFH, khóa tài khoản đột ngột, sự cố phòng họp khách hàng.
  - Thời gian phản hồi: **02 giờ làm việc**; xử lý mục tiêu: **08 giờ làm việc**.
- **P3 — Trung bình (Medium)**: Cài phần mềm duyệt sẵn, cấp quyền kho tài liệu, lỗi máy in.
  - Thời gian phản hồi: **08 giờ làm việc**; xử lý mục tiêu: **02 ngày làm việc**.
- **P4 — Thấp (Low)**: Tư vấn thiết bị, đăng ký đổi máy chu kỳ 03 năm, cập nhật nhóm email.
  - Thời gian phản hồi: **02 ngày làm việc**; xử lý mục tiêu: **04 ngày làm việc**.

### 3.2 Ví dụ áp dụng SLA phiên bản 2.0

Lúc 10:15 Thứ Năm, một nhân viên báo mất ba lô chứa laptop công ty qua `ext. 4111`. Ticket P1 được kích hoạt ngay; chậm nhất lúc 10:45 (trong vòng 30 phút), kỹ sư IT & Bảo mật phản hồi xác nhận, thu hồi toàn bộ phiên `EKA-SSO`, hủy chứng chỉ VPN và gửi lệnh xóa dữ liệu từ xa qua MDM, hoàn tất cô lập rủi ro trước 14:15 (mục tiêu 04 giờ).

## 4. Tiêu chuẩn mật khẩu 12 ký tự và MFA bắt buộc

### 4.1 Chính sách định danh Zero Trust

- **Độ dài mật khẩu tối thiểu**: Tài khoản `EKA-SSO` và mở khóa máy bắt buộc dài tối thiểu **12 ký tự** kết hợp chữ hoa, chữ thường, số và ký tự đặc biệt; hệ thống chặn mật khẩu thuộc danh sách rò rỉ.
- **MFA bắt buộc toàn công ty**: 100% nhân sự, thực tập sinh và nhà thầu bắt buộc kích hoạt **xác thực đa yếu tố (MFA)** qua ứng dụng TOTP Authenticator (Okta Verify / Google Authenticator) hoặc khóa phần cứng FIDO2/Passkey. Không chấp nhận SMS OTP làm yếu tố xác thực chính.
- **Bãi bỏ đổi mật khẩu 90 ngày**: Bỏ yêu cầu đổi định kỳ 90 ngày; chỉ đổi bắt buộc khi có cảnh báo lộ lọt hoặc mất thiết bị. Công ty cấp tài khoản 1Password Business miễn phí.

### 4.2 Cấu hình bảo mật đầu cuối và khấu hao mới

1. Bắt buộc bật FileVault/BitLocker, MDM và EDR để kết nối VPN `EKA-WireGuard`. Tự động khóa màn hình được cưỡng chế ở mức tối đa **05 phút** không thao tác; bản vá hệ điều hành nghiêm trọng phải cài trong vòng 07 ngày (sau 07 ngày, MDM tự động khởi động lại máy ngoài khung giờ lõi 10:00–16:00).
2. Mất thiết bị phải báo trong **02 giờ** qua `ext. 4111` hoặc `#it-emergency-p1` và nộp biên bản công an trong 24 giờ. Mức bồi thường tối đa 30% giá trị còn lại áp dụng theo chu kỳ khấu hao tuyến tính mới **36 tháng**. Khi nghỉ việc, bàn giao đủ laptop, sạc và khóa FIDO2 chậm nhất 16:00 ngày làm việc cuối cùng. Hạn bàn giao ba loại thiết bị này và giới hạn bồi thường mất thiết bị IT tại mục này được áp dụng trong quy trình `HR-OFF-001`.

## 5. Quản lý bản quyền phần mềm, công cụ AI và BYOD năm 2026

### 5.1 Phê duyệt phần mềm và danh sách công cụ AI doanh nghiệp

Nhân sự cài đặt ứng dụng chuẩn từ kho `Self-Service` của MDM. Phần mềm mới ngoài danh mục phải gửi ticket P3 có xác nhận của Quản lý trực tiếp để Phòng IT và An ninh thông tin thẩm định trong vòng 03 ngày làm việc. Riêng đối với công cụ trí tuệ nhân tạo (AI coding assistants và LLM), nhân sự chỉ được phép sử dụng các gói bản quyền doanh nghiệp đã ký thỏa thuận không lưu dữ liệu huấn luyện (Zero Data Retention) do công ty cấp phát qua `EKA-SSO`; nghiêm cấm dán mã nguồn độc quyền hoặc dữ liệu khách hàng vào tài khoản AI miễn phí cá nhân. Bản quyền phần mềm không sử dụng trong 45 ngày liên tiếp sẽ tự động thu hồi để tái phân bổ.

### 5.2 Kiểm soát thiết bị di động cá nhân (BYOD) theo chuẩn Zero Trust

Nhân sự cài đặt Slack và email công ty trên điện thoại cá nhân bắt buộc kích hoạt hồ sơ bảo vệ ứng dụng (MAM — Mobile Application Management) cho phép Phòng IT xóa riêng dữ liệu công việc từ xa khi mất máy mà không ảnh hưởng dữ liệu cá nhân. Điện thoại truy cập ứng dụng công ty không được Root/Jailbreak, phải cài MFA Authenticator và bật khóa sinh trắc học. Máy tính cá nhân tuyệt đối không được cấp quyền truy cập VPN `EKA-WireGuard`, kho mã nguồn hoặc môi trường sản xuất trong mọi trường hợp.
````

---

## 10. `GEN-COM-001_v1`

- **Item ID:** `GEN-COM-001_v1` ([GEN-COM-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/general/GEN-COM-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: txt`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["all"]`
- **Content SHA-256:** `84a011e7277d013d7afdbe202eff234898de3eca2ca4c3c86aae8f10fb6b5093`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** G8.1: Đã đối chiếu quy định kênh liên lạc sự cố với ENG-INC-004 v2.0 và GEN-IT-001 v2.0.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: GEN-COM-001
title: "Internal Communications, Meeting Etiquette and Knowledge Base Standards"
language: en
group_slugs: ["all"]
version: 1
effective_from: "2026-01-01"
target_format: txt
fixture_kind: standard
length_exception_reason: null
---

# Internal Communications, Meeting Etiquette and Knowledge Base Standards

Document ID: `GEN-COM-001` | Version: `1.0` | Effective Date: `2026-01-01` | Owner: Internal Operations & Engineering Enablement | Scope: All EKA Tech departments and personnel.

## 1. Purpose and Asynchronous-First Philosophy

### 1.1 Purpose of Communication Standards

In a Hybrid-First organization spanning multiple teams and flexible working hours (08:00–19:00), disciplined communication is essential to protect deep-focus work while keeping cross-functional initiatives aligned. This standard defines which tool to use for each type of communication, sets clear Slack response-time expectations, formalizes the Request for Comments (RFC) review process, establishes meeting hygiene and recording consent rules, and governs knowledge lifecycle management inside `EKA-Wiki`.

### 1.2 Core Communication Principles

1. **Default to Public and Asynchronous**: Whenever information is not confidential (such as HR, payroll, legal, or security-sensitive data), communicate in public team channels or written documents rather than closed direct messages so colleagues can search and learn without repeated interruptions.
2. **Write Clearly and Concisely**: Lead with the decision needed, context summary, and explicit deadline (BLUF — Bottom Line Up Front). Avoid sending bare greeting messages ("Hi", "Are you there?") without stating the question in the same message.
3. **Respect Focus Blocks**: Respect calendar "Focus Time" blocks and Slack "Do Not Disturb" statuses unless an active P1 production outage or time-critical security incident requires immediate intervention.

## 2. Channel Taxonomy and Slack Response SLAs

### 2.1 Official Channel Selection Guide

Choosing the right communication medium prevents critical decisions from getting buried in ephemeral chat history:

- **Slack (`ekatech.slack.com`)**: Intended for day-to-day operational coordination, quick clarifications, incident triage (`#inc-*`), and social connection. Slack is NOT a permanent system of record; any architectural decision or policy clarification reached in Slack must be summarized and linked in `EKA-Wiki` or Jira within 1 business day.
- **Corporate Email (`@ekatech.example.com`)**: Intended for external correspondence with customers, vendors, and auditors, formal company-wide policy announcements (`all-staff@ekatech.example.com`), legal notices, and binding approval trails.
- **Knowledge Base (`EKA-Wiki`)**: The single authoritative source of truth for standard operating procedures (SOPs), product specifications, architectural decision records (ADRs), onboarding guides, and post-mortems.
- **Issue Trackers (`Jira` / `Linear`)**: Authoritative systems for task execution, sprint commitments, bug triage, and release sign-offs.

### 2.2 Slack Response-Time Expectations (SLAs)

To eliminate always-on burnout while maintaining responsive collaboration, EKA Tech sets clear, reasonable response-time expectations during standard business hours (aligned with core hours 10:00–16:00 local time):

- **Direct Messages (DMs) and Operational Mentions (`#ops-*`, `#support-*`)**: Expected initial acknowledgment or substantive response within **4 business hours** during the recipient's working day. If a full answer requires investigation, acknowledge receipt with an emoji or brief note stating when the full answer will arrive.
- **Standard Public Channel Questions (`#eng-*`, `#prod-*`, `#help-*`)**: Expected response within **1 business day** (8 business hours).
- **Urgent Production or Security Incidents (`#it-emergency-p1`, `#inc-*`)**: Paged via PagerDuty/Opsgenie rather than relying solely on Slack; on-call responders follow the governing incident policy. A production SRE P1 is classified as production SEV-1 when it meets the `ENG-INC-004` v2.0 criteria, with acknowledgment within 5 minutes. Internal IT P1 has a separate 30-minute initial response SLA under `GEN-IT-001` v2.0.
- **After-Hours Boundary**: There is **zero expectation** to monitor or reply to Slack messages or emails outside **08:00–19:00 local time**, on weekends, or during approved paid time off (unless formally rostered on a paid On-Call shift). Employees working flexible schedules outside core hours are encouraged to use Slack's scheduled-send feature for non-urgent messages.
- **Channel Broadcast Discipline**: Use of `@channel` or `@here` in channels with more than 30 members is restricted to genuine time-sensitive announcements or active outages; never use `@here` for routine reminders or surveys.

### 2.3 Channel Naming Conventions

All public Slack channels must follow standardized prefixes for discoverability: `#team-*` for permanent department rooms, `#proj-*` for time-boxed initiatives (archived within 30 days of launch), `#help-*` for internal Q&A queues, `#inc-*` for active incident war rooms, and `#social-*` for optional community interests.

## 3. Request for Comments (RFC) and Decision Review Standards

### 3.1 When an RFC Is Required

Any proposal that introduces significant architectural changes, modifies shared APIs or data schemas, alters cross-team operational workflows, or updates company-wide policies requires a written **Request for Comments (RFC)** document published in the `EKA-Wiki` RFC library (`RFC-YYYY-NNN`) prior to implementation.

### 3.2 Standard 5-Business-Day RFC Review Timeline

To guarantee inclusive asynchronous feedback across flexible schedules without creating decision bottlenecks, EKA Tech mandates a structured RFC review cycle:

- **Standard RFC Review Window**: Once an author publishes a complete RFC draft and announces it in `#rfc-announcements` and relevant stakeholder channels, reviewers have exactly **5 business days** to read, leave inline comments, raise technical or compliance concerns, and register sign-off or objections.
- **Minor Revision or Fast-Track RFCs**: Low-risk, easily reversible changes affecting at most two teams may request a shortened review window of **2 business days**, provided the relevant Engineering Manager or Department Head explicitly endorses the fast-track label in the RFC header.
- **Review Closure and Escalation**: The RFC author must respond to every substantive comment within 1 business day of posting. If no unresolved blocking objections remain at the end of the 5-business-day review window, the designated Decision Owner (DRI — Directly Responsible Individual) marks the RFC status as `APPROVED` and records the decision date. If a blocking disagreement persists past day 5, the author schedules a focused 30-minute synchronous resolution meeting with the dissenting reviewers and the relevant Vice President within 2 business days to make a final binding call.

### 3.3 Worked Example of an RFC Timeline

Suppose a Backend Staff Engineer publishes `RFC-2026-042` proposing a new vector-index partitioning schema on Monday at 11:00 AM and posts the review link in `#rfc-announcements` and `#team-search`. The standard 5-business-day review window runs through the following Monday at 11:00 AM (excluding public holidays). Security and Infrastructure engineers leave feedback on Tuesday and Wednesday; the author updates the draft and resolves all threads by Thursday afternoon. Because no blocking objections remain by Monday at 11:00 AM, the VP of Engineering marks `RFC-2026-042` as `APPROVED`, and implementation begins in the next sprint.

## 4. Meeting Etiquette and Mandatory Recording Consent

### 4.1 Pre-Meeting Hygiene and Duration Defaults

Meetings are the most expensive synchronous resource in the company. Organizers must observe the following standards for every internal meeting:

- **Written Agenda Requirement**: Every meeting scheduled for **30 minutes or longer** must include a clear written objective, bulleted agenda, and links to any pre-read materials in the calendar invite at least **24 hours before the meeting start time**. Invitees have the explicit right to decline any non-urgent meeting of 30 minutes or more that lacks an agenda 24 hours prior.
- **Speedy Meeting Defaults**: Configure default calendar durations to **25 minutes** (instead of 30) and **50 minutes** (instead of 60) so participants have a 5- to 10-minute transition buffer between consecutive calls.
- **Camera and Participation Norms**: For small collaborative sessions (under 10 attendees) and 1-on-1 check-ins, keeping cameras enabled is encouraged to build rapport, while respecting temporary camera-off needs for bandwidth constraints or personal privacy. For hybrid meetings with both office and remote participants, every in-room attendee should join via a room conference console or individual muted device so remote colleagues have equal audio clarity and visual presence.
- **Action Items and Notes**: Every decision-making meeting must designate a note-taker who posts concise decisions, action owners, and target due dates in the linked `EKA-Wiki` meeting notes page (and shares the link in the relevant Slack channel) within **24 hours** of adjournment.

### 4.2 Mandatory Recording Consent and Retention Rules

Recording meetings can benefit absent teammates and onboarding, but unannounced recording undermines psychological safety and raises privacy compliance risks:

1. **Explicit Consent Announcement**: Before activating video/audio recording or AI transcription bots (including built-in Google Meet / Zoom recording features), the host MUST announce the intent to record verbally AND confirm via visual banner or chat notice, giving participants an opportunity to object or ask for sensitive segments to be paused.
2. **Prohibited Recording Contexts**: Recording is strictly prohibited during 1-on-1 performance coaching sessions, HR disciplinary hearings, confidential legal consultations, and anonymous ethics interviews—unless explicitly authorized in writing by Legal & Compliance.
3. **90-Day Automatic Retention Limit**: All standard internal meeting recordings stored on company cloud drives are **automatically purged after 90 calendar days**. Recordings of lasting institutional value (such as quarterly All-Hands briefings, architecture deep dives, or formal training workshops) must be moved to the designated `EKA-Wiki` archive library with an assigned Content Owner tag and classification label before day 90.

## 5. Knowledge Base (`EKA-Wiki`) Authoring and Lifecycle Standards

### 5.1 Mandatory Document Metadata and Ownership

Every canonical policy, technical runbook, or architecture specification published in `EKA-Wiki` must include a standardized metadata header containing: Document ID, Content Owner (named role or team alias, never left unassigned), Classification Level (`PUBLIC`, `INTERNAL`, or `CONFIDENTIAL`), Last Verified Date, and Effective Version. Pages without an assigned owner are flagged automatically by the quarterly governance bot.

### 5.2 180-Day Verification Cycle and Deprecation Protocol

Stale documentation creates operational errors and pollutes enterprise search results (including our Enterprise Knowledge Assistant index):

- Every canonical page in `EKA-Wiki` must be reviewed and re-verified by its Content Owner at least once every **180 calendar days** (6 months).
- Pages overdue for verification by more than 30 days automatically display a prominent yellow `STALE — VERIFY WITH OWNER` banner and trigger a weekly Slack reminder to the owning team channel.
- When a policy or system architecture is superseded by a newer version, the Content Owner must **never silently delete** the historical record if audit retention applies; instead, move the superseded page into the `_Archive` namespace, prepend `[DEPRECATED — SUPERSEDED BY <New Doc ID>]` to the title, and insert a direct link to the active canonical version at the top of the page.
````

---

## 11. `GEN-ETH-001_v1`

- **Item ID:** `GEN-ETH-001_v1` ([GEN-ETH-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/general/GEN-ETH-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["all"]`
- **Content SHA-256:** `5fc41bfd556bec1dc1bc248118627747b5e2d39507c3260e24e1a55b44658e09`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** G8.2: Giữ trần 30 ngày lịch hoàn thành ETH-101 định kỳ/onboarding và quy tắc quà tặng/xung đột lợi ích.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: GEN-ETH-001
title: "Code of Business Conduct and Anti-Harassment Policy"
language: en
group_slugs: ["all"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Code of Business Conduct and Anti-Harassment Policy

Document ID: `GEN-ETH-001` | Version: `1.0` | Effective Date: `2026-01-01` | Owner: Legal, Risk & Compliance Department | Scope: All EKA Tech employees, officers, directors, contractors, and interns globally.

## 1. Purpose, Core Principles, and Applicability

### 1.1 Purpose and Ethical Commitment

EKA Tech is built on long-term trust with our enterprise customers, technology partners, regulators, and colleagues. This Code of Business Conduct and Anti-Harassment Policy establishes non-negotiable ethical standards governing commercial integrity, gifts and hospitality, conflict of interest disclosure, respectful workplace conduct, anti-bribery compliance, and confidential whistleblowing channels. Compliance with this Code is a mandatory condition of employment and engagement with EKA Tech.

### 1.2 Scope of Coverage

This policy applies universally to every full-time employee, probationary hire, part-time worker, intern, executive officer, and third-party contractor acting on behalf of EKA Tech across all office locations, remote work environments, digital collaboration channels (including Slack, email, and video conferences), business travel, and company-sponsored off-site events. All personnel must complete the annual ethics recertification course (`ETH-101`) within 30 calendar days of hire and every January thereafter.

Full-time hires also follow the earlier internal `ETH-101` onboarding milestone in `GEN-HBK-001`. They must meet both the onboarding deadline and the company-wide 30-calendar-day deadline. The separate `SEC-101` security and internal AI course follows the seven-business-day onboarding deadline in `HR-ONB-001` v2.0.

## 2. Business Gifts, Hospitality, and Anti-Bribery Standards

### 2.1 Zero Tolerance for Bribery and Facilitation Payments

EKA Tech strictly prohibits offering, promising, giving, soliciting, or accepting bribes, kickbacks, improper commissions, or facilitation payments to or from any commercial partner or public official, whether directly or through an intermediary. No business objective, sales quota, or local custom ever justifies violating anti-corruption laws, including applicable Vietnamese anti-corruption statutes, the U.S. Foreign Corrupt Practices Act (FCPA), and the UK Bribery Act.

### 2.2 Business Gifts and Hospitality Threshold ($50 USD)

Modest, customary courtesies exchanged in the ordinary course of business may strengthen professional relationships, provided they never create an obligation or appear to influence a commercial decision. EKA Tech enforces strict quantitative thresholds:

- **Standard Pre-Approval Threshold**: Employees may accept or offer nominal business gifts, promotional merchandise, or routine hospitality valued at **$50 USD or less** (or local currency equivalent) per recipient per calendar year without prior written approval, provided the exchange is transparent, infrequent, and unrelated to an active procurement tender or contract renewal.
- **Gifts Exceeding $50 USD**: Any gift or hospitality valued above **$50 USD** must be politely declined at the point of offer. If declining would cause severe cultural offense (such as an unsolicited gift presented during a formal executive visit), the employee must report the item in writing to Legal & Compliance via `ethics.ekatech.example.com` within **5 business days** of receipt. Legal & Compliance will determine whether the item must be returned, donated to an approved charity, or raffled across the company.
- **Strictly Prohibited Items (Regardless of Value)**: Cash, cash equivalents (including bank transfers, cryptocurrency, gift cards redeemable for cash, or prepaid debit cards), personal loans, extravagant entertainment, and any gifts offered to or received from government officials require absolute prohibition or explicit prior written clearance from the General Counsel.
- **Active Procurement Freeze**: During an active vendor selection, RFP evaluation, or contract pricing negotiation, the permissible gift and hospitality limit drops to **$0 USD** for all evaluation committee members and decision-makers until 30 calendar days after contract execution.

### 2.3 Worked Example of Gift Evaluation

Suppose a cloud infrastructure vendor sends a Senior Platform Engineer a luxury mechanical keyboard valued at $185 USD during the company's annual contract renewal cycle. Even outside a renewal period, $185 USD exceeds the $50 USD annual threshold and cannot be retained for personal use. Furthermore, because an active renewal negotiation is underway, the $0 USD procurement freeze applies. The engineer must decline the package and return it to the vendor, or—if already delivered to the office mailroom—submit a disclosure report to Legal & Compliance within 5 business days so the item can be returned with a formal notice explaining EKA Tech's ethics policy.

## 3. Conflicts of Interest and Mandatory Disclosure

### 3.1 Definition of Actual and Potential Conflicts

A conflict of interest arises whenever an employee's personal, financial, family, or external professional interests compete with—or could reasonably appear to impair—their duty to act objectively in the best interests of EKA Tech. Common conflict scenarios include:

- Holding a financial ownership stake exceeding 1% (or any management, advisory, or board role) in a current or prospective EKA Tech customer, competitor, or supplier.
- Participating in recruiting, supervising, promoting, or approving expenses for a close personal relation (spouse, domestic partner, parent, sibling, child, or household member).
- Engaging in outside employment, freelance software engineering, or paid consulting that utilizes company time, company laptops, proprietary code, or overlaps with EKA Tech's enterprise knowledge-management product domain.
- Directing company business toward a vendor owned or operated by a family member or close friend without competitive bidding and recusal.

### 3.2 Mandatory 10-Business-Day Written Disclosure Rule

Transparency protects both the individual and the company. Having a potential conflict is not automatically a policy violation; concealing one is a severe breach of trust.

- Every employee must submit a formal written **Conflict of Interest Disclosure Form (`COI-FORM`)** through the Legal & Compliance portal (`ethics.ekatech.example.com`) within **10 business days** of discovering an actual or potential conflict of interest, or **prior to entering** any affected vendor transaction, hiring decision, or outside advisory engagement—whichever comes first.
- Legal & Compliance and the employee's Department Head will review the disclosure within 10 business days and issue a documented mitigation plan, which may include recusal from specific vendor evaluations, reassignment of reporting lines, or written approval with guardrails for non-competing external activities (such as unpaid open-source maintenance or university guest lecturing).
- Newly hired personnel must disclose any pre-existing outside board seats, equity holdings in direct competitors, or relatives employed at EKA Tech within 10 business days of their start date.

## 4. Anti-Harassment, Discrimination, and Respectful Workplace

### 4.1 Zero-Tolerance Commitment

EKA Tech maintains a strict zero-tolerance policy against unlawful discrimination, bullying, and harassment of any kind. Every colleague has the right to a safe, inclusive, and dignified work environment free from conduct that demeans, intimidates, or creates a hostile atmosphere based on race, ethnicity, nationality, religion, gender, gender identity, sexual orientation, marital status, pregnancy, age, disability, socioeconomic background, or any other protected characteristic.

### 4.2 Prohibited Behaviors

Prohibited conduct encompasses verbal, physical, visual, and digital behaviors, whether occurring inside company offices, during remote meetings, in private Slack direct messages, or at off-site team retreats:

1. **Sexual Harassment**: Unwelcome sexual advances, requests for sexual favors, sexually explicit jokes or imagery, unwanted physical contact, or conditioning employment benefits, promotions, or project assignments on submission to such conduct (quid pro quo harassment).
2. **Verbal and Digital Harassment**: Slurs, derogatory stereotypes, persistent mocking, profanity directed at colleagues, public humiliation in code reviews or Slack channels, or circulating offensive memes and graphics.
3. **Abusive Supervision and Bullying**: Repeated threats, deliberate exclusion from essential work communications, sabotaging a colleague's deliverables, or abusing managerial authority to intimidate subordinates.

### 4.3 Bystander Responsibility and Managerial Duty

All managers and team leads carry an affirmative obligation to model respectful conduct and immediately escalate any witnessed or reported harassment to HR Business Partners or Legal & Compliance—even if the affected individual asks for the matter to be kept informal. Managers are strictly prohibited from conducting unauthorized private investigations into harassment allegations.

## 5. Confidential Reporting, Ethics Hotline, and Non-Retaliation

### 5.1 Reporting Channels and Anonymous Hotline (`EKA-ETHICS-247`)

Employees, contractors, and external stakeholders who witness or suspect a violation of this Code are encouraged to speak up immediately through any of the following protected channels:

- **24/7 Anonymous Ethics Hotline**: Call or submit an encrypted case via the independent third-party hotline code **`EKA-ETHICS-247`** (accessible globally in both Vietnamese and English via toll-free intake and web portal `ethics.ekatech.example.com`). Reporters may choose to remain completely anonymous and track investigation updates using a randomized 12-digit case PIN.
- **Direct Internal Escalation**: Contact the Chief Legal & Compliance Officer (`compliance@ekatech.example.com`), the Head of People Operations (`hr-ethics@ekatech.example.com`), or—if an allegation involves executive leadership—directly escalate to the Chair of the Audit Committee of the Board of Directors.

### 5.2 Investigation Standards and SLA

Every ethics report is handled with strict confidentiality on a strict need-to-know basis:

1. Legal & Compliance acknowledges receipt of every submitted report within **2 business days**.
2. An independent investigator (internal Legal/HR specialist or external counsel for senior-level allegations) reviews documentary evidence and conducts structured, unbiased interviews with the reporter, relevant witnesses, and the respondent.
3. Standard investigations conclude within **30 calendar days** from intake, with interim status notifications provided to the reporter every 14 calendar days if complex forensic review requires an extension.
4. Substantiated violations result in proportionate disciplinary action ranging from mandatory coaching and written warning to demotion, bonus forfeiture, contract termination, or immediate dismissal for cause, as well as referral to law enforcement where criminal acts occur.

### 5.3 Strict Non-Retaliation Guarantee

EKA Tech strictly prohibits any form of retaliation against anyone who reports a suspected ethics concern in good faith, refuses to participate in unethical conduct, or cooperates in an internal investigation. Retaliation—including unjustified negative performance reviews, exclusion from key projects, demotion, hostile reassignment, or social ostracism—constitutes an independent, terminable offense, even if the underlying good-faith allegation is ultimately unsubstantiated. Conversely, knowingly fabricating malicious false accusations is itself a violation of this Code subject to disciplinary action.
````

---

## 12. `HR-LEAVE-007_v2`

- **Item ID:** `HR-LEAVE-007_v2` ([HR-LEAVE-007_v2.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/hr/HR-LEAVE-007_v2.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: pdf`
- **Version:** `2`
- **Effective date:** `2026-01-01`
- **ACL:** `["all"]`
- **Content SHA-256:** `0073958eddd9c50de5b36b45dfe47b6bd51796b0f59aaccd58d2e03c2a96c81f`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** Chính sách nghỉ phép năm & nghỉ ốm v2 (12 ngày phép năm, phép thâm niên 3 năm +1 ngày).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: HR-LEAVE-007
title: "Chính sách nghỉ phép năm và nghỉ ốm"
language: vi
group_slugs: ["all"]
version: 2
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# CHÍNH SÁCH NGHỈ PHÉP NĂM VÀ NGHỈ ỐM

**Mã tài liệu:** HR-LEAVE-007  
**Phiên bản:** 2.0 (Thay thế Phiên bản 1.0 ngày 01/01/2025)  
**Đơn vị ban hành:** Phòng Nhân sự — Công ty Cổ phần Công nghệ EKA (EKA Tech)  
**Ngày hiệu lực:** 01/01/2026  
**Đối tượng áp dụng:** Toàn thể nhân viên EKA Tech  

---

## 1. Mục đích, phạm vi và tóm tắt thay đổi

### 1.1 Mục đích và phạm vi áp dụng

Chính sách **HR-LEAVE-007** (Phiên bản 2.0) quy định chi tiết về chế độ nghỉ phép năm hưởng nguyên lương, phép thâm niên, chuyển phép năm và nghỉ ốm tại Công ty Cổ phần Công nghệ EKA (**EKA Tech**). Văn bản có hiệu lực từ ngày **01/01/2026** và thay thế hoàn toàn Phiên bản 1.0.

Chính sách áp dụng cho toàn thể nhân viên chính thức ký hợp đồng lao động xác định thời hạn hoặc không xác định thời hạn tại các văn phòng và đội ngũ làm việc từ xa của EKA Tech. Nhân viên thử việc được tích lũy phép theo tháng thực tế nhưng chỉ sử dụng sau khi ký hợp đồng chính thức. Chế độ nghỉ không lương, kết hôn, tang chế và thai sản được quy định tại chính sách `HR-LEAVE-008`.

### 1.2 Tóm tắt các cập nhật chính trong Phiên bản 2.0

Kể từ ngày 01/01/2026, EKA Tech điều chỉnh 4 nội dung trọng tâm sau so với Phiên bản 1.0:

1. **Rút ngắn chu kỳ phép thâm niên:** Cộng thêm 1 ngày phép năm sau mỗi **3 năm** làm việc liên tục (thay cho 5 năm ở bản 1.0).
2. **Tăng hạn mức chuyển phép năm:** Nâng mức chuyển tiếp tối đa sang Quý 1 năm kế tiếp từ 3 ngày lên **5 ngày**.
3. **Điều chỉnh nghỉ ốm không cần giấy bác sĩ:** Giới hạn tối đa **2 ngày liên tiếp** cho mỗi đợt bệnh (thay cho hạn mức cũ 3 ngày/năm), kèm trần tự khai 6 ngày/năm.
4. **Chuẩn hóa đăng ký nửa ngày và lịch báo trước:** Tự động đồng bộ trạng thái nghỉ nửa ngày với lịch làm việc chung và yêu cầu báo trước 7 ngày làm việc cho kỳ nghỉ từ 5 ngày liên tiếp trở lên.

---

## 2. Nghỉ phép năm

### 2.1 Tiêu chuẩn ngày phép cơ bản

Nhân viên chính thức được nghỉ 12 ngày phép mỗi năm. Hạn mức 12 ngày phép cơ bản này áp dụng cho một năm dương lịch đầy đủ (01/01 đến 31/12) với 100% tiền lương theo hợp đồng. Nhân viên gia nhập giữa năm được tính phép theo tỷ lệ thực tế: 1,0 ngày phép cho mỗi tháng làm việc đủ công chuẩn.

Nhân viên nhận việc từ ngày 01 đến ngày 15 của tháng được tính đủ 1,0 ngày phép; nhận việc từ ngày 16 đến cuối tháng được tính 0,5 ngày phép cho tháng đầu. Nhân viên được phép đăng ký nghỉ theo đơn vị tối thiểu 0,5 ngày (ca sáng hoặc ca chiều).

### 2.2 Phép cộng thêm theo thâm niên

Từ ngày 01/01/2026, nhân viên chính thức được cộng thêm 1 ngày phép năm sau mỗi 3 năm làm việc liên tục tại EKA Tech. Mốc cộng phép áp dụng tại năm thứ 3, 6, 9, 12, 15 và 18, với mức trần cộng thêm tối đa là 6 ngày phép thâm niên mỗi năm.

Phòng Nhân sự tự động rà soát và cập nhật hồi tố số dư phép thâm niên trên hệ thống EKA HRM cho toàn bộ nhân sự đang làm việc tính đến ngày 01/01/2026. Thời gian thử việc liền kề và thời gian nghỉ thai sản theo luật định được tính đầy đủ vào thâm niên liên tục.

### 2.3 Quy định chuyển phép năm sang Quý 1 năm sau

Trường hợp nhân viên chưa sử dụng hết quỹ phép trong năm dương lịch, EKA Tech cho phép chuyển tối đa 5 ngày phép năm chưa sử dụng sang Quý 1 năm kế tiếp. Số ngày phép chuyển tiếp được ưu tiên trừ trước khi nhân viên tạo đơn nghỉ trong Quý 1 và hết hạn vào 23:59 ngày 31/03.

Phần phép chuyển tiếp chưa dùng sau ngày 31/03 cũng như số dư vượt quá 5 ngày vào cuối ngày 31/12 sẽ tự động hết hiệu lực và không được quy đổi thành tiền mặt. Hệ thống EKA HRM gửi thông báo nhắc nhở tự động vào đầu tháng 10 và đầu tháng 12 để nhân viên chủ động sắp xếp lịch nghỉ.

---

## 3. Chế độ nghỉ ốm

### 3.1 Nghỉ ốm không cần giấy xác nhận của bác sĩ

Theo Phiên bản 2.0, nhân viên chính thức được nghỉ ốm hưởng 100% lương mà không cần giấy bác sĩ tối đa 2 ngày liên tiếp cho mỗi đợt bệnh, với tổng trần nghỉ ốm tự khai không vượt quá 6 ngày làm việc trong một năm dương lịch.

Nếu đợt bệnh kéo dài sang ngày làm việc liên tiếp thứ 3 trở đi, nhân viên bắt buộc đi khám tại cơ sở y tế hợp pháp và nộp Giấy chứng nhận nghỉ việc hưởng bảo hiểm xã hội (mẫu C65-HD) hoặc xác nhận của bác sĩ kể từ ngày thứ 3. Quy định mới vừa tạo linh hoạt cho các cơn bệnh nhẹ ngắn ngày vừa bảo đảm an toàn sức khỏe khi bệnh kéo dài.

### 3.2 Nghỉ ốm có giấy y tế và quyền lợi bảo hiểm xã hội

Các ngày nghỉ ốm có chứng từ bảo hiểm xã hội hợp lệ (từ ngày liên tiếp thứ 3 trong đợt bệnh hoặc sau khi hết trần 6 ngày tự khai/năm) được hưởng trợ cấp ốm đau từ Quỹ Bảo hiểm xã hội ở mức 75% mức lương đóng bảo hiểm của tháng liền kề. Thời gian hưởng tối đa trong năm là 30, 40 hoặc 60 ngày làm việc tùy theo tổng thời gian đóng bảo hiểm xã hội.

Nhân viên cần tải bản chụp chứng từ lên cổng EKA HRM trong vòng 3 ngày làm việc kể từ khi đi làm lại và nộp bản gốc cho bộ phận C&B trong vòng 7 ngày làm việc để giải quyết chế độ đúng kỳ.

---

## 4. Bảng so sánh quy định giữa Phiên bản 1.0 và Phiên bản 2.0

| Hạng mục chính sách | Phiên bản 1.0 (2025) | Phiên bản 2.0 (2026) | Ghi chú |
|---|---|---|---|
| Phép năm cơ bản | 12 ngày/năm | 12 ngày/năm | Nhân viên chính thức |
| Phép thâm niên | +1 ngày mỗi 5 năm | +1 ngày mỗi 3 năm | Trần tối đa +6 ngày |
| Chuyển phép sang Q1 | Tối đa 3 ngày (hạn 31/03) | Tối đa 5 ngày (hạn 31/03) | Không quy đổi tiền |
| Nghỉ ốm không giấy bác sĩ | Tối đa 3 ngày/năm | Tối đa 2 ngày liên tiếp/đợt | Trần 6 ngày tự khai/năm |
| Báo trước nghỉ dài (≥5 ngày) | Tối thiểu 5 ngày làm việc | Tối thiểu 7 ngày làm việc | Kèm kế hoạch bàn giao |

---

## 5. Quy trình đăng ký, phê duyệt và quyết toán phép tồn

### 5.1 Đăng ký nghỉ và thời hạn báo trước

Đơn nghỉ phép năm và nghỉ ốm được khởi tạo trên cổng **EKA HRM** và tự động đồng bộ trạng thái vắng mặt sang Google Workspace và Slack sau khi duyệt. Thời hạn báo trước tối thiểu đối với nghỉ phép năm:

1. **Nghỉ 0,5 đến 1 ngày:** Báo trước tối thiểu 1 ngày làm việc.
2. **Nghỉ 2 đến 4 ngày liên tiếp:** Báo trước tối thiểu 3 ngày làm việc.
3. **Nghỉ từ 5 ngày liên tiếp trở lên:** Báo trước tối thiểu 7 ngày làm việc và chỉ định rõ người phụ trách dự phòng.

Trường hợp nghỉ ốm đột xuất, nhân viên báo trực tiếp cho Quản lý trước 09:00 sáng ngày nghỉ đầu tiên và hoàn tất đơn trên EKA HRM trong vòng 24 giờ sau khi đi làm trở lại.

### 5.2 Thanh toán phép tồn và kỷ luật tuân thủ

Khi chấm dứt hợp đồng lao động theo quy trình `HR-OFF-001`, số ngày phép năm của năm hiện hành chưa sử dụng được quy đổi thành tiền mặt theo lương hợp đồng và chi trả trong kỳ quyết toán cuối cùng. Nếu nhân viên đã ứng trước vượt số phép tích lũy thực tế, phần chênh lệch sẽ được khấu trừ vào lương quyết toán. Mọi trường hợp nghỉ không phép hoặc khai báo gian dối đều bị xử lý theo Nội quy lao động của EKA Tech.
````

---

## 13. `MGT-STR-001_v2`

- **Item ID:** `MGT-STR-001_v2` ([MGT-STR-001_v2.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/management/MGT-STR-001_v2.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: pdf`
- **Version:** `2`
- **Effective date:** `2026-01-01`
- **ACL:** `["management"]`
- **Content SHA-256:** `c43ebdfcf52c369efa1d1a4fb33b7ed85544fd51838dbe034757efffbfa3aa50`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** Chiến lược và định hướng vận hành v2 (effective 2026-01-01).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: MGT-STR-001
title: "EKA Tech 2026–2028 Strategic Roadmap and OKR Governance"
language: en
group_slugs: ["management"]
version: 2
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# EKA Tech 2026–2028 Strategic Roadmap and OKR Governance

**Document Control:** `MGT-STR-001` | **Version:** 2.0 | **Effective Date:** January 1, 2026 | **Supersedes:** Version 1.0 (2025-01-01) | **Owner:** Chief Executive Officer & Strategy Office | **Audience:** Executive Management (`management`)

## 1. Strategic Evolution and 2026–2028 Mandate

Version 2.0 of EKA Tech's Strategic Roadmap and OKR Governance replaces the 2025–2027 baseline to reflect accelerated enterprise adoption of retrieval-augmented intelligence, international demand across Asia-Pacific, and heightened assurance expectations from global institutional buyers. Following strong domestic enterprise momentum throughout 2025, the Board of Directors and Executive Leadership Team (ELT) have formally raised EKA Tech's growth trajectory and expanded the product architecture from three to four strategic pillars.

Under this updated 2026–2028 mandate, EKA Tech establishes a revised company-wide target ARR growth rate of 45% year-over-year, up from the 35% baseline in Version 1.0. Achieving this accelerated expansion rests on three synchronized catalysts: commercializing the newly chartered AI Platform pillar, executing structured regional expansion into APAC beginning in Q3 2026, and attaining internationally recognized enterprise security certifications by Q4 2026 to unlock regulated multinational procurement pipelines.

### 1.1 Key Strategic Revisions from Version 1.0

Leadership teams must align FY 2026 operating plans with four binding changes introduced in this revision:

1. **Addition of the AI Platform Pillar:** Enterprise Retrieval-Augmented Generation (RAG), citation-verified reasoning, and controlled agentic workflows are elevated from exploratory prototypes to a standalone fourth product pillar with dedicated engineering leadership and revenue targets.
2. **Accelerated ARR Growth Target:** Annual recurring revenue growth targets step up to 45% YoY, supported by multi-product expansion inside existing accounts and new enterprise logo acquisition in international hubs.
3. **APAC Regional Expansion Window:** Commercial entry into priority Asia-Pacific markets—anchored by Singapore and Tokyo go-to-market hubs—is formally scheduled for launch in Q3 2026 following localized compliance readiness.
4. **Enterprise Security Certification Mandate:** EKA Tech commits to completing external enterprise security certification—specifically ISO/IEC 27001:2022 and SOC 2 Type II attestation—no later than Q4 2026 as a company-wide Committed Key Result.

## 2. Four-Pillar Product Architecture (2026–2028)

Beginning January 1, 2026, EKA Tech reorganizes its research, engineering, and product management divisions across four strategic pillars. Each pillar maintains an independent quarterly P&L contribution view and cross-functional leadership triad (Product, Engineering, and Solutions Architecture).

### 2.1 Pillar One: Core Enterprise Knowledge Repository and Search

Continues serving as the authoritative document spine, emphasizing sub-300 millisecond hybrid retrieval, deterministic Access Control List (ACL) enforcement at index query time, multi-version document provenance, and zero-downtime re-indexing pipelines capable of scaling across multi-region tenant clusters.

### 2.2 Pillar Two: Enterprise Workflow and Ecosystem Integrations

Expands enterprise connectivity with native bi-directional adapters for cloud drives, HRIS platforms, IT service desks, and ERP knowledge stores. In 2026–2028, Pillar Two prioritizes regional APAC SaaS ecosystems, automated schema normalization, and customer-managed webhook governance to shorten enterprise deployment cycles below fourteen calendar days.

### 2.3 Pillar Three: Governance, Compliance, and Audit Analytics

Delivers defensible enterprise trust controls including cryptographic audit logging, automated document classification tagging, data residency routing policies, and executive compliance reporting. Pillar Three also serves as the internal engineering backbone enabling EKA Tech's Q4 2026 enterprise security certification milestone.

### 2.4 Pillar Four: AI Platform (Grounded Enterprise Intelligence & Agentic Workflows)

Newly established in Version 2.0, the AI Platform pillar delivers permission-aware Retrieval-Augmented Generation, verifiable inline source citations, abstention-safe answer orchestration, multilingual cross-lingual query resolution (Vietnamese, English, Japanese, and regional APAC languages), and governed domain agents. All AI Platform capabilities must enforce strict tenant data boundaries, zero third-party model training on customer payloads, and continuous automated evaluation harnesses covering faithfulness, citation precision, and prompt-injection resistance.

### 2.5 Multi-Year Roadmap Targets and Investment Allocation

| Strategic Dimension | FY 2026 Target | FY 2027 Target | FY 2028 Target | Executive Accountable Owner |
| :--- | :--- | :--- | :--- | :--- |
| Target ARR Growth | 45% YoY | 45% YoY | 45% YoY | Chief Revenue Officer & CEO |
| AI Platform Attach Rate (New Logos) | >= 60% | >= 75% | >= 85% | Chief Product Officer |
| Regional Expansion Milestone | APAC Launch (Singapore & Tokyo) in Q3 2026 | ANZ & ASEAN Channel Scale-Up | Tier-1 APAC Enterprise Consolidation | VP International & CRO |
| Enterprise Security Certification | ISO/IEC 27001:2022 & SOC 2 Type II by Q4 2026 | Annual Surveillance & ISO 27701 Extension | Regional Banking & Healthcare Attestations | CISO & VP Engineering |
| R&D Budget Split (P1 / P2 / P3 / AI Platform) | 25% / 20% / 20% / 35% | 20% / 20% / 20% / 40% | 20% / 15% / 20% / 45% | CTO & CFO |

## 3. APAC Regional Expansion Blueprint (Q3 2026 Launch)

International expansion represents EKA Tech's primary geographic growth vector for 2026–2028. Rather than pursuing opportunistic, unsupported foreign deals, entry into the Asia-Pacific region follows a gated three-phase commercialization schedule culminating in formal market launch during Q3 2026.

### 3.1 Pre-Launch Readiness Gates (Q1–Q2 2026)

Prior to commercial activation in Q3 2026, four mandatory readiness gates must pass Executive Leadership Team verification:

- **Infrastructure and Data Residency:** Deployment of isolated APAC cloud production clusters in Singapore with automated failover, encrypted backup replication, and latency under 80 milliseconds for regional tenants.
- **Legal and Tax Entity Setup:** Incorporation of the Singapore regional commercial subsidiary, localized Master Subscription Agreements (MSAs), Data Processing Agreements aligned with Singapore PDPA and Japan APPI, and local invoicing rails.
- **Multilingual Product Readiness:** Verified cross-lingual retrieval accuracy across English, Vietnamese, and Japanese enterprise document benchmarks, alongside localized user interface strings and regional support playbooks.
- **Initial Go-To-Market Pod:** Hiring of the APAC Regional General Manager, two Enterprise Account Executives, two bilingual Solutions Architects, and onboarding of at least three certified regional system-integrator partners.

### 3.2 Enterprise Security Certification Track (Q4 2026 Target)

Global enterprise procurement in APAC and regulated domestic verticals requires independent third-party security validation. EKA Tech's Information Security Steering Committee leads an accelerated certification program targeting full ISO/IEC 27001:2022 certification and SOC 2 Type II report issuance in Q4 2026. Key quarterly milestones include Stage-1 gap remediation completion in Q1 2026, Type II observation window kickoff in Q2 2026, independent penetration testing and Stage-2 external audit in Q3 2026, and formal certificate issuance and customer Trust Center publication in Q4 2026.

## 4. Enhanced OKR Governance and Execution Discipline

Scaling to four product pillars and multi-region operations requires tighter quarterly coordination and earlier risk visibility. While retaining EKA Tech's core OKR discipline, Version 2.0 introduces explicit cross-pillar dependency contracts and AI evaluation quality gates alongside commercial OKRs.

### 4.1 OKR Design and Quality Guardrails

Every functional department maintains no more than four Objectives per quarter, each supported by three to five measurable Key Results. To prevent uncontrolled AI feature deployment at the expense of enterprise safety, any AI Platform Key Result involving production rollout must include a paired quality guardrail metric (such as citation accuracy, ACL leakage zero-tolerance checks, or P95 response latency thresholds).

### 4.2 Quarterly Operating Cadence

The formal quarterly OKR review remains anchored on the last Friday of each quarter, led by the Chief Executive Officer with mandatory participation from all Executive Leadership Team members, Regional General Managers, and the Chief Information Security Officer.

| Governance Event | Schedule | Chair | Key Review Scope | Binding Deliverable |
| :--- | :--- | :--- | :--- | :--- |
| Cross-Pillar Dependency Freeze | Week 10 of quarter (Friday) | Chief Operating Officer | AI Platform, Core, Security & APAC dependencies | Signed inter-pillar dependency contract |
| Draft OKR Calibration | Week 11 of quarter (Wednesday) | Strategy Office | Alignment to 45% ARR & Q3/Q4 strategic gates | Calibrated quarterly OKR portfolio |
| Quarterly OKR Review | Last Friday of each quarter | Chief Executive Officer | Audited scoring (0.00–1.00) & variance diagnosis | Executive scorecard & Board summary extract |
| Monthly Executive Risk & OKR Pulse | First Thursday of every month | CEO & Risk Chair | Red/Amber KRs, APAC readiness, Security audit track | Action register with 14-day owner deadlines |
| Annual Strategy Refresh Summit | October (Week 2) | CEO & Strategy Office | 3-year rolling horizon & capital envelope review | Next-year operating plan proposal for Board |

## 5. Performance Grading, Variance Accountability, and Escalation

Quarterly scoring strictly uses verified telemetry extracted from Finance ERP, CRM pipeline logs, production observability dashboards, and security audit trackers. `Committed` Key Results—including the Q3 2026 APAC launch readiness gates and the Q4 2026 enterprise security certification milestones—require 1.00 completion; any score below 0.85 triggers an automatic executive recovery review within five business days. `Aspirational` Key Results are deemed successful at 0.70 or higher.

When a `Committed` milestone shows slippage exceeding two weeks during the Monthly Executive Pulse, the accountable executive must submit a structured Corrective Action Brief detailing root causes, mitigation options, incremental budget or headcount tradeoffs, and downstream customer impacts. Unapproved deferral of security certification tasks or ACL compliance deliverables to accelerate commercial feature releases is strictly prohibited under executive governance policy.

## 6. Governance Ownership and Revision Control

The Chief Executive Officer owns this strategic roadmap, supported by the Strategy Office for operational orchestration and quarterly compliance tracking. Any mid-year adjustment to the 45% ARR growth target, pillar funding boundaries exceeding 10% of R&D budget, APAC entry schedule, or enterprise security certification timeline requires formal approval by the Executive Leadership Team and ratification by the Board of Directors. Version 2.0 takes full effect on January 1, 2026 and supersedes all conflicting provisions of Version 1.0.
````

---

## 14. `FIN-BUD-001_v1`

- **Item ID:** `FIN-BUD-001_v1` ([FIN-BUD-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/finance/FIN-BUD-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["finance"]`
- **Content SHA-256:** `8eef2b651b58e51b3f37b12820438a02d2c3d48f96821256d14c18f1f002bc07`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** Chính sách quản lý ngân sách nội bộ nhóm Finance.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: FIN-BUD-001
title: "Departmental Budget Planning and Variance Control Policy"
language: en
group_slugs: ["finance"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Departmental Budget Planning and Variance Control Policy

**Document ID:** FIN-BUD-001  
**Version:** 1.0  
**Effective Date:** January 1, 2026  
**Policy Owner:** Financial Planning & Analysis (FP&A), EKA Tech  
**Access Classification:** Internal — Finance Group (`finance`)

## 1. Purpose, Scope and Budget Governance

### 1.1 Policy Objective
This policy defines EKA Tech's structured methodology for annual operating and capital budget formulation, rolling quarterly forecast refreshes, monthly actual-versus-budget variance monitoring, and mid-year budget reallocations. Disciplined financial planning aligns departmental spending with strategic revenue targets, protects operating margins and cash runway, and enforces transparent executive accountability across every corporate cost center.

### 1.2 Scope and Fiscal Calendar
This policy governs all organizational departments, engineering squads, commercial units, and corporate support functions operating within EKA Tech. EKA Tech observes a calendar fiscal year running from **January 1 through December 31**, subdivided into four fiscal quarters (Q1: Jan–Mar, Q2: Apr–Jun, Q3: Jul–Sep, Q4: Oct–Dec). All budgets are maintained in both local functional currency (VND) and consolidated reporting currency (USD) using fixed annual planning exchange rates published by FP&A prior to budget kickoff.

### 1.3 Roles and Cost Center Ownership
Each operational department is assigned a unique four-digit Cost Center Code and a designated **Budget Owner** (typically a Department Head or VP). Budget Owners bear direct responsibility for preparing realistic bottom-up spend estimates, authorizing requisitions within their approved envelope, participating in quarterly re-forecasting, and explaining material deviations from plan. The FP&A team acts as central coordinator, challenging assumptions, consolidating company-wide profit-and-loss (P&L) models, and advising the Chief Financial Officer (CFO) and Executive Committee.

## 2. Annual Budget Planning Cycle and November 15 Lock

### 2.1 Zero-Based and Driver-Based Budgeting Methodology
EKA Tech employs a hybrid driver-based and zero-based budgeting approach. Core recurring spend—such as headcount salaries, payroll taxes, cloud production infrastructure, and enterprise software licenses—is modeled from operational drivers (approved hiring plans, customer volume growth, and contracted license seats). Discretionary non-headcount categories—including marketing campaigns, external consulting, travel and entertainment (T&E), and team events—are justified from zero each year rather than automatically rolled forward from prior-year spend.

### 2.2 Annual Planning Calendar and Mandatory Lock Date
To ensure executive leadership and the Board of Directors have finalized operating allocations well ahead of the new fiscal year, EKA Tech enforces a strict annual budgeting schedule culminating in an **annual budget lock on November 15** each calendar year:

| Planning Milestone | Target Date | Responsible Parties | Required Deliverable |
|---|---|---|---|
| Strategic Targets & Planning Assumptions Release | September 15 | CEO, CFO, FP&A | Top-down revenue targets, hiring envelopes, FX planning rate |
| Departmental Bottom-Up Budget Submissions | October 15 | All Budget Owners | Cost center OpEx, CapEx, and Headcount templates in FP&A portal |
| FP&A Challenge & Cross-Department Consolidation | October 16 – October 31 | FP&A + Department VPs | Consolidated P&L draft, headcount reconciliation, gap analysis |
| Executive Committee Budget Review & Trade-Offs | November 1 – November 10 | CEO, CFO, Executive Team | Final adjustments to departmental envelopes and strategic reserves |
| **Annual Budget Lock** | **November 15** | **CFO & FP&A** | **Frozen baseline annual budget uploaded to ERP; no further baseline edits** |
| Board of Directors Formal Ratification | First week of December | CFO, CEO, Board | Ratified FY operating plan and authorized Q1 hiring requisitions |

Once the annual budget lock occurs on **November 15**, baseline budget figures in the ERP system are permanently frozen as the official "Original Plan" benchmark for the entire upcoming fiscal year. Subsequent changes in business outlook are captured exclusively through the quarterly forecast refresh mechanism rather than rewriting the locked November 15 baseline.

### 2.3 Budget Categories and Cost Classification
Departmental submissions must separate spending cleanly into four distinct control pools:
1. **Personnel & Compensation (Headcount Pool):** Base salaries (aligned with synthetic corporate bands), statutory payroll contributions, variable KPI bonus accruals, and recruiting fees. Unspent headcount dollars resulting from delayed hiring may not be repurposed into discretionary vendor spend without CFO authorization.
2. **Operating Expenses (OpEx Pool):** Cloud hosting, SaaS subscriptions, marketing programs, professional services, travel and hospitality, office rent, and training.
3. **Capital Expenditures (CapEx Pool):** Capitalized laptops, server equipment, office build-outs, and furniture meeting the $1,000 unit capitalization threshold specified in `FIN-PRC-002`.
4. **Corporate Contingency Reserve:** A central buffer (3% to 5% of total OpEx) managed exclusively by the CFO to absorb unforeseen regulatory, macroeconomic, or emergency security costs.

## 3. Quarterly Forecast Refresh Protocol

### 3.1 Rolling Quarterly Re-Forecasting Cadence
Because technology markets and hiring velocity evolve throughout the year, EKA Tech conducts a mandatory **quarterly forecast refresh** at the beginning of every fiscal quarter (Q1 refresh in April covering Q2–Q4, Q2 refresh in July covering Q3–Q4, and Q3 refresh in October covering Q4). Actual closed results from completed months are locked into the model, while remaining quarters of the fiscal year are updated with refreshed revenue projections, revised start dates for open headcount requisitions, and updated cloud consumption trajectories.

### 3.2 Forecast Submission and Sign-Off Deadlines
By **Business Day 6** following quarter close, Accounting publishes final departmental actuals. Budget Owners must update their remaining-year forecast templates in the FP&A planning workspace by **Business Day 10**, documenting key operational drivers behind any revision exceeding 5% of prior forecast. FP&A consolidates the updated full-year outlook and presents the Quarterly Forecast Package to the CFO and Executive Committee by Business Day 15. Importantly, a quarterly forecast refresh updates cash-flow visibility and executive projections, but does not automatically grant incremental spending authority above the locked November 15 annual budget without formal supplemental approval.

## 4. Monthly Variance Monitoring and CFO Escalation Controls

### 4.1 Variance Analysis Thresholds and Mandatory CFO Narrative
Within 7 business days after each month-end close, FP&A distributes the Departmental Budget-vs-Actuals Scorecard to all Budget Owners and executive leadership. Strict variance accountability applies to both monthly and quarterly actual results compared against the locked annual budget and latest quarterly forecast.

Specifically, any departmental line-item or total cost center unfavorable variance exceeding 10% or $5,000 (triggered whenever either the percentage or absolute dollar threshold is breached) requires a formal written CFO narrative explanation submitted by the Budget Owner within 5 business days of scorecard publication. The escalation framework is detailed below:

| Variance Severity Tier | Monthly / Quarterly Unfavorable Variance Trigger | Required Explanation & Documentation | Review & Approval Authority |
|---|---|---|---|
| Tier 1 — Within Tolerance | <= 5% and <= $2,500 | No written memo required; routine FP&A tracking | Budget Owner |
| Tier 2 — Advisory Watch | > 5% to 10% (and <= $5,000) | Brief 2–3 line commentary inside FP&A variance portal | FP&A Manager + Department Head |
| Tier 3 — Material Variance (CFO Escalation) | **> 10% or > $5,000** | **Formal written CFO narrative explanation (Root Cause + Recovery Plan)** | **CFO + Department VP** |
| Tier 4 — Critical Overrun | > 20% or > $25,000 (or cumulative YTD > 10%) | Mandatory CFO narrative + immediate freeze on discretionary POs | CFO + CEO |

### 4.2 Required Content of a CFO Narrative Explanation
A compliant CFO narrative explanation memo must address four explicit elements:
1. **Timing vs. Permanent Classification:** Clearly distinguish whether the overrun represents a timing shift (e.g., an annual invoice billed in March instead of April that will self-correct next quarter) or a permanent structural cost increase.
2. **Root Cause Attribution:** Identify specific drivers such as unplanned cloud compute spikes, vendor price hikes, unbudgeted contractor backfill, or misclassified GL journal entries.
3. **Mitigation and Offset Plan:** Detail concrete offsetting savings within the same cost center over the remaining quarters to return full-year spend to budget.
4. **Forward Forecast Impact:** Confirm whether the variance alters the full-year outlook in the upcoming quarterly forecast refresh.

Favorable variances (underspending) exceeding 15% or $15,000 also require a brief FP&A note to verify that planned strategic initiatives are not stalled and that all incurred vendor liabilities have been properly accrued.

## 5. Budget Reallocations, Supplemental Requests and Year-End Rules

### 5.1 Intra-Departmental Reallocations and Supplemental Funding
Budget Owners may reallocate up to $10,000 per quarter across non-headcount OpEx sub-accounts within their own cost center (for example, shifting funds from conference travel to digital marketing) upon FP&A logging. Transfers between separate departments, conversions between CapEx and OpEx pools, or use of unspent headcount savings for vendor spend require explicit CFO approval. Requests for new incremental funding outside the locked November 15 budget require a formal Supplemental Budget Request demonstrating incremental ROI or regulatory necessity, approved by the CFO (up to $50,000) or CEO and Board Chair (above $50,000).

### 5.2 Prohibition of Year-End "Use-It-or-Lose-It" Spending
Unspent departmental budget balances expire cleanly at 11:59 PM on December 31 and do not automatically roll over into the following fiscal year. EKA Tech strictly prohibits accelerated fourth-quarter "use-it-or-lose-it" spending, unnecessary prepayments, or artificial purchase orders designed solely to exhaust remaining allocations. Procurement and FP&A review all discretionary requisitions submitted after November 15 to verify genuine current-year operational delivery and adherence to accrual accounting rules.
````

---

## 15. `FIN-TAX-001_v1`

- **Item ID:** `FIN-TAX-001_v1` ([FIN-TAX-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/finance/FIN-TAX-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: docx`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["finance"]`
- **Content SHA-256:** `031e236fc799cff1a28c443a85599c88a5ea36d744aa3a2cd6f2774fb960666c`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** Chính sách lưu trữ chứng từ kế toán và tuân thủ thuế.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: FIN-TAX-001
title: "Hướng dẫn chứng từ thuế GTGT, thuế TNCN và quyết toán cuối năm"
language: vi
group_slugs: ["finance"]
version: 1
effective_from: "2026-01-01"
target_format: docx
fixture_kind: standard
length_exception_reason: null
---

# Hướng dẫn chứng từ thuế GTGT, thuế TNCN và quyết toán cuối năm

**Mã tài liệu:** FIN-TAX-001  
**Phiên bản:** 1.0  
**Ngày hiệu lực:** 01/01/2026  
**Đơn vị ban hành:** Bộ phận Kế toán Thuế – Phòng Tài chính, EKA Tech  
**Phạm vi truy cập:** Nội bộ nhóm Tài chính (`finance`)

## 1. Mục đích và phạm vi áp dụng

### 1.1 Mục đích và trách nhiệm tuân thủ
Tài liệu này hướng dẫn quy chuẩn kiểm tra hóa đơn thuế giá trị gia tăng (GTGT) đầu vào, quy trình khấu trừ thuế thu nhập cá nhân (TNCN), thời hạn nộp hồ sơ đăng ký giảm trừ gia cảnh, quy trình quyết toán thuế cuối năm và tiêu chuẩn lưu trữ chứng từ kế toán tại Công ty Cổ phần Công nghệ EKA Tech (**EKA Tech**). Mục tiêu là bảo đảm kê khai thuế chính xác, đúng hạn pháp định, tối ưu quyền lợi khấu trừ hợp pháp cho doanh nghiệp và người lao động, đồng thời loại trừ rủi ro truy thu khi cơ quan thuế thanh kiểm tra.

Hướng dẫn áp dụng cho Bộ phận Kế toán Thuế, Kế toán Thanh toán, Phòng Nhân sự và toàn thể cán bộ nhân viên EKA Tech có phát sinh nghĩa vụ thuế TNCN hoặc nộp chứng từ chi phí.

## 2. Quy chuẩn chứng từ và điều kiện khấu trừ thuế GTGT đầu vào

### 2.1 Tiêu chuẩn hóa đơn GTGT điện tử hợp lệ
Khoản mua sắm hàng hóa, dịch vụ của EKA Tech chỉ được khấu trừ thuế GTGT đầu vào và tính chi phí được trừ khi có hóa đơn GTGT điện tử đáp ứng đủ ba điều kiện:
- **Đúng thông tin pháp nhân:** Ghi chính xác tên Công ty Cổ phần Công nghệ EKA Tech, mã số thuế và địa chỉ trụ sở đăng ký kinh doanh.
- **Đủ định dạng điện tử:** Bao gồm cả tệp PDF thể hiện và tệp XML gốc có chữ ký số hợp lệ của bên bán cùng mã xác thực cơ quan thuế.
- **Tình trạng nhà cung cấp hợp pháp:** Kế toán Thanh toán phải tra cứu mã số thuế nhà cung cấp trên cổng Tổng cục Thuế xác nhận đơn vị bán đang hoạt động bình thường, không thuộc diện bỏ địa chỉ kinh doanh hoặc bị cưỡng chế hóa đơn.

### 2.2 Điều kiện thanh toán không dùng tiền mặt và xử lý hóa đơn sai sót
Hóa đơn mua hàng hóa, dịch vụ có tổng giá trị thanh toán từ 20.000.000 VND trở lên (hoặc nhiều hóa đơn cùng một nhà cung cấp trong cùng ngày cộng gộp từ 20.000.000 VND trở lên) bắt buộc thanh toán chuyển khoản từ tài khoản ngân hàng của EKA Tech sang tài khoản ngân hàng của doanh nghiệp bán. Khoản thanh toán tiền mặt hoặc từ tài khoản cá nhân sai quy định sẽ không được khấu trừ thuế GTGT và bị loại khỏi chi phí hợp lý.

Khi phát hiện hóa đơn đầu vào sai mã số thuế, đơn giá hoặc thuế suất, Kế toán Thanh toán không hạch toán khấu trừ mà yêu cầu nhà cung cấp xuất hóa đơn điều chỉnh hoặc thay thế kèm biên bản xác nhận. Hóa đơn bỏ sót được phép kê khai bổ sung trước thời điểm cơ quan thuế công bố quyết định thanh tra tại doanh nghiệp.

## 3. Khấu trừ thuế TNCN và đăng ký giảm trừ gia cảnh

### 3.1 Nguyên tắc khấu trừ thuế TNCN hàng tháng
EKA Tech thực hiện khấu trừ thuế TNCN tại nguồn đối với toàn bộ thu nhập từ tiền lương, tiền công và tiền thưởng:
- **Hợp đồng lao động từ 03 tháng trở lên:** Khấu trừ theo Biểu thuế lũy tiến từng phần (7 bậc từ 5% đến 35%) sau khi trừ bảo hiểm bắt buộc và các khoản giảm trừ gia cảnh hợp lệ.
- **Hợp đồng dưới 03 tháng, thử việc hoặc cộng tác viên:** Khấu trừ 10% cho mỗi lần chi trả từ 2.000.000 VND trở lên, trừ khi cá nhân có mã số thuế và nộp Bản cam kết thu nhập hợp lệ (Mẫu 08/CK-TNCN).
- **Khoản phụ cấp miễn thuế:** Phụ cấp ăn trưa đúng định mức, công tác phí theo quy chế tài chính và hỗ trợ điện thoại theo hạn mức được miễn tính thuế TNCN.

### 3.2 Thời hạn nộp hồ sơ giảm trừ gia cảnh trước ngày 20 hàng tháng
Nhân viên có người phụ thuộc hợp pháp (con dưới 18 tuổi, con đang học đại học không có thu nhập vượt ngưỡng, hoặc cha mẹ ngoài độ tuổi lao động không có thu nhập vượt chuẩn) được đăng ký giảm trừ gia cảnh để giảm số thuế TNCN tạm nộp hàng tháng.

Để Bộ phận Kế toán Thuế kịp thẩm định, đăng ký mã số thuế người phụ thuộc và cập nhật bảng lương, nhân viên phải nộp đầy đủ hồ sơ đăng ký giảm trừ gia cảnh trước ngày 20 hàng tháng trên cổng Nhân sự – Kế toán. Hồ sơ hợp lệ nộp trước ngày 20 sẽ được áp dụng tính giảm trừ ngay trong kỳ lương của tháng đó; hồ sơ nộp từ ngày 20 trở đi sẽ tự động chuyển sang áp dụng từ kỳ tính thuế tháng liền sau.

### 3.3 Thành phần hồ sơ người phụ thuộc và nghĩa vụ cập nhật
Hồ sơ gồm bản đăng ký người phụ thuộc (Mẫu 07/ĐK-NPT-TNCN) kèm bản chụp rõ nét giấy tờ chứng minh: giấy khai sinh và số định danh cá nhân (với con dưới 18 tuổi); thẻ sinh viên hoặc xác nhận nhà trường năm học hiện tại (với con từ 18 tuổi đang học đại học/cao đẳng); giấy tờ chứng minh quan hệ thân nhân, căn cước công dân và xác nhận khuyết tật hoặc bệnh án nếu trong độ tuổi lao động (với cha mẹ). Nhân viên phải thông báo bằng văn bản trong vòng 15 ngày nếu người phụ thuộc chấm dứt điều kiện giảm trừ nhằm tránh rủi ro truy thu thuế.

## 4. Quy trình quyết toán thuế TNCN cuối năm

### 4.1 Ủy quyền quyết toán thuế qua EKA Tech
Chậm nhất ngày 28 tháng 02 hàng năm, Phòng Tài chính phát hành thông báo quyết toán thuế TNCN. Nhân viên đủ điều kiện ký Giấy ủy quyền quyết toán (Mẫu 08/UQ-QTT-TNCN) cho EKA Tech thực hiện thay khi có hợp đồng lao động từ 03 tháng trở lên, vẫn đang làm việc tại thời điểm ủy quyền và chỉ có duy nhất một nguồn thu nhập tiền lương tại EKA Tech (hoặc có thu nhập vãng lai bình quân tháng không quá 10.000.000 VND đã khấu trừ đủ 10% và không yêu cầu quyết toán phần này).

### 4.2 Tự quyết toán và cấp chứng từ khấu trừ điện tử
Nhân viên nghỉ việc trong năm, có từ hai nguồn thu nhập tiền lương chính trở lên hoặc có nhu cầu trực tiếp hoàn thuế sẽ tự quyết toán với cơ quan thuế chậm nhất vào ngày cuối cùng của tháng thứ 4 năm liền sau. Trong vòng 07 ngày làm việc từ khi nhận đề nghị, Bộ phận Kế toán Thuế xuất **Chứng từ khấu trừ thuế TNCN điện tử** kèm Thư xác nhận thu nhập ký số gửi tới email cá nhân của nhân viên. Khoản thuế nộp thừa sau quyết toán ủy quyền được hoàn trả vào tài khoản lương trong kỳ lương tháng 4.

## 5. Lưu trữ chứng từ kế toán và hồ sơ thuế tối thiểu 10 năm

### 5.1 Thời hạn lưu trữ bắt buộc 10 năm
Tuân thủ Luật Kế toán và chính sách quản trị nội bộ, EKA Tech quy định **toàn bộ chứng từ kế toán dùng trực tiếp để ghi sổ và lập báo cáo tài chính, hóa đơn GTGT điện tử đầu vào – đầu ra, tờ khai thuế, hồ sơ giảm trừ gia cảnh, giấy ủy quyền quyết toán thuế TNCN và sổ kế toán phải được lưu trữ tối thiểu 10 năm** kể từ ngày kết thúc kỳ kế toán năm. Hồ sơ tài sản cố định, góp vốn và biên bản thanh tra thuế có thể lưu trữ vĩnh viễn theo chỉ định của Giám đốc Tài chính.

### 5.2 Bảo quản, sao lưu và tiêu hủy chứng từ hết hạn
Chứng từ bản giấy được đóng tập theo tháng và bảo quản trong kho hồ sơ chống ẩm có kiểm soát ra vào. Toàn bộ tệp XML/PDF hóa đơn, tờ khai điện tử và sao kê ngân hàng được sao lưu hằng ngày trên kho đám mây bất biến (Immutable Cloud Archive) tại hai vùng dữ liệu độc lập. Sau khi hết hạn lưu trữ 10 năm và đã hoàn tất thanh kiểm tra quyết toán thuế, Kế toán trưởng trình CFO thành lập Hội đồng Tiêu hủy và lập Biên bản tiêu hủy lưu trữ vĩnh viễn làm bằng chứng kiểm toán.
````
