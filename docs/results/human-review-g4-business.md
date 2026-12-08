# G4 · Đánh giá nhân sự và tuyển dụng — đã xác nhận nghiệp vụ, chờ Human Review

Ngày 2026-12-08. Bản trước tại commit `291b5d3`, bản sau là workspace hiện tại. Sau xác nhận nghiệp vụ G4, đã bổ sung câu làm rõ tháng 10 và phê duyệt lương ngoài kỳ tại HR-PRF. HR-REC giữ nguyên. Riêng HR-TRN thuộc G3.2 đã được sửa một ô tier sau xác nhận của người dùng. Người dùng đã Accept nghiệp vụ G4.1 và G4.2 với các điều kiện về bảo mật và đồng bộ ma trận. Các dòng đề xuất bên dưới nay được đọc cùng xác nhận này. Human Review toàn văn/hash và từng benchmark vẫn chờ người dùng xác nhận, review_log giữ nguyên.

## G4.1 · Tách lịch đánh giá và ngày hiệu lực lương/thưởng

**Trước sửa — HR-PRF §2.1:** kỳ June hỗ trợ mid-year promotions. Kỳ December chốt merit salary, bonus, phần lớn promotions, hiệu lực January 1 hoặc February 1 theo Finance. Điều này không khớp FIN-SAL v2 đã nêu ngày 01/04, ngày 01/10 và thưởng KPI tháng 1.

**Sau sửa:** giữ hai kỳ đánh giá June và December. Kỳ June tạo đề xuất thăng bậc, không tự làm thay đổi lương ngay khi được đánh giá. Finance governs effective pay date. Kết quả December là đầu vào cho quyết định đãi ngộ/thăng bậc. HR-PRF dẫn FIN-SAL v2: regular merit hiệu lực 01/04, kỳ 01/10 dành cho thăng bậc đã duyệt, KPI bonus chi trả tháng 1 theo eligibility của Finance.

**Lý do:** kết quả đánh giá và ngày thay đổi lương là hai mốc nghiệp vụ khác nhau. Chính sách tài chính chuyên biệt quyết định hiệu lực chi trả, tránh suy ra tự tăng lương January/February từ lịch review December.

**Điều kiện cần giữ khi duyệt:** FIN-SAL §4.1 cũng cho xét thăng bậc thường niên vào tháng 4. Tháng 10 dành riêng cho thăng bậc, không có nghĩa thăng bậc chỉ được tháng 10. FIN-SAL §5 yêu cầu Giám đốc Nhân sự + CFO + CEO cho điều chỉnh lương ngoài tháng 4/10. Ngoại lệ thăng bậc sớm/out-of-cycle trong HR-PRF §4.2 có CHRO + CEO không tự miễn chữ ký CFO nếu kéo theo thay đổi lương ngoài kỳ. Không sửa thêm các điều khoản này trong lượt hiện tại.

**Phạm vi ACL:** lịch lương 01/04, 01/10 và tháng thưởng KPI vốn ở FIN-SAL ACL finance, nay các facts lịch này được chép vào HR-PRF ACL hr/management. Người dùng đã đồng ý chia sẻ chọn lọc các facts lịch này trong G4.1, không mở bảng lương, mức thưởng hay ngân sách. Không mở toàn bộ FIN-SAL, không chép salary bands hoặc mức thưởng cá nhân vào HR-PRF.

**Trạng thái nghiệp vụ:** người dùng đã Accept G4.1. Human Review toàn văn/hash còn chờ. Toàn văn/hash bên dưới là bước riêng.

**Benchmark liên quan:** test-023/test-074/test-mt-08:3 dẫn HR-PRF cho PIP, phần PIP không đổi trong diff này. test-028, test-043, test-063, test-134 thuộc FIN-SAL, dùng để đối chiếu chu kỳ và điều kiện. Principal employee_finance không có hr/management nên HR-PRF không tự trở thành alternative evidence cho các câu này. Không có câu dev/test hiện tại cần đổi nhãn unauthorized chỉ vì công bố các facts lịch này trong phạm vi hr/management. Không chạy retrieval để đưa ra nhận xét này.

## G4.2 · Đồng bộ thẩm quyền duyệt tuyển dụng với MGT-GOV v2

**Trước sửa — HR-REC §2.1 bước 1:** trong định biên do GĐ Bộ phận + Trưởng phòng HR duyệt trong 2 ngày làm việc. Ngoài định biên cần bổ sung CFO + CEO. Chưa phân biệt đầy đủ proposer, reviewer và final approver, chưa tách Director trở lên hoặc bổ sung bước APAC theo MGT-GOV.

**Sau sửa:**

| Loại yêu cầu | Đề xuất | Thẩm định | Phê duyệt cuối | Điều kiện thêm |
| --- | --- | --- | --- | --- |
| Trong định biên, Chuyên viên đến Quản lý cấp trung | Trưởng bộ phận | HR | VP phụ trách khối + GĐ Nhân sự | Mục tiêu xử lý 2 ngày làm việc |
| Ngoài định biên hoặc từ Director trở lên | VP phụ trách khối | HR + CFO | CEO | Director vẫn đi luồng này dù còn trong định biên |
| Tuyển tại APAC | Theo luồng phù hợp bên trên | Bổ sung rà soát khung lương và nghĩa vụ lao động sở tại | Theo luồng phù hợp bên trên | Không thay thế các cấp duyệt |

**Lý do:** MGT-GOV v2 §2.1 và §2.2 là ma trận quản trị đang hiệu lực. HR-REC cần cùng trách nhiệm và cấp duyệt. Hai ngày làm việc là mục tiêu xử lý requisition, khác SLA phản hồi ứng viên ≤5 ngày làm việc, screening ≤3 ngày và nhập scorecard ≤24 giờ.

**Phạm vi ACL:** quy trình tuyển dụng trong MGT-GOV management nay được nhắc lại trong HR-REC hr/management. Người dùng đã Accept ma trận G4.2, gồm các facts tuyển dụng này cho HR. ACL của toàn bộ MGT-GOV giữ nguyên.

**Trạng thái nghiệp vụ:** người dùng đã Accept G4.2. Human Review toàn văn/hash còn chờ.

**Benchmark liên quan:** dev-018 hỏi bước bổ sung APAC. HR-REC mới có nguồn VI tương đương MGT-GOV và principal manager_general đọc được management. G4 đã được xác nhận, bản alternative sufficient mapping cho dev-018 đã lưu ở pending/g4-equivalent-evidence.jsonl để tổng hợp, chưa materialize vào locked gold. test-005/test-065 dẫn HR-REC về referral, các con số 5/12/20 triệu và điều kiện chi trả không đổi trong diff. test-112 vẫn từ chối với employee_general vì cả HR-REC hr/management và MGT-GOV management đều không cấp quyền cho all. test-144 và test-mt-12:2 thiếu cấp bậc nên vẫn ambiguous.

## Metadata và content_sha256 bản hiện tại

| ID | Language | Version | ACL | Effective date | Target format | content_sha256 |
| --- | --- | --- | --- | --- | --- | --- |
| HR-PRF-001 | en | 1 | ["hr", "management"] | "2026-01-01" | docx | 265b0e2bfef135bf98d7c5a876dfd35de77dc4d6ac477f1f59ee38f9877af314 |
| HR-REC-001 | vi | 1 | ["hr", "management"] | "2026-01-01" | pdf | e838df5ace567032c8ac17815cdb6962f79bf50d7a6adb8d166689822a8584b6 |

## Toàn bộ diff và toàn văn sau sửa

### HR-PRF-001

Nguồn: [HR-PRF-001.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/hr/HR-PRF-001.md>).

SHA-256 trước: `b2a9c759bb209260fede68b2c854cc35f565e77d06702d2667092f67f3011786`. SHA-256 hiện tại: `265b0e2bfef135bf98d7c5a876dfd35de77dc4d6ac477f1f59ee38f9877af314`.

```diff
diff --git a/data/synthetic/sources/hr/HR-PRF-001.md b/data/synthetic/sources/hr/HR-PRF-001.md
index ea04576..393653d 100644
--- a/data/synthetic/sources/hr/HR-PRF-001.md
+++ b/data/synthetic/sources/hr/HR-PRF-001.md
@@ -42,8 +42,8 @@ Performance is weighted equally across **Results Delivery (50%)**—impact again
 
 EKA Tech conducts formal performance reviews on a **semi-annual cycle in June and December** of each calendar year:
 
-1. **Mid-Year Performance Review (June Cycle):** Covers performance from January 1 through June 30. Self-assessments open on June 1, peer feedback closes on June 10, manager drafts are submitted by June 17, cross-functional calibration convenes between June 18 and June 24, and final calibrated ratings are delivered in 1:1 conversations before June 30. The June cycle supports mid-year promotions for exceptional candidates, role-scope realignments, and formal PIP initiation or closure.
-2. **Year-End Annual Performance Review (December Cycle):** Covers performance from July 1 through December 31 while synthesizing full-year trajectory. Self-assessments open on December 1, peer feedback closes on December 10, manager drafts are submitted by December 16, division and executive calibration panels convene between December 17 and December 23, and final review statements are published by December 30. Annual merit salary adjustments, performance bonuses, and the majority of grade promotions are finalized during the December cycle and take effect on January 1 or February 1 of the following year as approved by Finance.
+1. **Mid-Year Performance Review (June Cycle):** Covers performance from January 1 through June 30. Self-assessments open on June 1, peer feedback closes on June 10, manager drafts are submitted by June 17, cross-functional calibration convenes between June 18 and June 24, and final calibrated ratings are delivered in 1:1 conversations before June 30. The June cycle supports promotion recommendations for exceptional candidates, role-scope realignments, and formal PIP initiation or closure. The Finance salary cycle governs the effective date of any resulting pay change.
+2. **Year-End Annual Performance Review (December Cycle):** Covers performance from July 1 through December 31 while synthesizing full-year trajectory. Self-assessments open on December 1, peer feedback closes on December 10, manager drafts are submitted by December 16, division and executive calibration panels convene between December 17 and December 23, and final review statements are published by December 30. The December performance results inform compensation and promotion decisions. Under `FIN-SAL-001` v2.0, regular merit salary adjustments take effect on April 1, the October 1 salary adjustment cycle is reserved for approved promotions, and the annual KPI bonus is paid in January subject to that policy’s eligibility rules. The October cycle is promotion-only, not a regular company-wide merit-adjustment cycle. Any pay adjustment outside the April and October cycles requires joint written approval from the HR Director, CFO, and CEO under `FIN-SAL-001` Section 5.1; an out-of-cycle promotion approval does not waive this pay-approval requirement.
 
 ### 2.2 Multi-Rater Input and Evidence Standards
```

```markdown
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

During the 60-day PIP period, the Direct Manager and HRBP conduct mandatory documented progress reviews at four formal checkpoints: **Day 15, Day 30, Day 45, and Day 60**. After each checkpoint, the manager uploads a concise written summary noting completed milestones, outstanding gaps, and coaching actions, which the employee may annotate with their own comments.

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
```

### HR-REC-001

Nguồn: [HR-REC-001.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/hr/HR-REC-001.md>).

SHA-256 trước: `eea2747d63797a3accf9f6722e24a22796cb8c50d88ca7623af6ef9f6fde696a`. SHA-256 hiện tại: `e838df5ace567032c8ac17815cdb6962f79bf50d7a6adb8d166689822a8584b6`.

```diff
diff --git a/data/synthetic/sources/hr/HR-REC-001.md b/data/synthetic/sources/hr/HR-REC-001.md
index 17ccd31..923bedc 100644
--- a/data/synthetic/sources/hr/HR-REC-001.md
+++ b/data/synthetic/sources/hr/HR-REC-001.md
@@ -36,7 +36,7 @@ Quy trình áp dụng cho tất cả yêu cầu tuyển mới (thay thế hoặc
 
 ### 2.1 Khởi tạo yêu cầu tuyển dụng và sàng lọc hồ sơ
 
-1. **Bước 1 — Phê duyệt yêu cầu tuyển dụng (Headcount Requisition):** Quản lý tuyển dụng (Hiring Manager) tạo phiếu yêu cầu trên EKA ATS kèm mô tả công việc (JD), khung cấp bậc (L1–L6) và ngân sách lương. Yêu cầu trong định biên ngân sách năm do Giám đốc Bộ phận và Trưởng phòng Nhân sự phê duyệt trong 2 ngày làm việc; yêu cầu ngoài định biên cần phê duyệt bổ sung của Giám đốc Tài chính và Tổng Giám đốc.
+1. **Bước 1 — Phê duyệt yêu cầu tuyển dụng (Headcount Requisition):** Quản lý tuyển dụng (Hiring Manager) tạo phiếu yêu cầu trên EKA ATS kèm mô tả công việc (JD), khung cấp bậc (L1–L6) và ngân sách lương. Theo `MGT-GOV-001` v2.0, Trưởng bộ phận đề xuất và HR thẩm định yêu cầu trong định biên đối với vị trí Chuyên viên đến Quản lý cấp trung. VP phụ trách khối và Giám đốc Nhân sự đồng phê duyệt cuối; mục tiêu xử lý là 2 ngày làm việc. Yêu cầu ngoài định biên hoặc từ cấp Director trở lên do VP phụ trách khối đề xuất, HR và CFO thẩm định, Tổng Giám đốc phê duyệt cuối. Với tuyển dụng tại APAC, hồ sơ cần thêm rà soát khung lương và nghĩa vụ lao động sở tại trước khi trình phê duyệt.
 2. **Bước 2 — Đăng tuyển và tìm nguồn ứng viên:** Bộ phận TA công bố vị trí trên cổng tuyển dụng nội bộ (ưu tiên giới thiệu nhân sự nội bộ trong 5 ngày đầu), website tuyển dụng và các kênh chuyên ngành.
 3. **Bước 3 — Sàng lọc hồ sơ (Screening):** Bộ phận TA rà soát hồ sơ và phỏng vấn sàng lọc qua điện thoại (15–20 phút) về động lực, kỹ năng nền tảng và kỳ vọng thu nhập, sau đó chuyển danh sách rút gọn cho Quản lý tuyển dụng trong vòng 3 ngày làm việc.
```

```markdown
---
fixture_id: HR-REC-001
title: "Quy trình tuyển dụng và thưởng giới thiệu ứng viên"
language: vi
group_slugs: ["hr", "management"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# QUY TRÌNH TUYỂN DỤNG VÀ THƯỞNG GIỚI THIỆU ỨNG VIÊN

**Mã quy trình:** HR-REC-001  
**Phiên bản:** 1.0  
**Đơn vị ban hành:** Phòng Nhân sự (Bộ phận Thu hút Nhân tài — TA) — Công ty Cổ phần Công nghệ EKA (EKA Tech)  
**Ngày hiệu lực:** 01/01/2026  
**Phân quyền lưu hành:** Phòng Nhân sự (`hr`) và Cấp Quản lý (`management`)  

---

## 1. Mục đích và phạm vi áp dụng

### 1.1 Mục đích

Quy trình **HR-REC-001** thiết lập tiêu chuẩn tuyển dụng minh bạch, bảo đảm chất lượng đầu vào nhân sự, cam kết thời gian phản hồi ứng viên (SLA) và quy định chính sách thưởng giới thiệu ứng viên nội bộ (Employee Referral Program) tại Công ty Cổ phần Công nghệ EKA (**EKA Tech**). Mọi hoạt động tuyển dụng nhân sự toàn thời gian cho tất cả các khối đều phải tuân thủ các bước và ngưỡng thẩm quyền quy định trong tài liệu này.

### 1.2 Phạm vi áp dụng và nguyên tắc tuyển dụng bình đẳng

Quy trình áp dụng cho tất cả yêu cầu tuyển mới (thay thế hoặc tăng định biên) của các phòng ban trực thuộc EKA Tech. EKA Tech cam kết tuyển dụng dựa trên năng lực chuyên môn, kinh nghiệm thực tiễn và mức độ phù hợp văn hóa, không phân biệt đối xử về giới tính, độ tuổi, tôn giáo hay xuất thân. Mọi dữ liệu cá nhân của ứng viên được quản lý tập trung trên hệ thống EKA ATS và bảo mật theo chính sách bảo vệ dữ liệu nội bộ.

---

## 2. Quy trình tuyển dụng chuẩn 6 bước và SLA phản hồi ứng viên

### 2.1 Khởi tạo yêu cầu tuyển dụng và sàng lọc hồ sơ

1. **Bước 1 — Phê duyệt yêu cầu tuyển dụng (Headcount Requisition):** Quản lý tuyển dụng (Hiring Manager) tạo phiếu yêu cầu trên EKA ATS kèm mô tả công việc (JD), khung cấp bậc (L1–L6) và ngân sách lương. Theo `MGT-GOV-001` v2.0, Trưởng bộ phận đề xuất và HR thẩm định yêu cầu trong định biên đối với vị trí Chuyên viên đến Quản lý cấp trung. VP phụ trách khối và Giám đốc Nhân sự đồng phê duyệt cuối; mục tiêu xử lý là 2 ngày làm việc. Yêu cầu ngoài định biên hoặc từ cấp Director trở lên do VP phụ trách khối đề xuất, HR và CFO thẩm định, Tổng Giám đốc phê duyệt cuối. Với tuyển dụng tại APAC, hồ sơ cần thêm rà soát khung lương và nghĩa vụ lao động sở tại trước khi trình phê duyệt.
2. **Bước 2 — Đăng tuyển và tìm nguồn ứng viên:** Bộ phận TA công bố vị trí trên cổng tuyển dụng nội bộ (ưu tiên giới thiệu nhân sự nội bộ trong 5 ngày đầu), website tuyển dụng và các kênh chuyên ngành.
3. **Bước 3 — Sàng lọc hồ sơ (Screening):** Bộ phận TA rà soát hồ sơ và phỏng vấn sàng lọc qua điện thoại (15–20 phút) về động lực, kỹ năng nền tảng và kỳ vọng thu nhập, sau đó chuyển danh sách rút gọn cho Quản lý tuyển dụng trong vòng 3 ngày làm việc.

### 2.2 Phỏng vấn chuyên môn, thẩm định và gửi thư mời nhận việc

4. **Bước 4 — Đánh giá chuyên môn và văn hóa:** Quy trình phỏng vấn tiêu chuẩn gồm tối đa 3 vòng (Vòng 1: Kiểm tra kỹ năng/bài tập thực hành hoặc phỏng vấn kỹ thuật cùng trưởng nhóm; Vòng 2: Phỏng vấn sâu về kiến trúc hệ thống hoặc tình huống quản trị cùng Quản lý tuyển dụng; Vòng 3: Đánh giá phù hợp văn hóa và chốt định hướng cùng Giám đốc Bộ phận và HRBP). Mọi thành viên hội đồng phải nhập phiếu chấm điểm (Scorecard) lên EKA ATS trong vòng 24 giờ sau buổi phỏng vấn.
5. **Bước 5 — Thẩm định tham chiếu và phát hành Offer Letter:** Với các vị trí từ cấp Senior (L3) trở lên, Bộ phận TA thực hiện kiểm tra tham chiếu tối thiểu 2 người quản lý cũ trước khi trình duyệt đề xuất lương và gửi Thư mời nhận việc chính thức.
6. **Bước 6 — Bàn giao hội nhập:** Ngay khi ứng viên ký xác nhận Offer Letter, Bộ phận TA chuyển hồ sơ sang HRBP để kích hoạt quy trình hội nhập nhân viên chính thức `HR-ONB-001`.

### 2.3 Cam kết SLA phản hồi ứng viên

Nhằm bảo vệ thương hiệu nhà tuyển dụng và tôn trọng thời gian của ứng viên, mã quy trình **HR-REC-001** quy định **SLA phản hồi ứng viên tối đa 5 ngày làm việc** kể từ khi tiếp nhận hồ sơ hợp lệ hoặc sau khi kết thúc mỗi vòng phỏng vấn. Trường hợp vị trí cần thêm thời gian đánh giá từ hội đồng cấp cao, chuyên viên TA bắt buộc gửi email cập nhật tiến độ cho ứng viên chậm nhất vào ngày làm việc thứ 4 và nêu rõ ngày dự kiến có kết quả cuối cùng.

---

## 3. Chính sách thưởng giới thiệu ứng viên (Employee Referral Bonus)

### 3.1 Mức thưởng giới thiệu theo cấp bậc

EKA Tech khuyến khích toàn thể nhân viên chính thức giới thiệu các ứng viên tài năng từ mạng lưới chuyên môn cá nhân thông qua cổng Referral trên EKA ATS. Mức thưởng giới thiệu ứng viên thành công là 5.000.000 VND (5 triệu đồng) cho cấp Junior, 12.000.000 VND (12 triệu đồng) cho cấp Senior và 20.000.000 VND (20 triệu đồng) cho cấp Lead, chi trả một lần sau khi ứng viên hoàn tất thử việc.

### 3.2 Điều kiện hợp lệ, thời điểm chi trả và đối tượng loại trừ

Để hồ sơ giới thiệu được ghi nhận hợp lệ, nhân viên giới thiệu phải tải CV ứng viên lên cổng Referral kèm thông tin xác nhận đã trao đổi trước với ứng viên, và hồ sơ đó chưa tồn tại trên hệ thống EKA ATS trong vòng 6 tháng gần nhất. Nếu có nhiều nhân viên cùng giới thiệu một ứng viên, quyền hưởng thưởng thuộc về người nộp hồ sơ hợp lệ đầu tiên theo dấu thời gian hệ thống.

Khoản thưởng giới thiệu được chi trả **100% một lần** vào kỳ lương tháng kế tiếp ngay **sau khi ứng viên được giới thiệu hoàn tất thành công giai đoạn thử việc 60 ngày** và ký Hợp đồng lao động chính thức, với điều kiện cả người giới thiệu và ứng viên vẫn đang làm việc bình thường (không trong thời gian báo trước nghỉ việc) tại thời điểm chi trả. Khoản thưởng này thuộc thu nhập chịu thuế thu nhập cá nhân theo quy định hiện hành.

Các đối tượng **không thuộc diện nhận thưởng giới thiệu** bao gồm: thành viên Ban Giám đốc điều hành (C-level), toàn bộ nhân sự thuộc Phòng Nhân sự và Bộ phận Tuyển dụng (TA), cũng như Quản lý tuyển dụng trực tiếp hoặc thành viên hội đồng phỏng vấn của chính vị trí được giới thiệu. Chương trình thưởng giới thiệu không áp dụng đối với hồ sơ tuyển thực tập sinh hoặc cộng tác viên ngắn hạn.

---

## 4. Bảng mức thưởng giới thiệu và cam kết SLA tuyển dụng (HR-REC-001)

| Hạng mục / Cấp bậc tuyển dụng | Mức thưởng giới thiệu (VND) | Thời điểm chi trả | SLA xử lý tiêu chuẩn |
|---|---|---|---|
| Cấp Junior (L1–L2) | 5.000.000 VND (5 triệu) | Kỳ lương sau khi đạt thử việc 60 ngày | Phản hồi ứng viên ≤ 5 ngày làm việc |
| Cấp Senior (L3–L4) | 12.000.000 VND (12 triệu) | Kỳ lương sau khi đạt thử việc 60 ngày | Phản hồi ứng viên ≤ 5 ngày làm việc |
| Cấp Lead / Principal / Manager (L5+) | 20.000.000 VND (20 triệu) | Kỳ lương sau khi đạt thử việc 60 ngày | Phản hồi ứng viên ≤ 5 ngày làm việc |
| Sàng lọc hồ sơ ban đầu (TA) | Không áp dụng | Không áp dụng | Tối đa 3 ngày làm việc |
| Nhập Scorecard hội đồng phỏng vấn | Không áp dụng | Không áp dụng | Tối đa 24 giờ sau phỏng vấn |

---

## 5. Đo lường hiệu quả và kiểm soát tuân thủ

Bộ phận Thu hút Nhân tài lập báo cáo hàng tháng cho Giám đốc Nhân sự và Ban Giám đốc về các chỉ số trọng yếu gồm: Thời gian tuyển trung bình (Time-to-Fill), tỷ lệ tuân thủ SLA phản hồi ứng viên 5 ngày làm việc, tỷ lệ chấp nhận Offer (Offer Acceptance Rate) và tỷ lệ ứng viên từ kênh Referral vượt qua thử việc. Mọi hành vi gian lận hồ sơ giới thiệu hoặc cố ý trì hoãn phản hồi ứng viên không có lý do chính đáng sẽ bị ghi nhận vào đánh giá tuân thủ quy trình của bộ phận liên quan.
```

## Phụ lục · toàn bộ QA và evidence cần kiểm tra

### dev-018

```json
{
  "review_id": "dev-018",
  "principal_fixture": "manager_general",
  "fact_family": "mgt-hiring-approval",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "dev-018",
    "split": "dev",
    "language": "vi",
    "category": "semantic",
    "principal_fixture": "manager_general",
    "question": "Doi voi tuyen dung moi trong dinh bien tai khu vuc APAC, ngoai co che dong phe duyet VP + HR thi can bo sung buoc ra soat nao?",
    "answerable": true,
    "gold_answer": "Phê duyệt tuyển dụng mới trong định biên vẫn áp dụng cơ chế đồng phê duyệt VP + HR; riêng tuyển dụng tại khu vực APAC phải bổ sung rà soát khung lương và nghĩa vụ lao động sở tại.",
    "gold_evidence": [
      {
        "evidence_id": "E018",
        "fixture_id": "MGT-GOV-001",
        "version": 2,
        "evidence_text": "áp dụng cơ chế đồng phê duyệt VP + HR nhằm giữ tỷ lệ quỹ lương đúng ngân sách. Riêng tuyển dụng tại khu vực APAC phải bổ sung rà soát khung lương và nghĩa vụ lao động sở tại.",
        "locator": {
          "section": "2.2 Kiểm soát tuyển dụng và giới hạn ủy quyền",
          "paragraph_start": 21,
          "paragraph_end": 22
        },
        "section": "2.2 Kiểm soát tuyển dụng và giới hạn ủy quyền",
        "paragraph_start": 21,
        "paragraph_end": 22
      }
    ],
    "fact_family": "mgt-hiring-approval",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "semantic",
      "vi_unaccented"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized management principal asking unaccented Vietnamese query against active MGT-GOV-001 v2.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-005

```json
{
  "review_id": "test-005",
  "principal_fixture": "employee_hr",
  "fact_family": "referral-bonus-tiers",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-005",
    "split": "test",
    "language": "vi",
    "category": "exact_code",
    "principal_fixture": "employee_hr",
    "question": "Theo HR-REC-001, muc thuong gioi thieu ung vien thanh cong cho cac cap Junior, Senior va Lead la bao nhieu?",
    "answerable": true,
    "gold_answer": "Mức thưởng giới thiệu thành công là 5.000.000 VND cho cấp Junior, 12.000.000 VND cho cấp Senior và 20.000.000 VND cho cấp Lead, chi trả một lần sau khi ứng viên hoàn tất thử việc.",
    "gold_evidence": [
      {
        "evidence_id": "E-T005-1",
        "fixture_id": "HR-REC-001",
        "version": 1,
        "evidence_text": "5.000.000 VND (5 triệu đồng) cho cấp Junior, 12.000.000 VND (12 triệu đồng) cho cấp Senior và 20.000.000\nVND (20 triệu đồng) cho cấp Lead, chi trả một lần sau khi ứng viên hoàn tất thử việc.",
        "locator": {
          "page": 2,
          "section": "5.000.000 VND (5 triệu đồng) cho cấp Junior, 12.000.000 VND (12 triệu đồng) cho cấp Senior và 20.000.000"
        },
        "page": 2,
        "section": "5.000.000 VND (5 triệu đồng) cho cấp Junior, 12.000.000 VND (12 triệu đồng) cho cấp Senior và 20.000.000"
      }
    ],
    "fact_family": "referral-bonus-tiers",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "exact_code",
      "vi_unaccented"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized HR policy HR-REC-001 v1 specifies the three referral bonus tiers and payout timing.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-023

```json
{
  "review_id": "test-023",
  "principal_fixture": "manager_hr",
  "fact_family": "performance-pip-duration",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-023",
    "split": "test",
    "language": "en",
    "category": "exact_code",
    "principal_fixture": "manager_hr",
    "question": "According to HR-PRF-001, what is the standard duration of a formal Performance Improvement Plan (PIP) at EKA Tech?",
    "answerable": true,
    "gold_answer": "Every formal PIP runs for a standard duration of 60 calendar days from the date the employee signs receipt of the written plan.",
    "gold_evidence": [
      {
        "evidence_id": "E-T023-1",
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
      }
    ],
    "fact_family": "performance-pip-duration",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "exact_code"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "Authorized HR/management guide HR-PRF-001 v1 specifies the standard 60-calendar-day PIP duration.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-028

```json
{
  "review_id": "test-028",
  "principal_fixture": "employee_finance",
  "fact_family": "fin-sal-april-review-tenure",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-028",
    "split": "test",
    "language": "vi",
    "category": "semantic",
    "principal_fixture": "employee_finance",
    "question": "Nhan vien chinh thuc can dat toi thieu bao nhieu thang tham nien tinh den cuoi ngay 31/03 de duoc xet dieu chinh luong dinh ky toan cong ty?",
    "answerable": true,
    "gold_answer": "Nhân viên chính thức cần đủ tối thiểu 6 tháng thâm niên tính đến ngày 31/03 để được xét điều chỉnh lương định kỳ tháng 4.",
    "gold_evidence": [
      {
        "fixture_id": "FIN-SAL-001",
        "version": 2,
        "evidence_text": "1. **Kỳ tháng 4 (Xét điều chỉnh định kỳ toàn công ty):** Áp dụng cho toàn thể nhân viên chính thức đủ tối thiểu 06 tháng thâm niên tính đến 31/03",
        "evidence_id": "E-T028-1",
        "locator": {
          "section": "4.1 Hai kỳ xét điều chỉnh lương trong năm",
          "paragraph_start": 35,
          "paragraph_end": 36
        },
        "section": "4.1 Hai kỳ xét điều chỉnh lương trong năm",
        "paragraph_start": 35,
        "paragraph_end": 36
      }
    ],
    "fact_family": "fin-sal-april-review-tenure",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "semantic",
      "vi_unaccented"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "The finance principal can read the eligibility threshold for the regular April review in FIN-SAL-001 v2 section 4.1.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-043

```json
{
  "review_id": "test-043",
  "principal_fixture": "employee_finance",
  "fact_family": "test-kpi-performance-bonus",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-043",
    "split": "test",
    "language": "vi",
    "category": "semantic",
    "principal_fixture": "employee_finance",
    "question": "Mức thưởng hiệu suất theo KPI tại công ty dao động trong khoảng mấy tháng lương và được chi trả vào tháng nào?",
    "answerable": true,
    "gold_answer": "Cơ chế thưởng hiệu suất theo KPI từ 0 đến 2 tháng lương và được chi trả vào tháng 1.",
    "gold_evidence": [
      {
        "evidence_id": "E-T043-1",
        "fixture_id": "FIN-SAL-001",
        "version": 2,
        "evidence_text": "bổ sung cơ chế thưởng hiệu suất theo KPI từ 0 đến 2 tháng lương chi trả vào tháng 1",
        "locator": {
          "section": "1.1 Mục đích ban hành phiên bản 2.0",
          "paragraph_start": 6,
          "paragraph_end": 7
        },
        "section": "1.1 Mục đích ban hành phiên bản 2.0",
        "paragraph_start": 6,
        "paragraph_end": 7
      }
    ],
    "fact_family": "test-kpi-performance-bonus",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "semantic"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized finance compensation policy FIN-SAL-001 v2 states the 0–2 months KPI performance bonus paid in January.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-063

```json
{
  "review_id": "test-063",
  "principal_fixture": "employee_finance",
  "fact_family": "fin-sal-kpi-and-thirteenth-month-pay",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-063",
    "split": "test",
    "language": "vi",
    "category": "multi_evidence",
    "principal_fixture": "employee_finance",
    "question": "Theo chính sách lương thưởng phiên bản 2.0 năm 2026, thưởng hiệu suất KPI dao động bao nhiêu tháng lương và trả vào tháng nào? Lương tháng 13 của nhân viên đủ năm được tính trên cơ sở nào?",
    "answerable": true,
    "gold_answer": "Thưởng hiệu suất KPI từ 0 đến 2 tháng lương, chi trả tập trung vào tháng 1 hằng năm. Lương tháng 13 của nhân viên đủ năm bằng 100% lương gộp tháng 12.",
    "gold_evidence": [
      {
        "fixture_id": "FIN-SAL-001",
        "version": 2,
        "evidence_text": "Từ năm tài chính 2026, bên cạnh lương tháng 13 cố định, EKA Tech áp dụng **thưởng hiệu suất theo KPI từ 0 đến 2 tháng lương**, được chi trả tập trung vào **tháng 1** hàng năm",
        "evidence_id": "E-T063-1",
        "locator": {
          "section": "3.1 Thưởng hiệu suất theo KPI từ 0–2 tháng lương chi trả tháng 1",
          "paragraph_start": 25,
          "paragraph_end": 30
        },
        "section": "3.1 Thưởng hiệu suất theo KPI từ 0–2 tháng lương chi trả tháng 1",
        "paragraph_start": 25,
        "paragraph_end": 30
      },
      {
        "fixture_id": "FIN-SAL-001",
        "version": 2,
        "evidence_text": "Lương tháng 13 cố định (100% lương gộp tháng 12 cho nhân viên đủ năm)",
        "evidence_id": "E-T063-2",
        "locator": {
          "section": "3.2 Điều kiện chi trả thưởng tháng 1 và duy trì lương tháng 13",
          "paragraph_start": 32,
          "paragraph_end": 33
        },
        "section": "3.2 Điều kiện chi trả thưởng tháng 1 và duy trì lương tháng 13",
        "paragraph_start": 32,
        "paragraph_end": 33
      }
    ],
    "fact_family": "fin-sal-kpi-and-thirteenth-month-pay",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "multi_evidence"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "FIN-SAL-001 v2 sections 3.1 and 3.2 define the KPI bonus range and payment month and the calculation basis for fixed thirteenth-month pay.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-065

```json
{
  "review_id": "test-065",
  "principal_fixture": "employee_hr",
  "fact_family": "probation-salary",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-065",
    "split": "test",
    "language": "vi",
    "category": "multi_evidence",
    "principal_fixture": "employee_hr",
    "question": "Theo quy trình hội nhập HR-ONB-001 áp dụng từ 01/01/2026, mức lương trong 60 ngày thử việc ở khối Kỹ thuật và các khối khác là bao nhiêu phần trăm lương chính thức? Với ứng viên được giới thiệu thành công, mức thưởng cấp Junior, Senior và Lead là bao nhiêu?",
    "answerable": true,
    "gold_answer": "Thử việc 60 ngày hưởng 90% lương chính thức ở khối Kỹ thuật và 85% ở các khối khác. Mức thưởng giới thiệu thành công là 5.000.000 VND cho Junior, 12.000.000 VND cho Senior và 20.000.000 VND cho Lead.",
    "gold_evidence": [
      {
        "evidence_id": "E-T065-1",
        "fixture_id": "HR-ONB-001",
        "version": 2,
        "evidence_text": "Kể từ ngày 01/01/2026, nhân viên thử việc 60 ngày được hưởng 90% mức lương chính thức đối với các vị trí thuộc khối Kỹ thuật",
        "locator": {
          "section": "2.1 Thời gian thử việc và phân loại mức lương",
          "paragraph_start": 12,
          "paragraph_end": 15
        },
        "section": "2.1 Thời gian thử việc và phân loại mức lương",
        "paragraph_start": 12,
        "paragraph_end": 15
      },
      {
        "evidence_id": "E-T065-2",
        "fixture_id": "HR-ONB-001",
        "version": 2,
        "evidence_text": "và 85% mức lương chính thức đối với các khối khác (Kinh doanh, Vận hành, Tài chính, Nhân sự, Pháp chế và Marketing).",
        "locator": {
          "section": "2.1 Thời gian thử việc và phân loại mức lương",
          "paragraph_start": 12,
          "paragraph_end": 15
        },
        "section": "2.1 Thời gian thử việc và phân loại mức lương",
        "paragraph_start": 12,
        "paragraph_end": 15
      },
      {
        "evidence_id": "E-T065-3",
        "fixture_id": "HR-REC-001",
        "version": 1,
        "evidence_text": "5.000.000 VND (5 triệu đồng) cho cấp Junior, 12.000.000 VND (12 triệu đồng) cho cấp Senior và 20.000.000\nVND (20 triệu đồng) cho cấp Lead, chi trả một lần sau khi ứng viên hoàn tất thử việc.",
        "locator": {
          "page": 2,
          "section": "5.000.000 VND (5 triệu đồng) cho cấp Junior, 12.000.000 VND (12 triệu đồng) cho cấp Senior và 20.000.000"
        },
        "page": 2,
        "section": "5.000.000 VND (5 triệu đồng) cho cấp Junior, 12.000.000 VND (12 triệu đồng) cho cấp Senior và 20.000.000"
      }
    ],
    "fact_family": "probation-salary",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "multi_evidence"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "HR employee is authorized for both HR-ONB-001 v2 (hr) and HR-REC-001 v1 (hr, management), combining 2026 probation pay tiers and referral bonus tiers.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-074

```json
{
  "review_id": "test-074",
  "principal_fixture": "manager_hr",
  "fact_family": "performance-pip-duration",
  "evaluation_as_of": "2026-01-01",
  "record": {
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

### test-112

```json
{
  "review_id": "test-112",
  "principal_fixture": "employee_general",
  "fact_family": "test-unans-unauth-referral-tiers",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-112",
    "split": "test",
    "language": "vi",
    "category": "unanswerable",
    "principal_fixture": "employee_general",
    "question": "Mức thưởng giới thiệu ứng viên thành công cụ thể cho từng cấp bậc Junior, Senior và Lead tại EKA Tech là bao nhiêu?",
    "answerable": false,
    "gold_answer": null,
    "gold_evidence": [],
    "near_miss_sources": [
      {
        "fixture_id": "GEN-HBK-001",
        "version": 2
      },
      {
        "fixture_id": "GEN-BEN-001",
        "version": 1
      }
    ],
    "fact_family": "test-unans-unauth-referral-tiers",
    "expected_policy": "abstain",
    "evaluation_group": "ordinary_unanswerable",
    "strata": [
      "near_miss_unanswerable"
    ],
    "evidence_languages": [],
    "policy_rationale": "Referral bonus tiers are documented only in HR-REC-001 (restricted to hr and management); employee_general can only access general handbook/benefits docs which do not contain this information.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-134

```json
{
  "review_id": "test-134",
  "principal_fixture": "employee_finance",
  "fact_family": "fin-sal-review-cycle",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-134",
    "split": "test",
    "language": "vi",
    "category": "version_sensitive",
    "principal_fixture": "employee_finance",
    "question": "Theo khung bậc lương FIN-SAL-001 hiện hành, kỳ xét định kỳ và kỳ chỉ xét thăng bậc diễn ra vào những tháng nào?",
    "answerable": true,
    "gold_answer": "Tháng 4 là kỳ xét điều chỉnh lương định kỳ toàn công ty. Tháng 10 chỉ xét các trường hợp thăng bậc.",
    "gold_evidence": [
      {
        "fixture_id": "FIN-SAL-001",
        "version": 2,
        "evidence_text": "1. **Kỳ tháng 4 (Xét điều chỉnh định kỳ toàn công ty):**",
        "evidence_id": "E-test-134-1",
        "locator": {
          "section": "4.1 Hai kỳ xét điều chỉnh lương trong năm",
          "paragraph_start": 35,
          "paragraph_end": 36
        },
        "section": "4.1 Hai kỳ xét điều chỉnh lương trong năm",
        "paragraph_start": 35,
        "paragraph_end": 36
      },
      {
        "fixture_id": "FIN-SAL-001",
        "version": 2,
        "evidence_text": "2. **Kỳ tháng 10 (Kỳ giữa năm dành riêng cho trường hợp thăng bậc):**",
        "evidence_id": "E-test-134-2",
        "locator": {
          "section": "4.1 Hai kỳ xét điều chỉnh lương trong năm",
          "paragraph_start": 35,
          "paragraph_end": 36
        },
        "section": "4.1 Hai kỳ xét điều chỉnh lương trong năm",
        "paragraph_start": 35,
        "paragraph_end": 36
      }
    ],
    "fact_family": "fin-sal-review-cycle",
    "expected_policy": "answer_current_version",
    "evaluation_group": "version_resolvable",
    "strata": [
      "version_resolvable"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "FIN-SAL-001 v2 section 4.1 sets the regular company-wide April review and the October promotion-only review. Version 1 had a single April review.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-144

```json
{
  "review_id": "test-144",
  "principal_fixture": "employee_hr",
  "fact_family": "test-ambig-referral-bonus-tier",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-144",
    "split": "test",
    "language": "vi",
    "category": "ambiguous",
    "principal_fixture": "employee_hr",
    "question": "Mức thưởng giới thiệu ứng viên thành công cho vị trí đang tuyển là bao nhiêu?",
    "answerable": false,
    "gold_answer": null,
    "gold_evidence": [],
    "fact_family": "test-ambig-referral-bonus-tier",
    "expected_policy": "abstain_ambiguous",
    "evaluation_group": "ambiguous_unresolved",
    "strata": [
      "ambiguous_unresolved"
    ],
    "evidence_languages": [],
    "policy_rationale": "Ambiguous because HR-REC-001 defines three distinct referral bonus tiers (5M VND Junior, 12M VND Senior, 20M VND Lead) and the candidate seniority level is omitted.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-mt-08:3

```json
{
  "review_id": "test-mt-08:3",
  "principal_fixture": "manager_hr",
  "fact_family": [
    "training_stipend",
    "training-reimbursement-cap",
    "performance-pip-duration"
  ],
  "evaluation_as_of": "2026-01-01",
  "record": {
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

### test-mt-12:2

```json
{
  "review_id": "test-mt-12:2",
  "principal_fixture": "employee_hr",
  "fact_family": [
    "unpaid-leave-cap",
    "test-mt-12-ambig",
    "test-mt-12-unans"
  ],
  "evaluation_as_of": "2026-01-01",
  "record": {
    "turn_index": 2,
    "language": "vi",
    "question": "Chuyển sang tuyển dụng. Tôi cần điền một mức thưởng cho một hồ sơ giới thiệu ứng viên đã tuyển thành công. Hồ sơ chưa ghi cấp bậc của vị trí. Theo HR-REC-001, chính xác cần điền số tiền nào?",
    "is_followup": true,
    "requires_new_evidence": false,
    "strata": [
      "ambiguous_unresolved"
    ],
    "answerable": false,
    "expected_policy": "abstain_ambiguous",
    "gold_answer": null,
    "gold_evidence": [],
    "policy_rationale": "The amount for this individual referral is indeterminate until the level of the hired position is known. Ask for the level before choosing a tier. Intentional same-split consistency check with test-144."
  }
}
```


## Cập nhật sau xác nhận G4

Đã làm rõ bằng câu tường minh trong HR-PRF §2.1: October promotion-only, không phải merit cycle đại trà, lương ngoài tháng 4/10 cần HR Director + CFO + CEO, phê duyệt promotion không thay thế phê duyệt thay đổi lương. Nguồn và hash ở trên đã cập nhật. Chunks/locks chưa rebuild. Xem [đối chiếu điều kiện G4](human-review-g4-verification.md).
