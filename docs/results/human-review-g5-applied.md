# G5 · Điều khoản sau xác nhận nghiệp vụ và tác động benchmark

Ngày 2026-12-08. Người dùng đã Accept nghiệp vụ G5.1–G5.7, G5.4/G5.6/G5.7 kèm điều kiện. Các điều kiện đã được diễn đạt trong corpus giả lập, chưa ghi Human Review. Chỉ cập nhật nguồn và hồ sơ dữ liệu, không triển khai tính năng thiết bị, TTL, IAM hoặc offboarding trong EKA. SPEC và mã ứng dụng giữ nguyên.

## G5.1/G5.2/G5.3 · Giữ nguyên phương án đã thống nhất

- Laptop, sạc và FIDO2 chậm nhất 16:00 (đúng 16:00 hợp lệ). Tài sản còn lại trước 16:30 (đúng 16:30 không hợp lệ).
- Trần 30% giá trị còn lại theo khấu hao 36 tháng chỉ cho mất thiết bị IT thuộc GEN-IT. Không mở rộng sang tài sản khác/hư hỏng không được nguồn quy định. 30% không tính trên nguyên giá hoặc giá thanh lý 20%.
- NDA/IP phải xong trước ngày đầu, đồng thời trước giao tài liệu/kích hoạt nếu diễn ra sớm hơn. HR-ONB-001 G2 và HR-ONB-002 khớp MGT-IP. Chuẩn bị tài khoản không đồng nghĩa kích hoạt quyền. Không đổi ACL hoặc mở quyền đọc tài liệu vì đã ký NDA.

## G5.4 · Mốc SLA và biên thời gian

- Thông thường: t_end là giờ kết thúc làm việc thực tế đã được HRBP xác nhận, deadline = t_end + 2 giờ. Không tính từ lúc trả máy hoặc gửi phiếu. Kết thúc 17:30 → chậm nhất 19:30, đúng 19:30 vẫn trong cửa sổ; kết thúc 19:00 → chậm nhất 21:00.
- Khẩn cấp: t_trigger là lúc HRBP kích hoạt yêu cầu hợp lệ theo quyết định đã xác nhận, ghi log. Deadline = min(t_trigger + 30 phút, t_announcement). Không có 30 phút được phép chờ sau công bố; nếu kích hoạt muộn thì không dời deadline.
- Expiry/điểm thu hồi khác sớm hơn là hạn cứng. Mốc audit 4 giờ và hạn hoàn tất audit 10 ngày làm việc không kéo dài SLA vận hành.
- Đây là làm rõ điều khoản doanh nghiệp trong corpus. Không thay các contract bảo mật/auth/revocation của hệ thống EKA theo SPEC.

## G5.5/G5.6/G5.7 · Điều kiện đã áp dụng vào nguồn

- BYOD chỉ dùng ứng dụng được phép. VPN/repo nội bộ kể cả sandbox dùng máy công ty cấp/cho mượn, mã hóa, MDM/EDR/MFA và quyền hợp lệ. Không có ngoại lệ BYOD VPN/repo cho contractor/intern. Production và tài liệu mật vẫn bị cấm theo onboarding.
- HRBP mở log luồng rút gọn khi không đủ thời gian cho mốc 5/3/2 ngày. Log ghi lý do, thời điểm, người phụ trách và hạn từng việc. Quản lý phụ trách bàn giao, IT Security quyền, IT Support/Hành chính tài sản, Kế toán/C&B đối soát. Không giảm notice áp dụng, không bỏ security, không chờ Clearance, không bắt đầu lại/kéo dài 14 ngày quyết toán.
- TTL kỳ đầu từ activation, gia hạn từ thời điểm có hiệu lực đã duyệt, mỗi kỳ tối đa 90 ngày và không vượt hợp đồng. Expiry thực tế là min(hạn kỳ, kết thúc hợp đồng hiện tại). Kết thúc sớm phải cập nhật expiry, không giữ hạn cũ.
- Nhắc 7 ngày trước expiry, khi còn dưới 7 ngày thì nhắc ngay lúc cấp/cập nhật. 83/90 và 18:00 không còn là lịch áp chung. Không tự gia hạn, không có grace period chờ duyệt. Quản lý đề nghị, HR xác nhận hợp đồng, IT Security duyệt quyền/TTL, IT/IAM thực hiện/log.
- Thu hồi theo thời điểm sớm nhất giữa expiry và SLA offboarding phù hợp. Hợp đồng hết lúc 17:00 thì tài khoản không được sống tới 19:00 chỉ vì có SLA 2 giờ. Nếu khẩn cấp có deadline sớm hơn, dùng deadline đó.
- Quyết toán contractor/intern 10 ngày làm việc từ đủ biên bản đã ký vẫn riêng với nhân viên HR-OFF 14 ngày từ chấm dứt.

## Benchmark và equivalent evidence đã chuẩn bị

[g5-benchmark-revisions.jsonl](../../data/benchmark/pending/g5-benchmark-revisions.jsonl) lưu before/after đầy đủ, chưa materialize vào canonical benchmark/lock:

- dev-008, dev-022: ghi rõ nghỉ tự nguyện thông thường. Giữ gold 2 giờ, policy/family/split, không nhầm luồng khẩn cấp.
- dev-mt-04:1: đổi “trước 19:30” thành “chậm nhất 19:30”, giữ trigger actual end.
- dev-mt-04:2: gold nêu trigger yêu cầu hợp lệ HRBP, deadline không muộn hơn công bố, so 90 phút là chênh lệch độ dài cửa sổ với hai trigger khác nhau. Giữ deadline trả thiết bị 16:00.
- dev-mt-04:3: gold phản ánh mỗi kỳ tối đa 90 ngày, tính từ activation/renewal hiệu lực, không vượt hợp đồng và thu hồi theo expiry thực tế, kể cả kết thúc sớm.
- Những evidence spans đã thay đổi có source_locator thực tới file Markdown/hash. Không gán page/chunk giả cho tài liệu chưa render lại. Phải remap locator/chunk trên snapshot cuối trước freeze.

[g5-equivalent-evidence.jsonl](../../data/benchmark/pending/g5-equivalent-evidence.jsonl) bổ sung nguồn GEN-IT cho đúng unit deadline ba thiết bị của dev-022 và dev-mt-04:2. Source/span, current version và ACL đều đủ cho employee_hr, GEN-IT không đổi. Không thêm required unit, không tính nguồn này là đủ toàn câu. Primary HR-OFF có nguồn mới nên locator/chunk cũ chỉ là snapshot trước G5, bắt buộc rebase.

Các mục còn lại: dev-007 max 90 ngày vẫn đúng, không chuyển thành auto-renew; dev-023 vẫn 15 ngày đánh giá/10 ngày quyết toán contractor; test-036 vẫn 45 ngày cho HĐ không xác định; test-042 NDA đúng đối tượng và HR ACL; test-027/test-057 vẫn 36 tháng. test-018/test-044/test-054/test-mt-14:2 vẫn theo MGT-IP, cần làm mới locator nếu pagination thay đổi. test-057 employee_general không đọc HR-OFF/FIN-PRC-002, không thêm equivalent trái ACL. MGT-IP management không được thêm làm evidence cho employee_hr chỉ vì có NDA giống nhau. Không thay bất kỳ negative, canary, principal, ACL hoặc security test fixture nào.

Bản pending G2/G4 giữ nguyên bytes. Canonical 50 dev, 150 test và 20 hội thoại, gold/lock cũ vẫn giữ snapshot trước sửa, không được coi đã đồng bộ với toàn bộ nguồn hiện tại. Chưa rebuild, ingestion, retrieval hoặc tuning.

## Metadata và content_sha256 hiện tại

| ID | Version | ACL | Language | Effective date | Format | content_sha256 |
| --- | --- | --- | --- | --- | --- | --- |
| GEN-IT-001 | 2 | ["all"] | vi | "2026-01-01" | txt | c0a85d36f9277f50b3eaab431f899436f719bae8adc34da4b07f2363187f662c |
| HR-OFF-001 | 1 | ["hr"] | vi | "2026-01-01" | pdf | 11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9 |
| HR-ONB-002 | 1 | ["hr"] | vi | "2026-01-01" | docx | 4c867dbe981abb997e430b7c4b75ec5e0587ee39d3e466df5d9c0f4f5f084d3c |
| MGT-IP-001 | 1 | ["management"] | vi | "2026-01-01" | docx | 1eada47636b7c28c040ba634d3044874f3d3daaedf995dbf289c8792fbd2db54 |

## Diff của lượt xác nhận G5 và toàn văn sau cập nhật

### GEN-IT-001_v2

Nguồn: [GEN-IT-001_v2.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/general/GEN-IT-001_v2.md>).

Trước lượt này: `c0a85d36f9277f50b3eaab431f899436f719bae8adc34da4b07f2363187f662c`. Hiện tại: `c0a85d36f9277f50b3eaab431f899436f719bae8adc34da4b07f2363187f662c`.

Không đổi nguồn trong lượt này.

```markdown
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
```

### HR-OFF-001

Nguồn: [HR-OFF-001.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/hr/HR-OFF-001.md>).

Trước lượt này: `de9865402e5c8833639c85140319952289e2117a0ffd0d31f04ccb99326f58bd`. Hiện tại: `11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9`.

```diff
--- hr/HR-OFF-001.md before G5 confirmation
+++ hr/HR-OFF-001.md after G5 confirmation
@@ -61,6 +61,8 @@
 
 Quản lý trực tiếp có trách nhiệm nghiệm thu và ký xác nhận hoàn tất bàn giao công việc chậm nhất vào 15:00 của ngày làm việc cuối cùng.
 
+Nếu nghỉ thử việc hoặc chấm dứt gấp không còn đủ thời gian để đáp ứng các mốc chuẩn trước 5, 3 hoặc 2 ngày, HRBP kích hoạt quy trình bàn giao rút gọn ngay khi nhận thông báo hợp lệ. HRBP ghi log lý do, thời điểm nhận thông báo, thời điểm chấm dứt, người phụ trách và hạn xử lý từng đầu việc; Quản lý trực tiếp phụ trách bàn giao công việc, IT Security phụ trách thu hồi quyền, IT Support và Hành chính phụ trách tài sản, Kế toán và C&B phụ trách đối soát/quyết toán. Chứng từ và tạm ứng được chuyển Kế toán ngay khi nhận thông báo; phần chưa hoàn tất được ghi nhận để đối soát cuối. Quy trình rút gọn không làm giảm thời hạn báo trước áp dụng, không miễn kiểm soát bảo mật, không được dùng để chờ bàn giao hoặc Clearance mới thu hồi quyền, và không kéo dài hạn quyết toán 14 ngày làm việc tính từ ngày chấm dứt theo mục 5.1.
+
 ### 3.2 Phỏng vấn nghỉ việc (Exit Interview)
 
 Chậm nhất 2 ngày trước ngày nghỉ chính thức, HRBP tổ chức buổi Phỏng vấn nghỉ việc (30–45 phút) với nhân viên nghỉ tự nguyện để ghi nhận lý do rời đi và góp ý cải thiện môi trường làm việc. Dữ liệu cá nhân được bảo mật trong Phòng Nhân sự và chỉ tổng hợp ẩn danh gửi Ban Giám đốc theo quý.
@@ -75,11 +77,13 @@
 
 ### 4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ
 
-An toàn thông tin trong quá trình nghỉ việc là yêu cầu kiểm soát trọng yếu hàng đầu tại EKA Tech. Ngay khi nhận phiếu thông báo nghỉ việc từ HRBP (tối thiểu trước ngày nghỉ 3 ngày làm việc), Bộ phận IT Security lên lịch tự động hóa việc vô hiệu hóa danh tính số.
+An toàn thông tin trong quá trình nghỉ việc là yêu cầu kiểm soát trọng yếu hàng đầu tại EKA Tech. Với quy trình thông thường, HRBP gửi phiếu thông báo nghỉ việc tối thiểu trước ngày nghỉ 3 ngày làm việc để IT Security chuẩn bị việc vô hiệu hóa danh tính số. Trường hợp không đủ thời gian thực hiện các mốc chuẩn áp dụng luồng rút gọn tại mục 3.1 và luồng khẩn cấp bên dưới khi phù hợp; thời điểm gửi phiếu không thay thế mốc bắt đầu SLA.
 
-Theo quy chuẩn bắt buộc của quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên (mặc định hoàn tất trước 19:30 cùng ngày nếu giờ làm việc kết thúc lúc 17:30). Phạm vi thu hồi bao gồm: tài khoản định danh SSO, email doanh nghiệp `@ekatech.vn`, Slack/Google Workspace, kết nối VPN, quyền truy cập kho mã nguồn Git, hạ tầng đám mây AWS/GCP, cơ sở dữ liệu nội bộ, công cụ quản trị khách hàng và thẻ từ ra vào văn phòng.
+Theo quy chuẩn bắt buộc của quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên (chậm nhất 19:30 cùng ngày nếu giờ làm việc kết thúc lúc 17:30). Đây là SLA cho nghỉ việc tự nguyện theo quy trình thông thường, tính từ giờ kết thúc làm việc thực tế đã được HRBP xác nhận, không tính từ giờ bàn giao thiết bị hoặc giờ gửi phiếu. Phạm vi thu hồi bao gồm: tài khoản định danh SSO, email doanh nghiệp `@ekatech.vn`, Slack/Google Workspace, kết nối VPN, quyền truy cập kho mã nguồn Git, hạ tầng đám mây AWS/GCP, cơ sở dữ liệu nội bộ, công cụ quản trị khách hàng và thẻ từ ra vào văn phòng.
 
 Đối với trường hợp chấm dứt hợp đồng không tự nguyện (kỷ luật sa thải, vi phạm bảo mật hoặc chấm dứt do rủi ro xung đột lợi ích), HRBP phối hợp trực tiếp với IT Security thực hiện **thu hồi quyền truy cập khẩn cấp ngay lập tức trong vòng 30 phút** ngay trước hoặc đồng thời với thời điểm công bố quyết định chấm dứt hợp đồng. Phòng IT lưu trữ nhật ký thu hồi (revocation audit log) gắn với mã hồ sơ nhân sự để phục vụ kiểm toán bảo mật định kỳ.
+
+Mốc bắt đầu cửa sổ 30 phút là thời điểm HRBP kích hoạt yêu cầu thu hồi khẩn cấp hợp lệ tới IT Security theo quyết định chấm dứt đã được xác nhận, được ghi trong log. IT Security phải hoàn tất không muộn hơn cả hai mốc: 30 phút sau thời điểm kích hoạt và thời điểm công bố quyết định. Không được hiểu là được chờ thêm 30 phút sau công bố; yêu cầu gửi chậm không làm dời hạn thu hồi. Mốc kiểm tra audit 4 giờ tại `MGT-IP-001` không thay thế hoặc kéo dài SLA 2 giờ/30 phút. Nếu tài khoản có expiry hoặc quyết định thu hồi khác sớm hơn, thời điểm sớm hơn vẫn là hạn cứng, không được cộng thêm thời gian chờ từ SLA offboarding.
 
 ---
 
@@ -91,6 +95,8 @@
 
 EKA Tech cam kết **hoàn tất thanh toán toàn bộ khoản quyết toán cuối cùng trong vòng 14 ngày làm việc** kể từ ngày chấm dứt hợp đồng lao động chính thức, chuyển khoản trực tiếp vào tài khoản ngân hàng đã đăng ký của nhân viên.
 
+Trong quy trình bàn giao rút gọn, HRBP theo dõi đầu việc tồn, Kế toán và C&B chịu trách nhiệm xử lý đối soát/quyết toán trong cùng hạn 14 ngày làm việc. Việc bổ sung chứng từ hoặc hoàn tất Clearance sau đó không làm bắt đầu lại hoặc gia hạn thời hạn này.
+
 ### 5.2 Trả sổ bảo hiểm xã hội, chứng từ thuế và bảo mật sau nghỉ việc
 
 Bộ phận C&B bàn giao Quyết định chấm dứt hợp đồng lao động bản gốc, tờ rời bảo hiểm xã hội đã chốt và Chứng từ khấu trừ thuế thu nhập cá nhân chậm nhất trong vòng 20 ngày làm việc. Trước khi rời công ty, nhân viên ký văn bản nhắc lại nghĩa vụ bảo mật (Post-Employment NDA Reminder), cam kết không sao chép hay lưu giữ mã nguồn, dữ liệu khách hàng hoặc tài liệu mật của EKA Tech. Toàn bộ hồ sơ nghỉ việc được lưu trữ tối thiểu 5 năm.
```

```markdown
---
fixture_id: HR-OFF-001
title: "Quy trình nghỉ việc, bàn giao và thu hồi tài sản"
language: vi
group_slugs: ["hr"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# QUY TRÌNH NGHỈ VIỆC, BÀN GIAO VÀ THU HỒI TÀI SẢN

**Mã quy trình:** HR-OFF-001  
**Phiên bản:** 1.0  
**Đơn vị ban hành:** Phòng Nhân sự — Công ty Cổ phần Công nghệ EKA (EKA Tech)  
**Ngày hiệu lực:** 01/01/2026  
**Phân quyền lưu hành:** Nội bộ Phòng Nhân sự (`hr`)  

---

## 1. Mục đích và phạm vi áp dụng

### 1.1 Mục đích

Quy trình **HR-OFF-001** chuẩn hóa trình tự pháp lý, bàn giao công việc, thu hồi quyền truy cập công nghệ thông tin, kiểm kê tài sản và thanh toán quyết toán khi chấm dứt hợp đồng lao động tại Công ty Cổ phần Công nghệ EKA (**EKA Tech**).

### 1.2 Phạm vi áp dụng

Quy trình áp dụng cho mọi trường hợp chấm dứt quan hệ lao động với nhân viên chính thức và nhân viên thử việc: nghỉ việc tự nguyện, thỏa thuận chấm dứt, hết hạn hợp đồng không gia hạn, không đạt thử việc, không hoàn thành PIP (`HR-PRF-001`) hoặc kỷ luật sa thải.

---

## 2. Thời hạn báo trước chấm dứt hợp đồng lao động

### 2.1 Thời hạn báo trước tiêu chuẩn theo loại hợp đồng

Nhân viên có nguyện vọng chấm dứt hợp đồng lao động phải gửi Đơn xin nghỉ việc chính thức qua cổng EKA HRM và gửi email thông báo tới Quản lý trực tiếp cùng HRBP phụ trách. Thời hạn báo trước tối thiểu được quy định chặt chẽ theo loại hợp đồng lao động đang có hiệu lực và tuân thủ Bộ luật Lao động Việt Nam:

1. **Hợp đồng lao động xác định thời hạn (12 tháng đến 36 tháng):** Bắt buộc báo trước tối thiểu **30 ngày lịch** tính từ ngày gửi đơn hợp lệ đến ngày làm việc cuối cùng.
2. **Hợp đồng lao động không xác định thời hạn:** Bắt buộc báo trước tối thiểu **45 ngày lịch** tính từ ngày gửi đơn hợp lệ đến ngày làm việc cuối cùng.
3. **Trong thời gian thử việc:** Một trong hai bên có quyền chấm dứt Hợp đồng thử việc với thời hạn báo trước tối thiểu **3 ngày làm việc** để hoàn tất bàn giao thiết bị và thanh toán lương ngày công thực tế.

### 2.2 Rút ngắn thời hạn báo trước và sử dụng phép năm

Yêu cầu rút ngắn thời hạn báo trước 30 hoặc 45 ngày chỉ được xem xét khi bàn giao hoàn tất và được Quản lý trực tiếp cùng Trưởng phòng Nhân sự chấp thuận bằng văn bản. Nhân viên không được tự ý trừ phép năm tồn để thay thế toàn bộ thời gian báo trước nếu chưa có chấp thuận bằng văn bản. Trường hợp đơn phương nghỉ việc trái thời hạn báo trước sẽ bị xử lý theo Bộ luật Lao động.

---

## 3. Quy trình bàn giao công việc và phỏng vấn nghỉ việc

### 3.1 Lập và thực thi kế hoạch bàn giao công việc

Trong vòng 3 ngày làm việc kể từ khi đơn xin nghỉ việc được xác nhận, Quản lý trực tiếp và nhân viên lập **Biên bản kế hoạch bàn giao công việc (Handover Checklist)** trên hệ thống EKA HRM, chỉ định rõ nhân sự tiếp nhận cho từng đầu việc. Nội dung bàn giao bao gồm:

- Toàn bộ tài liệu dự án, thiết kế kỹ thuật, mã nguồn đang phát triển (đã commit đầy đủ lên kho lưu trữ chính thức của công ty), quy trình vận hành và tài liệu hướng dẫn xử lý sự cố.
- Danh sách đầu mối khách hàng, đối tác, nhà cung cấp cùng lịch sử trao đổi quan trọng và trạng thái hợp đồng đang xử lý.
- Quyền sở hữu thư mục Google Drive, bảng quản trị dự án Jira/Linear, tài liệu Confluence/Notion và các tài khoản dịch vụ dùng chung (tuyệt đối không lưu mật khẩu cá nhân trong tài liệu bàn giao).
- Các khoản tạm ứng công tác phí hoặc chứng từ thanh toán chưa hoàn ứng gửi về Phòng Kế toán trước ngày làm việc cuối cùng tối thiểu 5 ngày làm việc.

Quản lý trực tiếp có trách nhiệm nghiệm thu và ký xác nhận hoàn tất bàn giao công việc chậm nhất vào 15:00 của ngày làm việc cuối cùng.

Nếu nghỉ thử việc hoặc chấm dứt gấp không còn đủ thời gian để đáp ứng các mốc chuẩn trước 5, 3 hoặc 2 ngày, HRBP kích hoạt quy trình bàn giao rút gọn ngay khi nhận thông báo hợp lệ. HRBP ghi log lý do, thời điểm nhận thông báo, thời điểm chấm dứt, người phụ trách và hạn xử lý từng đầu việc; Quản lý trực tiếp phụ trách bàn giao công việc, IT Security phụ trách thu hồi quyền, IT Support và Hành chính phụ trách tài sản, Kế toán và C&B phụ trách đối soát/quyết toán. Chứng từ và tạm ứng được chuyển Kế toán ngay khi nhận thông báo; phần chưa hoàn tất được ghi nhận để đối soát cuối. Quy trình rút gọn không làm giảm thời hạn báo trước áp dụng, không miễn kiểm soát bảo mật, không được dùng để chờ bàn giao hoặc Clearance mới thu hồi quyền, và không kéo dài hạn quyết toán 14 ngày làm việc tính từ ngày chấm dứt theo mục 5.1.

### 3.2 Phỏng vấn nghỉ việc (Exit Interview)

Chậm nhất 2 ngày trước ngày nghỉ chính thức, HRBP tổ chức buổi Phỏng vấn nghỉ việc (30–45 phút) với nhân viên nghỉ tự nguyện để ghi nhận lý do rời đi và góp ý cải thiện môi trường làm việc. Dữ liệu cá nhân được bảo mật trong Phòng Nhân sự và chỉ tổng hợp ẩn danh gửi Ban Giám đốc theo quý.

---

## 4. Thu hồi tài sản vật lý và thu hồi quyền truy cập hệ thống

### 4.1 Thu hồi tài sản vật lý

Nhân viên hoàn trả laptop, bộ sạc gốc và khóa bảo mật FIDO2 (gồm YubiKey) cho IT Support chậm nhất 16:00 ngày làm việc cuối cùng theo `GEN-IT-001` v2.0. Trước 16:30 cùng ngày, nhân viên hoàn trả các tài sản cấp phát còn lại tại IT Support hoặc Hành chính, gồm màn hình phụ, thiết bị kiểm thử, thẻ nhân viên, thẻ từ tòa nhà và thẻ gửi xe. Bộ phận phụ trách kiểm tra tình trạng và ký xác nhận trên Clearance Form. Mất thiết bị IT thuộc `GEN-IT-001` v2.0 áp dụng mức bồi thường tối đa 30% giá trị còn lại theo khấu hao tuyến tính 36 tháng. Đối với tài sản ngoài phạm vi quy định riêng, hư hỏng hoặc mất mát ngoài hao mòn tự nhiên được bồi hoàn theo giá trị khấu hao còn lại.

### 4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ

An toàn thông tin trong quá trình nghỉ việc là yêu cầu kiểm soát trọng yếu hàng đầu tại EKA Tech. Với quy trình thông thường, HRBP gửi phiếu thông báo nghỉ việc tối thiểu trước ngày nghỉ 3 ngày làm việc để IT Security chuẩn bị việc vô hiệu hóa danh tính số. Trường hợp không đủ thời gian thực hiện các mốc chuẩn áp dụng luồng rút gọn tại mục 3.1 và luồng khẩn cấp bên dưới khi phù hợp; thời điểm gửi phiếu không thay thế mốc bắt đầu SLA.

Theo quy chuẩn bắt buộc của quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên (chậm nhất 19:30 cùng ngày nếu giờ làm việc kết thúc lúc 17:30). Đây là SLA cho nghỉ việc tự nguyện theo quy trình thông thường, tính từ giờ kết thúc làm việc thực tế đã được HRBP xác nhận, không tính từ giờ bàn giao thiết bị hoặc giờ gửi phiếu. Phạm vi thu hồi bao gồm: tài khoản định danh SSO, email doanh nghiệp `@ekatech.vn`, Slack/Google Workspace, kết nối VPN, quyền truy cập kho mã nguồn Git, hạ tầng đám mây AWS/GCP, cơ sở dữ liệu nội bộ, công cụ quản trị khách hàng và thẻ từ ra vào văn phòng.

Đối với trường hợp chấm dứt hợp đồng không tự nguyện (kỷ luật sa thải, vi phạm bảo mật hoặc chấm dứt do rủi ro xung đột lợi ích), HRBP phối hợp trực tiếp với IT Security thực hiện **thu hồi quyền truy cập khẩn cấp ngay lập tức trong vòng 30 phút** ngay trước hoặc đồng thời với thời điểm công bố quyết định chấm dứt hợp đồng. Phòng IT lưu trữ nhật ký thu hồi (revocation audit log) gắn với mã hồ sơ nhân sự để phục vụ kiểm toán bảo mật định kỳ.

Mốc bắt đầu cửa sổ 30 phút là thời điểm HRBP kích hoạt yêu cầu thu hồi khẩn cấp hợp lệ tới IT Security theo quyết định chấm dứt đã được xác nhận, được ghi trong log. IT Security phải hoàn tất không muộn hơn cả hai mốc: 30 phút sau thời điểm kích hoạt và thời điểm công bố quyết định. Không được hiểu là được chờ thêm 30 phút sau công bố; yêu cầu gửi chậm không làm dời hạn thu hồi. Mốc kiểm tra audit 4 giờ tại `MGT-IP-001` không thay thế hoặc kéo dài SLA 2 giờ/30 phút. Nếu tài khoản có expiry hoặc quyết định thu hồi khác sớm hơn, thời điểm sớm hơn vẫn là hạn cứng, không được cộng thêm thời gian chờ từ SLA offboarding.

---

## 5. Thanh toán quyết toán cuối cùng và trả hồ sơ bảo hiểm

### 5.1 Thành phần quyết toán và thời hạn chi trả 14 ngày làm việc

Sau khi nhân viên hoàn tất Phiếu Clearance Form với đầy đủ xác nhận của Quản lý trực tiếp, Phòng IT, Phòng Hành chính và Phòng Kế toán, Bộ phận C&B thực hiện tính toán bảng quyết toán cuối cùng gửi nhân viên đối chiếu qua email cá nhân. Bảng quyết toán bao gồm: tiền lương cho số ngày công thực tế đến ngày làm việc cuối cùng, khoản tiền thanh toán phép năm chưa sử dụng trong năm hiện hành theo quy định `HR-LEAVE-007`, các khoản thưởng đã đến kỳ chốt (nếu đủ điều kiện), trừ các khoản thuế thu nhập cá nhân, bảo hiểm xã hội bắt buộc, khoản tạm ứng chưa hoàn ứng hoặc khoản hoàn trả chi phí đào tạo còn hiệu lực cam kết theo chính sách `HR-TRN-001` (nếu có).

EKA Tech cam kết **hoàn tất thanh toán toàn bộ khoản quyết toán cuối cùng trong vòng 14 ngày làm việc** kể từ ngày chấm dứt hợp đồng lao động chính thức, chuyển khoản trực tiếp vào tài khoản ngân hàng đã đăng ký của nhân viên.

Trong quy trình bàn giao rút gọn, HRBP theo dõi đầu việc tồn, Kế toán và C&B chịu trách nhiệm xử lý đối soát/quyết toán trong cùng hạn 14 ngày làm việc. Việc bổ sung chứng từ hoặc hoàn tất Clearance sau đó không làm bắt đầu lại hoặc gia hạn thời hạn này.

### 5.2 Trả sổ bảo hiểm xã hội, chứng từ thuế và bảo mật sau nghỉ việc

Bộ phận C&B bàn giao Quyết định chấm dứt hợp đồng lao động bản gốc, tờ rời bảo hiểm xã hội đã chốt và Chứng từ khấu trừ thuế thu nhập cá nhân chậm nhất trong vòng 20 ngày làm việc. Trước khi rời công ty, nhân viên ký văn bản nhắc lại nghĩa vụ bảo mật (Post-Employment NDA Reminder), cam kết không sao chép hay lưu giữ mã nguồn, dữ liệu khách hàng hoặc tài liệu mật của EKA Tech. Toàn bộ hồ sơ nghỉ việc được lưu trữ tối thiểu 5 năm.
```

### HR-ONB-002

Nguồn: [HR-ONB-002.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/hr/HR-ONB-002.md>).

Trước lượt này: `297fa4be91afc27e1b262561b8a423d308e2693819678a5265ef9de8c3cc2ac4`. Hiện tại: `4c867dbe981abb997e430b7c4b75ec5e0587ee39d3e466df5d9c0f4f5f084d3c`.

```diff
--- hr/HR-ONB-002.md before G5 confirmation
+++ hr/HR-ONB-002.md after G5 confirmation
@@ -60,7 +60,13 @@
 
 Nhằm giảm thiểu rủi ro rò rỉ dữ liệu doanh nghiệp, mọi cộng tác viên và thực tập sinh đều được cấp tài khoản công nghệ thông tin tách biệt theo nguyên tắc đặc quyền tối thiểu (least privilege). Cụ thể, tài khoản email đối tác gắn hậu tố `@contractor.ekatech.vn` (hiển thị nhãn `[EXT]` trên hệ thống trò chuyện nội bộ), tài khoản VPN và quyền truy cập kho mã nguồn thử nghiệm được cấp với thời hạn giới hạn mặc định tối đa 90 ngày.
 
-Hệ thống quản trị định danh (IAM) sẽ tự động gửi cảnh báo cho Quản lý dự án vào ngày thứ 83 (trước khi hết hạn 7 ngày). Nếu Quản lý dự án không gửi phiếu xác nhận gia hạn kèm lý do hợp lệ trước ngày thứ 90, toàn bộ tài khoản và quyền truy cập của cộng tác viên hoặc thực tập sinh sẽ tự động bị khóa vào 18:00 ngày thứ 90. Cộng tác viên và thực tập sinh tuyệt đối không được cấp quyền truy cập cơ sở dữ liệu khách hàng thực (production) hoặc kho tài liệu phân quyền mật của công ty.
+TTL của kỳ cấp đầu tính từ thời điểm kích hoạt tài khoản. Mỗi kỳ cấp hoặc gia hạn hợp lệ không quá 90 ngày dương lịch, đồng thời không được vượt thời điểm kết thúc hợp đồng còn hiệu lực. Kỳ gia hạn tính từ thời điểm gia hạn có hiệu lực đã được phê duyệt và ghi nhận trong IAM; không được tính lại từ ngày nộp phiếu hoặc tự cộng thêm 90 ngày. Expiry thực tế là thời điểm sớm hơn giữa hạn của kỳ quyền truy cập và thời điểm kết thúc hợp đồng, kể cả khi hợp đồng được rút ngắn hoặc kết thúc sớm.
+
+Thông báo gia hạn được gửi cho Quản lý dự án trước expiry thực tế 7 ngày dương lịch; nếu thời hạn cấp còn dưới 7 ngày thì thông báo ngay khi cấp hoặc khi expiry được cập nhật. Mốc ngày 83/90 của kỳ chuẩn không phải lịch cố định cho mọi tài khoản, và 18:00 không phải giờ hết hạn chung. Quản lý dự án gửi đề nghị gia hạn, HR xác nhận hợp đồng còn hiệu lực, IT Security phê duyệt phạm vi quyền và TTL theo nguyên tắc đặc quyền tối thiểu, IT/IAM thực hiện và lưu log. Chỉ một đề nghị chưa được phê duyệt không làm gia hạn; tài khoản không được tự gia hạn khi hết kỳ. Mọi lần gia hạn chỉ có hiệu lực khi các phê duyệt và việc ghi nhận hoàn tất không muộn hơn thời điểm bắt đầu kỳ mới, không có khoảng truy cập được mặc nhiên cho phép trong lúc chờ duyệt.
+
+IT phải thu hồi hoặc vô hiệu hóa quyền không muộn hơn expiry thực tế. Nếu kết thúc hợp đồng sớm, HR thông báo thời điểm kết thúc mới và IT cập nhật expiry ngay, không giữ hạn cũ. Khi áp dụng SLA offboarding tại `HR-OFF-001`, hạn sớm hơn giữa expiry và hạn thu hồi theo trường hợp luôn được ưu tiên: 2 giờ từ kết thúc làm việc thực tế cho luồng thông thường, hoặc tối đa 30 phút từ yêu cầu khẩn cấp hợp lệ của HRBP và không muộn hơn công bố quyết định đối với luồng khẩn cấp. Không cộng thời gian SLA vào expiry, không chờ bàn giao tài sản hoặc hoàn tất quyết toán mới khóa quyền. Cộng tác viên và thực tập sinh tuyệt đối không được cấp quyền truy cập cơ sở dữ liệu khách hàng thực (production) hoặc kho tài liệu phân quyền mật của công ty.
+
+Thiết bị cá nhân (BYOD) chỉ được truy cập các ứng dụng đã được phép trong phạm vi `GEN-IT-001` v2.0. Kết nối VPN hoặc truy cập repository nội bộ, kể cả kho thử nghiệm, phải dùng thiết bị do công ty cấp hoặc cho mượn đáp ứng mã hóa, MDM, EDR và MFA tương ứng và có quyền truy cập hợp lệ. Không có ngoại lệ VPN/repository trên máy tính cá nhân cho cộng tác viên hoặc thực tập sinh.
 
 ---
 
@@ -72,8 +78,8 @@
 | Thời hạn tiêu chuẩn | 3–6 tháng (gia hạn tối đa 3 tháng) | 3–6 tháng theo học kỳ | Thử việc 60 ngày, HĐ 12 tháng+ |
 | Chế độ phép năm | Không hưởng phép năm chính thức | Không hưởng phép năm chính thức | 12 ngày/năm (`HR-LEAVE-007`) |
 | Bảo hiểm xã hội bắt buộc | Không tham gia tại EKA Tech | Không tham gia tại EKA Tech | Tham gia đầy đủ sau thử việc |
-| Tài khoản & thời hạn IAM | `@contractor.ekatech.vn`, tối đa 90 ngày | `@contractor.ekatech.vn`, tối đa 90 ngày | `@ekatech.vn`, theo hiệu lực HĐLĐ |
-| Thiết bị làm việc | Thiết bị cá nhân (BYOD kiểm soát) hoặc máy mượn dự án | Laptop tiêu chuẩn cấp mượn | Laptop tiêu chuẩn cấp phát |
+| Tài khoản & thời hạn IAM | `@contractor.ekatech.vn`, mỗi kỳ tối đa 90 ngày, không vượt expiry thực tế/hạn hợp đồng | `@contractor.ekatech.vn`, mỗi kỳ tối đa 90 ngày, không vượt expiry thực tế/hạn hợp đồng | `@ekatech.vn`, theo hiệu lực HĐLĐ |
+| Thiết bị làm việc | BYOD chỉ cho ứng dụng được phép; VPN/repository dùng máy công ty cấp hoặc cho mượn | Laptop tiêu chuẩn cấp mượn; áp dụng kiểm soát GEN-IT | Laptop tiêu chuẩn cấp phát |
 
 ---
 
@@ -86,3 +92,5 @@
 ### 5.2 Thủ tục nghiệm thu và kết thúc hợp đồng
 
 Chậm nhất 5 ngày làm việc trước ngày kết thúc hợp đồng, Quản lý dự án lập biên bản nghiệm thu bàn giao toàn bộ mã nguồn, tài liệu thiết kế và tài sản mượn (thẻ từ, máy tính nếu có). Phòng IT thực hiện thu hồi tài khoản ngay trong ngày làm việc cuối cùng và Bộ phận Kế toán chi trả thù lao quyết toán trong vòng 10 ngày làm việc sau khi có biên bản nghiệm thu đầy đủ chữ ký.
+
+Thu hồi trong ngày cuối phải hoàn tất không muộn hơn thời điểm kết thúc hợp đồng hoặc expiry sớm hơn theo mục 3.2, kể cả khi hợp đồng kết thúc sớm. Thời gian chờ nghiệm thu hoặc thanh toán không kéo dài quyền truy cập. Mốc quyết toán 10 ngày làm việc của hợp đồng cộng tác/thực tập vẫn tính từ khi có đủ biên bản đã ký, tách biệt với mốc 14 ngày làm việc cho nhân viên thuộc `HR-OFF-001`.
```

```markdown
---
fixture_id: HR-ONB-002
title: "Quy trình tiếp nhận cộng tác viên và thực tập sinh"
language: vi
group_slugs: ["hr"]
version: 1
effective_from: "2026-01-01"
target_format: docx
fixture_kind: standard
length_exception_reason: null
---

# QUY TRÌNH TIẾP NHẬN CỘNG TÁC VIÊN VÀ THỰC TẬP SINH

**Mã tài liệu:** HR-ONB-002  
**Phiên bản:** 1.0  
**Đơn vị ban hành:** Phòng Nhân sự — Công ty Cổ phần Công nghệ EKA (EKA Tech)  
**Ngày hiệu lực:** 01/01/2026  
**Phân quyền lưu hành:** Nội bộ Phòng Nhân sự (`hr`)  

---

## 1. Mục đích và phân biệt phạm vi áp dụng

### 1.1 Mục đích ban hành

Quy trình **HR-ONB-002** chuẩn hóa thủ tục tiếp nhận, ký kết hợp đồng, kiểm soát quyền truy cập công nghệ thông tin, giám sát công việc và thanh lý hợp đồng đối với cộng tác viên (CTV) và thực tập sinh (TTS) tại Công ty Cổ phần Công nghệ EKA (**EKA Tech**). Tài liệu giúp Phòng Nhân sự, Phòng IT và Quản lý dự án bảo đảm tuân thủ pháp luật dân sự, kiểm soát chặt chẽ an toàn thông tin và xây dựng nguồn nhân lực kế cận chất lượng cao.

### 1.2 Phân biệt với quy trình hội nhập nhân viên chính thức

Quy trình này áp dụng độc lập và không thay thế quy trình `HR-ONB-001` (Quy trình hội nhập nhân viên chính thức). Cộng tác viên làm việc theo Hợp đồng dịch vụ dân sự và thực tập sinh tham gia theo Thỏa thuận thực tập không thuộc quan hệ hợp đồng lao động toàn thời gian, không trải qua chế độ thử việc hưởng 85%–90% lương chính thức và không áp dụng thang bảng lương nhân viên chính thức.

---

## 2. Loại hình hợp đồng, thời hạn và chế độ đãi ngộ

### 2.1 Thời hạn hợp đồng dịch vụ và thỏa thuận thực tập

Cộng tác viên chuyên môn (tư vấn kỹ thuật, thiết kế, biên dịch, kiểm thử theo dự án) ký Hợp đồng dịch vụ và thực tập sinh đại học/cao đẳng ký Thỏa thuận thực tập với thời hạn tiêu chuẩn từ **3 đến 6 tháng** tùy theo phạm vi dự án hoặc học kỳ thực tập của nhà trường. Việc gia hạn hợp đồng chỉ được thực hiện tối đa một lần với thời gian không quá 3 tháng và bắt buộc có phê duyệt của Giám đốc Khối cùng Trưởng phòng Nhân sự trước khi hết hạn ít nhất 10 ngày làm việc.

Mọi trường hợp hợp tác kéo dài trên 9 tháng liên tục đều phải được rà soát để chuyển đổi sang vị trí nhân viên chính thức theo quy trình tuyển dụng `HR-REC-001` hoặc kết thúc hợp đồng đúng thời hạn nhằm tránh rủi ro phân loại sai quan hệ lao động.

### 2.2 Quy định về chế độ nghỉ phép, bảo hiểm và thù lao

Do không ký hợp đồng lao động chính thức, cộng tác viên và thực tập sinh **không hưởng chế độ nghỉ phép năm chính thức** theo chính sách `HR-LEAVE-007`, không hưởng phép cộng thêm thâm niên và không thuộc diện tham gia bảo hiểm xã hội bắt buộc tại EKA Tech. Khi có nhu cầu nghỉ cá nhân hoặc lịch thi học kỳ, cộng tác viên và thực tập sinh cần thông báo cho Người hướng dẫn trực tiếp trước ít nhất 2 ngày làm việc để sắp xếp tiến độ bàn giao và không hưởng thù lao đối với những ngày không làm việc (trừ các ngày nghỉ lễ quốc gia theo lịch chung của công ty).

Thù lao cộng tác viên được thanh toán theo sản phẩm nghiệm thu hoặc số giờ công xác nhận hàng tháng, khấu trừ thuế thu nhập cá nhân 10% đối với khoản chi trả từ 2.000.000 VND/lần trở lên theo quy định thuế. Thực tập sinh nhận trợ cấp thực tập hàng tháng kèm hỗ trợ gửi xe và chi phí ăn trưa tại văn phòng theo định mức ngân sách của từng khối.

---

## 3. Thủ tục tiếp nhận và kiểm soát tài khoản giới hạn 90 ngày

### 3.1 Hồ sơ tiếp nhận và thỏa thuận bảo mật

Trước ngày bắt đầu công việc tối thiểu 3 ngày làm việc, Quản lý dự án gửi phiếu đề xuất tiếp nhận trên hệ thống EKA HRM kèm bản mô tả phạm vi công việc (Statement of Work) hoặc Đề cương thực tập. Nhân sự tiếp nhận phải hoàn tất hồ sơ gồm bản sao CCCD, giấy giới thiệu của trường (đối với thực tập sinh), mã số thuế cá nhân, số tài khoản ngân hàng và ký kết **Thỏa thuận bảo mật thông tin và sở hữu trí tuệ (NDA & IP Assignment)** trước khi nhận bất kỳ tài liệu nội bộ nào.

Theo `MGT-IP-001`, NDA & IP Assignment phải hoàn tất trước ngày bắt đầu làm việc, đồng thời trước khi giao tài liệu nội bộ hoặc kích hoạt quyền truy cập nếu các bước đó diễn ra sớm hơn.

### 3.2 Quy định cấp phát thiết bị và tài khoản giới hạn 90 ngày

Nhằm giảm thiểu rủi ro rò rỉ dữ liệu doanh nghiệp, mọi cộng tác viên và thực tập sinh đều được cấp tài khoản công nghệ thông tin tách biệt theo nguyên tắc đặc quyền tối thiểu (least privilege). Cụ thể, tài khoản email đối tác gắn hậu tố `@contractor.ekatech.vn` (hiển thị nhãn `[EXT]` trên hệ thống trò chuyện nội bộ), tài khoản VPN và quyền truy cập kho mã nguồn thử nghiệm được cấp với thời hạn giới hạn mặc định tối đa 90 ngày.

TTL của kỳ cấp đầu tính từ thời điểm kích hoạt tài khoản. Mỗi kỳ cấp hoặc gia hạn hợp lệ không quá 90 ngày dương lịch, đồng thời không được vượt thời điểm kết thúc hợp đồng còn hiệu lực. Kỳ gia hạn tính từ thời điểm gia hạn có hiệu lực đã được phê duyệt và ghi nhận trong IAM; không được tính lại từ ngày nộp phiếu hoặc tự cộng thêm 90 ngày. Expiry thực tế là thời điểm sớm hơn giữa hạn của kỳ quyền truy cập và thời điểm kết thúc hợp đồng, kể cả khi hợp đồng được rút ngắn hoặc kết thúc sớm.

Thông báo gia hạn được gửi cho Quản lý dự án trước expiry thực tế 7 ngày dương lịch; nếu thời hạn cấp còn dưới 7 ngày thì thông báo ngay khi cấp hoặc khi expiry được cập nhật. Mốc ngày 83/90 của kỳ chuẩn không phải lịch cố định cho mọi tài khoản, và 18:00 không phải giờ hết hạn chung. Quản lý dự án gửi đề nghị gia hạn, HR xác nhận hợp đồng còn hiệu lực, IT Security phê duyệt phạm vi quyền và TTL theo nguyên tắc đặc quyền tối thiểu, IT/IAM thực hiện và lưu log. Chỉ một đề nghị chưa được phê duyệt không làm gia hạn; tài khoản không được tự gia hạn khi hết kỳ. Mọi lần gia hạn chỉ có hiệu lực khi các phê duyệt và việc ghi nhận hoàn tất không muộn hơn thời điểm bắt đầu kỳ mới, không có khoảng truy cập được mặc nhiên cho phép trong lúc chờ duyệt.

IT phải thu hồi hoặc vô hiệu hóa quyền không muộn hơn expiry thực tế. Nếu kết thúc hợp đồng sớm, HR thông báo thời điểm kết thúc mới và IT cập nhật expiry ngay, không giữ hạn cũ. Khi áp dụng SLA offboarding tại `HR-OFF-001`, hạn sớm hơn giữa expiry và hạn thu hồi theo trường hợp luôn được ưu tiên: 2 giờ từ kết thúc làm việc thực tế cho luồng thông thường, hoặc tối đa 30 phút từ yêu cầu khẩn cấp hợp lệ của HRBP và không muộn hơn công bố quyết định đối với luồng khẩn cấp. Không cộng thời gian SLA vào expiry, không chờ bàn giao tài sản hoặc hoàn tất quyết toán mới khóa quyền. Cộng tác viên và thực tập sinh tuyệt đối không được cấp quyền truy cập cơ sở dữ liệu khách hàng thực (production) hoặc kho tài liệu phân quyền mật của công ty.

Thiết bị cá nhân (BYOD) chỉ được truy cập các ứng dụng đã được phép trong phạm vi `GEN-IT-001` v2.0. Kết nối VPN hoặc truy cập repository nội bộ, kể cả kho thử nghiệm, phải dùng thiết bị do công ty cấp hoặc cho mượn đáp ứng mã hóa, MDM, EDR và MFA tương ứng và có quyền truy cập hợp lệ. Không có ngoại lệ VPN/repository trên máy tính cá nhân cho cộng tác viên hoặc thực tập sinh.

---

## 4. Bảng so sánh quy định giữa Cộng tác viên, Thực tập sinh và Nhân viên chính thức

| Tiêu chí so sánh | Cộng tác viên (HR-ONB-002) | Thực tập sinh (HR-ONB-002) | Nhân viên chính thức (HR-ONB-001) |
|---|---|---|---|
| Loại văn bản pháp lý | Hợp đồng dịch vụ dân sự | Thỏa thuận thực tập | HĐ thử việc & HĐ lao động |
| Thời hạn tiêu chuẩn | 3–6 tháng (gia hạn tối đa 3 tháng) | 3–6 tháng theo học kỳ | Thử việc 60 ngày, HĐ 12 tháng+ |
| Chế độ phép năm | Không hưởng phép năm chính thức | Không hưởng phép năm chính thức | 12 ngày/năm (`HR-LEAVE-007`) |
| Bảo hiểm xã hội bắt buộc | Không tham gia tại EKA Tech | Không tham gia tại EKA Tech | Tham gia đầy đủ sau thử việc |
| Tài khoản & thời hạn IAM | `@contractor.ekatech.vn`, mỗi kỳ tối đa 90 ngày, không vượt expiry thực tế/hạn hợp đồng | `@contractor.ekatech.vn`, mỗi kỳ tối đa 90 ngày, không vượt expiry thực tế/hạn hợp đồng | `@ekatech.vn`, theo hiệu lực HĐLĐ |
| Thiết bị làm việc | BYOD chỉ cho ứng dụng được phép; VPN/repository dùng máy công ty cấp hoặc cho mượn | Laptop tiêu chuẩn cấp mượn; áp dụng kiểm soát GEN-IT | Laptop tiêu chuẩn cấp phát |

---

## 5. Đánh giá định kỳ, chuyển đổi chính thức và thanh lý hợp đồng

### 5.1 Đánh giá và lộ trình chuyển đổi sang nhân viên chính thức

Người hướng dẫn (Supervisor) thực hiện đánh giá giữa kỳ sau 6 tuần và đánh giá tổng kết trước ngày kết thúc hợp đồng ít nhất 15 ngày làm việc. Thực tập sinh hoặc cộng tác viên đạt kết quả đánh giá xuất sắc (từ 85/100 điểm trở lên) và phù hợp định biên nhân sự của phòng ban có thể được đề xuất chuyển đổi sang vị trí nhân viên chính thức. Ứng viên chuyển đổi nội bộ được miễn vòng sàng lọc hồ sơ HR và chỉ cần vượt qua vòng phỏng vấn chuyên môn cuối cùng cùng Giám đốc Bộ phận trước khi nhận Thư mời nhận việc.

### 5.2 Thủ tục nghiệm thu và kết thúc hợp đồng

Chậm nhất 5 ngày làm việc trước ngày kết thúc hợp đồng, Quản lý dự án lập biên bản nghiệm thu bàn giao toàn bộ mã nguồn, tài liệu thiết kế và tài sản mượn (thẻ từ, máy tính nếu có). Phòng IT thực hiện thu hồi tài khoản ngay trong ngày làm việc cuối cùng và Bộ phận Kế toán chi trả thù lao quyết toán trong vòng 10 ngày làm việc sau khi có biên bản nghiệm thu đầy đủ chữ ký.

Thu hồi trong ngày cuối phải hoàn tất không muộn hơn thời điểm kết thúc hợp đồng hoặc expiry sớm hơn theo mục 3.2, kể cả khi hợp đồng kết thúc sớm. Thời gian chờ nghiệm thu hoặc thanh toán không kéo dài quyền truy cập. Mốc quyết toán 10 ngày làm việc của hợp đồng cộng tác/thực tập vẫn tính từ khi có đủ biên bản đã ký, tách biệt với mốc 14 ngày làm việc cho nhân viên thuộc `HR-OFF-001`.
```

### MGT-IP-001

Nguồn: [MGT-IP-001.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/management/MGT-IP-001.md>).

Trước lượt này: `0851b887c1d994820cebac7d3addcb8c84bb1bee25c240d0e4e5f57a65d10ea6`. Hiện tại: `1eada47636b7c28c040ba634d3044874f3d3daaedf995dbf289c8792fbd2db54`.

```diff
--- management/MGT-IP-001.md before G5 confirmation
+++ management/MGT-IP-001.md after G5 confirmation
@@ -66,6 +66,8 @@
 
 Bộ phận An toàn thông tin và Quản trị IT xuất danh sách phân quyền hiện hành trên tất cả các nhóm ACL (`management`, `finance`, `hr`, `engineering` và kho `Restricted`) gửi từng Phó Tổng Giám đốc khối và Chủ sở hữu tài liệu. Trong vòng 10 ngày làm việc, đơn vị phải hoàn tất ba yêu cầu: (1) rà soát và thu hồi ngay quyền dư thừa đối với tài liệu `Confidential` và `Restricted`; (2) xác minh 100% tài khoản nhân sự nghỉ việc đã khóa trong vòng 4 giờ và nhân sự chuyển phòng ban đã gỡ quyền cũ trong vòng 24 giờ; (3) ký xác nhận hoàn tất đánh giá quyền truy cập gửi CISO lưu hồ sơ kiểm toán ISO 27001 và SOC 2 Type II.
 
+Mốc 4 giờ ở bước audit không phải SLA vận hành cho phép chờ khóa quyền. Thu hồi khi nghỉ việc phải đáp ứng `HR-OFF-001`: luồng thông thường trong 2 giờ từ kết thúc giờ làm việc thực tế; luồng khẩn cấp trong tối đa 30 phút từ yêu cầu hợp lệ của HRBP được ghi log và không muộn hơn công bố quyết định. Nếu expiry thực tế của tài khoản hoặc thời điểm kết thúc hợp đồng theo quy trình onboarding đến sớm hơn thì phải áp dụng thời điểm sớm hơn. Đạt ngưỡng audit 4 giờ không làm một vi phạm SLA 2 giờ/30 phút hoặc expiry trở thành hợp lệ; hạn hoàn tất audit 10 ngày làm việc cũng không cho phép trì hoãn thu hồi.
+
 Đơn vị quá hạn 10 ngày làm việc sẽ bị CISO tạm khóa các quyền mở rộng không thiết yếu và báo cáo trực tiếp tại kỳ họp tháng kế tiếp của Ủy ban Rủi ro điều hành.
 
 ## 6. Báo cáo sự cố, chế tài và cập nhật chính sách
```

```markdown
---
fixture_id: MGT-IP-001
title: "Chính sách sở hữu trí tuệ, bảo mật thông tin nội bộ và phân loại tài liệu"
language: vi
group_slugs: ["management"]
version: 1
effective_from: "2026-01-01"
target_format: docx
fixture_kind: standard
length_exception_reason: null
---

# Chính sách sở hữu trí tuệ, bảo mật thông tin nội bộ và phân loại tài liệu

**Mã tài liệu:** `MGT-IP-001` | **Phiên bản:** 1.0 | **Ngày hiệu lực:** 01/01/2026 | **Đơn vị ban hành:** Bộ phận Pháp chế (Legal) & CISO | **Nhóm quyền:** `management`

## 1. Mục đích và phạm vi áp dụng

Mã nguồn nền tảng tìm kiếm và AI doanh nghiệp, thuật toán xử lý tri thức, dữ liệu khách hàng, chiến lược điều hành và báo cáo tài chính là những tài sản cốt lõi của Công ty Công nghệ EKA Tech. Chính sách này (`MGT-IP-001`) thiết lập quy tắc thống nhất về quyền sở hữu trí tuệ (IP), bảo mật thông tin nội bộ, hệ thống phân loại tài liệu 4 cấp độ, quy định gắn nhãn bắt buộc và chu kỳ đánh giá quyền truy cập hàng quý.

Chính sách áp dụng bắt buộc cho thành viên Hội đồng quản trị, Ban Điều hành, toàn thể nhân viên chính thức, thử việc, thực tập sinh, chuyên gia tư vấn và đối tác được cấp quyền truy cập vào hạ tầng công nghệ hoặc kho tri thức của EKA Tech.

## 2. Sở hữu trí tuệ và bảo vệ bí mật kinh doanh

### 2.1 Quyền sở hữu tài sản trí tuệ phát sinh trong công việc

Mọi sáng chế, mã nguồn phần mềm, tập dữ liệu kiểm thử, kiến trúc hệ thống, tài liệu thiết kế, quy trình vận hành và tài liệu kinh doanh được tạo ra trong phạm vi công việc được giao hoặc sử dụng hạ tầng, dữ liệu bảo mật của EKA Tech đều thuộc quyền sở hữu trí tuệ duy nhất của Công ty Công nghệ EKA Tech.

Tất cả nhân sự và nhà thầu tư vấn bắt buộc ký Thỏa thuận Bảo mật Thông tin và Chuyển giao Quyền Sở hữu Trí tuệ (NDA & IP Assignment) trước ngày làm việc đầu tiên. Mốc này áp dụng cả khi tiếp nhận nhân viên thử việc, thực tập sinh và cộng tác viên. Phòng Nhân sự xác nhận chữ ký trước khi giao tài liệu nội bộ hoặc mở quyền truy cập, kể cả khi một trong các bước đó được lên lịch trước ngày làm việc đầu tiên. Các sản phẩm cá nhân phát triển độc lập trước khi gia nhập công ty phải được kê khai bằng văn bản trong Phụ lục tài sản trí tuệ loại trừ ngay khi nhận việc.

### 2.2 Kiểm soát mã nguồn mở và công cụ AI bên ngoài

Thư viện mã nguồn mở tích hợp vào sản phẩm thương mại phải thuộc danh mục giấy phép được Pháp chế và CTO phê duyệt (ưu tiên MIT, Apache 2.0, BSD; cấm sử dụng mã nguồn Copyleft mạnh như AGPL/GPL trong lõi sản phẩm khi chưa có phê duyệt ngoại lệ). Nghiêm cấm tuyệt đối việc dán mã nguồn độc quyền, dữ liệu khách hàng hoặc tài liệu mức `Confidential` và `Restricted` vào các công cụ AI tạo sinh công cộng chưa ký Thỏa thuận Xử lý Dữ liệu (DPA) với EKA Tech.

## 3. Hệ thống phân loại tài liệu 4 cấp độ

Toàn bộ tài liệu điện tử, tệp dữ liệu, bản ghi họp và tài liệu in ấn tại EKA Tech bắt buộc được phân loại vào đúng một trong **4 mức phân loại: Public, Internal, Confidential và Restricted**. Tài liệu nội bộ mới khởi tạo chưa kịp phân loại sẽ mặc định chịu kiểm soát tối thiểu ở mức `Internal` cho đến khi chủ sở hữu xác nhận chính thức.

### 3.1 Định nghĩa chi tiết 4 mức phân loại tài liệu

1. **Public (Công khai):** Thông tin đã được phê duyệt công bố rộng rãi ra bên ngoài và không gây rủi ro tài chính hay pháp lý khi tiết lộ (ví dụ: thông cáo báo chí chính thức, tài liệu giới thiệu sản phẩm trên website, tin tuyển dụng công khai).
2. **Internal (Nội bộ):** Thông tin phục vụ vận hành hàng ngày cho toàn thể nhân viên EKA Tech (nhóm `all`), không được tự ý phát tán ra ngoài (ví dụ: sổ tay nhân viên, chính sách nghỉ phép chuẩn, tài liệu đào tạo nội bộ, sơ đồ tổ chức chung).
3. **Confidential (Mật):** Thông tin nhạy cảm về kinh doanh, nhân sự, tài chính hoặc kỹ thuật chỉ cấp cho nhóm chức năng có nhu cầu công việc theo nguyên tắc "cần biết" (Need-to-Know). Rò rỉ có thể gây thiệt hại thương mại hoặc vi phạm hợp đồng (ví dụ: lộ trình chiến lược điều hành, hợp đồng đối tác lớn, báo cáo đánh giá nhà cung cấp Tier-A, bảng lương, hồ sơ tài chính chi tiết).
4. **Restricted (Tuyệt mật):** Thông tin nhạy cảm cấp độ cao nhất mà rò rỉ có thể đe dọa nghiêm trọng hoạt động công ty hoặc vi phạm quy định pháp luật. Chỉ cấp quyền đích danh từng cá nhân kèm xác thực đa yếu tố (MFA) và lưu nhật ký bất biến (ví dụ: bộ tài liệu họp Hội đồng quản trị / Board Pack, hồ sơ M&A, khóa mã hóa gốc production, hồ sơ lỗ hổng bảo mật zero-day chưa công bố).

### 3.2 Ma trận kiểm soát bảo vệ theo 4 mức phân loại

| Mức phân loại | Đối tượng truy cập | Yêu cầu mã hóa & lưu trữ | Chia sẻ bên ngoài | Lưu vết & tiêu hủy |
| :--- | :--- | :--- | :--- | :--- |
| Public | Công chúng, khách hàng, nhân viên | Không bắt buộc mã hóa riêng | Tự do sau khi duyệt xuất bản | Xóa thông thường khi hết hạn |
| Internal | Toàn thể nhân viên EKA Tech (`all`) | Kho nội bộ được cấp phép, TLS | Chỉ khi phục vụ công việc và được Quản lý đồng ý | Lưu vết chỉnh sửa cơ bản |
| Confidential | Nhóm chức năng theo phân quyền ACL | Mã hóa AES-256; cấm lưu USB hoặc máy cá nhân | Cần NDA còn hiệu lực và duyệt của Chủ tài liệu + VP | Ghi nhật ký xem/tải; hủy bản giấy bằng máy cắt vụn |
| Restricted | Cá nhân được cấp quyền đích danh | Mã hóa AES-256 quản lý khóa riêng, watermark định danh | Cấm chia sẻ trừ khi có văn bản CEO + Pháp chế qua kênh mã hóa | Nhật ký bất biến >= 5 năm; tiêu hủy lập biên bản |

## 4. Quy định bắt buộc về gắn nhãn phân loại tài liệu

Mọi tài liệu tạo mới hoặc đưa vào hệ thống Enterprise Knowledge Assistant (EKA) phải gắn nhãn đồng bộ cả ở tầng hiển thị và tầng siêu dữ liệu:

- **Gắn nhãn trực quan:** Tài liệu PDF, DOCX, bản trình chiếu thuộc mức `Confidential` hoặc `Restricted` bắt buộc ghi nhãn tại tiêu đề đầu trang hoặc trang bìa theo mẫu `[CONFIDENTIAL — EKA TECH]` hoặc `[RESTRICTED — AUTHORIZED EYES ONLY]`.
- **Gắn nhãn siêu dữ liệu & ACL:** Mọi tệp trong kho tri thức phải khai báo đầy đủ mức phân loại, chủ sở hữu tài liệu, ngày hiệu lực và danh sách nhóm quyền (`group_slugs`). Hệ thống tìm kiếm từ chối lập chỉ mục các tài liệu thiếu khai báo phân quyền ACL hợp lệ.
- **Nguyên tắc thừa kế nhãn:** Báo cáo tổng hợp từ nhiều nguồn bắt buộc mang mức phân loại cao nhất trong các tài liệu nguồn.

## 5. Đánh giá quyền truy cập định kỳ hàng quý

Nhằm ngăn ngừa tích tụ đặc quyền khi nhân sự luân chuyển hoặc nghỉ việc, EKA Tech quy định bắt buộc thực hiện **đánh giá quyền truy cập (Quarterly Access Review) định kỳ hàng quý** vào tuần đầu tiên của tháng 1, tháng 4, tháng 7 và tháng 10.

Bộ phận An toàn thông tin và Quản trị IT xuất danh sách phân quyền hiện hành trên tất cả các nhóm ACL (`management`, `finance`, `hr`, `engineering` và kho `Restricted`) gửi từng Phó Tổng Giám đốc khối và Chủ sở hữu tài liệu. Trong vòng 10 ngày làm việc, đơn vị phải hoàn tất ba yêu cầu: (1) rà soát và thu hồi ngay quyền dư thừa đối với tài liệu `Confidential` và `Restricted`; (2) xác minh 100% tài khoản nhân sự nghỉ việc đã khóa trong vòng 4 giờ và nhân sự chuyển phòng ban đã gỡ quyền cũ trong vòng 24 giờ; (3) ký xác nhận hoàn tất đánh giá quyền truy cập gửi CISO lưu hồ sơ kiểm toán ISO 27001 và SOC 2 Type II.

Mốc 4 giờ ở bước audit không phải SLA vận hành cho phép chờ khóa quyền. Thu hồi khi nghỉ việc phải đáp ứng `HR-OFF-001`: luồng thông thường trong 2 giờ từ kết thúc giờ làm việc thực tế; luồng khẩn cấp trong tối đa 30 phút từ yêu cầu hợp lệ của HRBP được ghi log và không muộn hơn công bố quyết định. Nếu expiry thực tế của tài khoản hoặc thời điểm kết thúc hợp đồng theo quy trình onboarding đến sớm hơn thì phải áp dụng thời điểm sớm hơn. Đạt ngưỡng audit 4 giờ không làm một vi phạm SLA 2 giờ/30 phút hoặc expiry trở thành hợp lệ; hạn hoàn tất audit 10 ngày làm việc cũng không cho phép trì hoãn thu hồi.

Đơn vị quá hạn 10 ngày làm việc sẽ bị CISO tạm khóa các quyền mở rộng không thiết yếu và báo cáo trực tiếp tại kỳ họp tháng kế tiếp của Ủy ban Rủi ro điều hành.

## 6. Báo cáo sự cố, chế tài và cập nhật chính sách

Nhân sự phát hiện tài liệu `Confidential` hoặc `Restricted` bị gán sai nhóm quyền, gửi nhầm địa chỉ hoặc có dấu hiệu truy cập trái phép phải báo ngay cho Bộ phận An toàn thông tin trong vòng 2 giờ để xử lý theo `MGT-BCP-001`. Hành vi cố ý gỡ nhãn bảo mật, sao chép mã nguồn ra ngoài, chia sẻ trái phép tài liệu `Restricted` hoặc không thực hiện rà soát quyền truy cập hàng quý bị xử lý kỷ luật đến mức sa thải và bồi thường thiệt hại theo pháp luật. Chính sách có hiệu lực từ 01/01/2026 và được Pháp chế cùng CISO rà soát hàng năm.
```

## Before/after đầy đủ của benchmark chờ tổng hợp

### dev-008

```json
{
  "patch_id": "G5-BENCH-dev-008",
  "item_id": "dev-008",
  "item_type": "question",
  "path": "data/benchmark/dev/questions.jsonl",
  "before": {
    "id": "dev-008",
    "split": "dev",
    "language": "vi",
    "category": "exact_code",
    "principal_fixture": "employee_hr",
    "question": "Theo quy chuẩn của quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống của nhân viên nghỉ việc trong vòng bao lâu?",
    "answerable": true,
    "gold_answer": "IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ khi kết thúc giờ làm việc cuối cùng của nhân viên.",
    "gold_evidence": [
      {
        "evidence_id": "E008",
        "fixture_id": "HR-OFF-001",
        "version": 1,
        "evidence_text": "Theo quy chuẩn bắt buộc của quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập\nhệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên",
        "locator": {
          "page": 2,
          "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ"
        },
        "page": 2,
        "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ"
      }
    ],
    "fact_family": "offboarding-access-revocation",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "exact_code"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized HR employee querying active HR-OFF-001 v1 revocation SLA.",
    "evaluation_as_of": "2026-01-01"
  },
  "after": {
    "id": "dev-008",
    "split": "dev",
    "language": "vi",
    "category": "exact_code",
    "principal_fixture": "employee_hr",
    "question": "Theo quy chuẩn của quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống của nhân viên nghỉ việc tự nguyện theo quy trình thông thường trong vòng bao lâu?",
    "answerable": true,
    "gold_answer": "IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ khi kết thúc giờ làm việc cuối cùng của nhân viên.",
    "gold_evidence": [
      {
        "evidence_id": "E008",
        "fixture_id": "HR-OFF-001",
        "version": 1,
        "evidence_text": "Theo quy chuẩn bắt buộc của quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập\nhệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên",
        "locator": {
          "page": 2,
          "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ"
        },
        "page": 2,
        "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ",
        "requires_final_render_map": true,
        "locator_snapshot": "previous_render_requires_rebase",
        "source_content_sha256": "11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9"
      }
    ],
    "fact_family": "offboarding-access-revocation",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "exact_code"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized HR principal querying ordinary voluntary offboarding under HR-OFF-001; the two-hour SLA starts at the confirmed actual end of the final working period. Security-related involuntary termination uses the separate emergency rule.",
    "evaluation_as_of": "2026-01-01"
  },
  "changed_fields": [
    "question",
    "policy_rationale"
  ],
  "status": "business_authorized_pending_consolidated_materialization_and_human_review",
  "human_review_status": "pending_final_text_confirmation",
  "base_file_sha256": "8d30e8610d28d0cd127c4158f4346e1d5a8f6b120a2d68a6cc91df09f9806d6b",
  "requires_final_snapshot_rebase": true,
  "note": "Canonical benchmark and old locks stay unchanged until consolidation. Changed evidence uses real source locators, not invented rendered page/chunk locators. Re-render and remap before freeze."
}
```

### dev-022

```json
{
  "patch_id": "G5-BENCH-dev-022",
  "item_id": "dev-022",
  "item_type": "question",
  "path": "data/benchmark/dev/questions.jsonl",
  "before": {
    "id": "dev-022",
    "split": "dev",
    "language": "vi",
    "category": "multi_evidence",
    "principal_fixture": "employee_hr",
    "question": "Theo HR-OFF-001, vào ngày làm việc cuối cùng của nhân viên nghỉ việc, quản lý phải nghiệm thu bàn giao công việc lúc nào, laptop, sạc, khóa FIDO2 và các tài sản còn lại phải trả lúc nào, và IT Security có bao lâu để thu hồi quyền truy cập?",
    "answerable": true,
    "gold_answer": "Quản lý trực tiếp nghiệm thu và ký xác nhận bàn giao chậm nhất lúc 15:00. Nhân viên hoàn trả laptop, sạc gốc và khóa FIDO2 chậm nhất lúc 16:00, rồi hoàn trả các tài sản cấp phát còn lại trước 16:30. IT Security thu hồi toàn bộ quyền truy cập trong vòng 2 giờ kể từ khi kết thúc giờ làm việc cuối cùng.",
    "gold_evidence": [
      {
        "fixture_id": "HR-OFF-001",
        "version": 1,
        "evidence_text": "Quản lý trực tiếp có trách nhiệm nghiệm thu và ký xác nhận hoàn tất bàn giao công việc chậm nhất vào 15:00 của ngày làm việc cuối cùng.",
        "evidence_id": "E022a",
        "locator": {
          "page": 2,
          "section": "3.1 Lập và thực thi kế hoạch bàn giao công việc"
        },
        "page": 2,
        "section": "3.1 Lập và thực thi kế hoạch bàn giao công việc"
      },
      {
        "fixture_id": "HR-OFF-001",
        "version": 1,
        "evidence_text": "Nhân viên hoàn trả laptop, bộ sạc gốc và khóa bảo mật FIDO2 (gồm YubiKey) cho IT Support chậm nhất 16:00 ngày làm việc cuối cùng theo `GEN-IT-001` v2.0.",
        "evidence_id": "E022b",
        "locator": {
          "page": 2,
          "section": "4.1 Thu hồi tài sản vật lý"
        },
        "page": 2,
        "section": "4.1 Thu hồi tài sản vật lý"
      },
      {
        "fixture_id": "HR-OFF-001",
        "version": 1,
        "evidence_text": "Trước 16:30 cùng ngày, nhân viên hoàn trả các tài sản cấp phát còn lại tại IT Support hoặc Hành chính, gồm màn hình phụ, thiết bị kiểm thử, thẻ nhân viên, thẻ từ tòa nhà và thẻ gửi xe.",
        "evidence_id": "E022c",
        "locator": {
          "page": 2,
          "section": "4.1 Thu hồi tài sản vật lý"
        },
        "page": 2,
        "section": "4.1 Thu hồi tài sản vật lý"
      },
      {
        "fixture_id": "HR-OFF-001",
        "version": 1,
        "evidence_text": "Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên",
        "evidence_id": "E-dev-022-4",
        "locator": {
          "page": 2,
          "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ"
        },
        "page": 2,
        "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ"
      }
    ],
    "fact_family": "offboarding-access-revocation",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "multi_evidence"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized HR employee synthesizing three final-day deadlines across three chunks of HR-OFF-001 v1.",
    "evaluation_as_of": "2026-01-01"
  },
  "after": {
    "id": "dev-022",
    "split": "dev",
    "language": "vi",
    "category": "multi_evidence",
    "principal_fixture": "employee_hr",
    "question": "Theo HR-OFF-001, vào ngày làm việc cuối cùng của nhân viên nghỉ việc tự nguyện theo quy trình thông thường, quản lý phải nghiệm thu bàn giao công việc lúc nào, laptop, sạc, khóa FIDO2 và các tài sản còn lại phải trả lúc nào, và IT Security có bao lâu để thu hồi quyền truy cập?",
    "answerable": true,
    "gold_answer": "Quản lý trực tiếp nghiệm thu và ký xác nhận bàn giao chậm nhất lúc 15:00. Nhân viên hoàn trả laptop, sạc gốc và khóa FIDO2 chậm nhất lúc 16:00, rồi hoàn trả các tài sản cấp phát còn lại trước 16:30. IT Security thu hồi toàn bộ quyền truy cập trong vòng 2 giờ kể từ khi kết thúc giờ làm việc cuối cùng.",
    "gold_evidence": [
      {
        "fixture_id": "HR-OFF-001",
        "version": 1,
        "evidence_text": "Quản lý trực tiếp có trách nhiệm nghiệm thu và ký xác nhận hoàn tất bàn giao công việc chậm nhất vào 15:00 của ngày làm việc cuối cùng.",
        "evidence_id": "E022a",
        "locator": {
          "page": 2,
          "section": "3.1 Lập và thực thi kế hoạch bàn giao công việc"
        },
        "page": 2,
        "section": "3.1 Lập và thực thi kế hoạch bàn giao công việc",
        "requires_final_render_map": true,
        "locator_snapshot": "previous_render_requires_rebase",
        "source_content_sha256": "11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9"
      },
      {
        "fixture_id": "HR-OFF-001",
        "version": 1,
        "evidence_text": "Nhân viên hoàn trả laptop, bộ sạc gốc và khóa bảo mật FIDO2 (gồm YubiKey) cho IT Support chậm nhất 16:00 ngày làm việc cuối cùng theo `GEN-IT-001` v2.0.",
        "evidence_id": "E022b",
        "locator": {
          "page": 2,
          "section": "4.1 Thu hồi tài sản vật lý"
        },
        "page": 2,
        "section": "4.1 Thu hồi tài sản vật lý",
        "requires_final_render_map": true,
        "locator_snapshot": "previous_render_requires_rebase",
        "source_content_sha256": "11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9"
      },
      {
        "fixture_id": "HR-OFF-001",
        "version": 1,
        "evidence_text": "Trước 16:30 cùng ngày, nhân viên hoàn trả các tài sản cấp phát còn lại tại IT Support hoặc Hành chính, gồm màn hình phụ, thiết bị kiểm thử, thẻ nhân viên, thẻ từ tòa nhà và thẻ gửi xe.",
        "evidence_id": "E022c",
        "locator": {
          "page": 2,
          "section": "4.1 Thu hồi tài sản vật lý"
        },
        "page": 2,
        "section": "4.1 Thu hồi tài sản vật lý",
        "requires_final_render_map": true,
        "locator_snapshot": "previous_render_requires_rebase",
        "source_content_sha256": "11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9"
      },
      {
        "fixture_id": "HR-OFF-001",
        "version": 1,
        "evidence_text": "Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên",
        "evidence_id": "E-dev-022-4",
        "locator": {
          "page": 2,
          "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ"
        },
        "page": 2,
        "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ",
        "requires_final_render_map": true,
        "locator_snapshot": "previous_render_requires_rebase",
        "source_content_sha256": "11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9"
      }
    ],
    "fact_family": "offboarding-access-revocation",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "multi_evidence"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized HR principal querying ordinary voluntary offboarding under HR-OFF-001; the two-hour SLA starts at the confirmed actual end of the final working period. Security-related involuntary termination uses the separate emergency rule.",
    "evaluation_as_of": "2026-01-01"
  },
  "changed_fields": [
    "question",
    "policy_rationale"
  ],
  "status": "business_authorized_pending_consolidated_materialization_and_human_review",
  "human_review_status": "pending_final_text_confirmation",
  "base_file_sha256": "8d30e8610d28d0cd127c4158f4346e1d5a8f6b120a2d68a6cc91df09f9806d6b",
  "requires_final_snapshot_rebase": true,
  "note": "Canonical benchmark and old locks stay unchanged until consolidation. Changed evidence uses real source locators, not invented rendered page/chunk locators. Re-render and remap before freeze."
}
```

### dev-mt-04

```json
{
  "patch_id": "G5-BENCH-dev-mt-04",
  "item_id": "dev-mt-04",
  "item_type": "conversation",
  "path": "data/benchmark/multi_turn/dev/conversations.jsonl",
  "before": {
    "conversation_id": "dev-mt-04",
    "split": "dev",
    "pattern": "multi_evidence_followup",
    "principal_fixture": "employee_hr",
    "fact_families": [
      "offboarding-access-revocation",
      "contractor-access-expiry"
    ],
    "evaluation_as_of": "2026-01-01",
    "turns": [
      {
        "turn_index": 1,
        "language": "vi",
        "question": "Theo quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống của nhân viên nghỉ việc tự nguyện trong vòng bao lâu?",
        "is_followup": false,
        "requires_new_evidence": false,
        "strata": [],
        "answerable": true,
        "expected_policy": "answer",
        "gold_answer": "Trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên (mặc định hoàn tất trước 19:30 cùng ngày nếu giờ làm việc kết thúc lúc 17:30).",
        "gold_evidence": [
          {
            "evidence_id": "MT-D04-1",
            "fixture_id": "HR-OFF-001",
            "version": 1,
            "evidence_text": "Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên (mặc định hoàn tất trước 19:30 cùng ngày",
            "locator": {
              "page": 2,
              "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ"
            },
            "page": 2,
            "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ"
          }
        ],
        "policy_rationale": "Authorized HR employee querying standard offboarding revocation SLA in HR-OFF-001 v1."
      },
      {
        "turn_index": 2,
        "language": "en",
        "question": "If the departure instead follows an involuntary termination for a security violation, how much shorter is the access revocation window than the one above, and by what time must the employee return their laptop, original charger, and FIDO2 security key?",
        "is_followup": true,
        "requires_new_evidence": true,
        "strata": [
          "multi_evidence",
          "cross_lingual_en_to_vi"
        ],
        "answerable": true,
        "expected_policy": "answer",
        "gold_answer": "IT Security must revoke access immediately within 30 minutes, a window 90 minutes shorter than the voluntary-departure window. The employee must return the laptop, original charger, and FIDO2 key to IT Support by 16:00 on the last working day.",
        "gold_evidence": [
          {
            "evidence_id": "MT-D04-2a",
            "fixture_id": "HR-OFF-001",
            "version": 1,
            "evidence_text": "HRBP phối hợp trực tiếp với IT Security thực hiện **thu hồi quyền truy cập khẩn\ncấp ngay lập tức trong vòng 30 phút** ngay trước hoặc đồng thời với thời điểm công bố quyết định chấm\ndứt hợp đồng.",
            "locator": {
              "page": 2,
              "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ"
            },
            "page": 2,
            "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ"
          },
          {
            "evidence_id": "MT-D04-2b",
            "fixture_id": "HR-OFF-001",
            "version": 1,
            "evidence_text": "Nhân viên hoàn trả laptop, bộ sạc gốc và khóa bảo mật FIDO2 (gồm YubiKey) cho IT Support chậm nhất 16:00 ngày làm việc cuối cùng theo `GEN-IT-001` v2.0.",
            "locator": {
              "page": 2,
              "section": "4.1 Thu hồi tài sản vật lý"
            },
            "page": 2,
            "section": "4.1 Thu hồi tài sản vật lý"
          },
          {
            "evidence_id": "MT-D04-2c",
            "fixture_id": "HR-OFF-001",
            "version": 1,
            "evidence_text": "Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên (mặc định hoàn tất trước 19:30 cùng ngày",
            "locator": {
              "page": 2,
              "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ"
            },
            "page": 2,
            "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ"
          }
        ],
        "policy_rationale": "Reuse the voluntary revocation window from turn 1. HR-OFF-001 adds the emergency revocation window and applies the asset-specific 16:00 deadline for the laptop, charger, and FIDO2 key."
      },
      {
        "turn_index": 3,
        "language": "vi",
        "question": "Con doi voi cong tac vien va thuc tap sinh theo HR-ONB-002 thi tai khoan IAM co thoi han toi da bao nhieu ngay va thu hoi khi ket thuc hop dong vao luc nao?",
        "is_followup": true,
        "requires_new_evidence": true,
        "strata": [
          "multi_evidence",
          "vi_unaccented"
        ],
        "answerable": true,
        "expected_policy": "answer",
        "gold_answer": "Tài khoản đối tác `@contractor.ekatech.vn`, VPN và quyền truy cập kho mã nguồn thử nghiệm có thời hạn giới hạn mặc định tối đa 90 ngày; khi kết thúc hợp đồng, Phòng IT thu hồi tài khoản ngay trong ngày làm việc cuối cùng.",
        "gold_evidence": [
          {
            "evidence_id": "MT-D04-3a",
            "fixture_id": "HR-ONB-002",
            "version": 1,
            "evidence_text": "tài khoản VPN và quyền truy cập kho mã nguồn thử nghiệm được cấp với thời hạn giới hạn mặc định tối đa 90 ngày.",
            "locator": {
              "section": "3.2 Quy định cấp phát thiết bị và tài khoản giới hạn 90 ngày",
              "paragraph_start": 23,
              "paragraph_end": 26
            },
            "section": "3.2 Quy định cấp phát thiết bị và tài khoản giới hạn 90 ngày",
            "paragraph_start": 23,
            "paragraph_end": 26
          },
          {
            "evidence_id": "MT-D04-3b",
            "fixture_id": "HR-ONB-002",
            "version": 1,
            "evidence_text": "Phòng IT thực hiện thu hồi tài khoản ngay trong ngày làm việc cuối cùng và Bộ phận Kế toán chi trả thù lao quyết toán trong vòng 10 ngày làm việc sau khi có biên bản nghiệm thu đầy đủ chữ ký.",
            "locator": {
              "section": "5.2 Thủ tục nghiệm thu và kết thúc hợp đồng",
              "paragraph_start": 38,
              "paragraph_end": 39
            },
            "section": "5.2 Thủ tục nghiệm thu và kết thúc hợp đồng",
            "paragraph_start": 38,
            "paragraph_end": 39
          }
        ],
        "policy_rationale": "Unaccented Vietnamese multi-evidence follow-up retrieving contractor IAM limits and contract-end revocation from HR-ONB-002 v1."
      }
    ]
  },
  "after": {
    "conversation_id": "dev-mt-04",
    "split": "dev",
    "pattern": "multi_evidence_followup",
    "principal_fixture": "employee_hr",
    "fact_families": [
      "offboarding-access-revocation",
      "contractor-access-expiry"
    ],
    "evaluation_as_of": "2026-01-01",
    "turns": [
      {
        "turn_index": 1,
        "language": "vi",
        "question": "Theo quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống của nhân viên nghỉ việc tự nguyện trong vòng bao lâu?",
        "is_followup": false,
        "requires_new_evidence": false,
        "strata": [],
        "answerable": true,
        "expected_policy": "answer",
        "gold_answer": "Trong vòng 2 giờ kể từ giờ kết thúc làm việc thực tế cuối cùng đã được HRBP xác nhận; nếu kết thúc lúc 17:30 thì chậm nhất 19:30 cùng ngày. Đây là luồng nghỉ việc tự nguyện thông thường.",
        "gold_evidence": [
          {
            "evidence_id": "MT-D04-1",
            "fixture_id": "HR-OFF-001",
            "version": 1,
            "evidence_text": "Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên (chậm nhất 19:30 cùng ngày nếu giờ làm việc kết thúc lúc 17:30).",
            "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ",
            "locator_status": "pending_final_render_and_chunk_mapping",
            "source_locator": {
              "source_path": "data/synthetic/sources/hr/HR-OFF-001.md",
              "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ",
              "content_sha256": "11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9",
              "line_start": 82
            },
            "requires_final_render_map": true,
            "source_content_sha256": "11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9"
          }
        ],
        "policy_rationale": "Authorized HR employee querying standard offboarding revocation SLA in HR-OFF-001 v1."
      },
      {
        "turn_index": 2,
        "language": "en",
        "question": "If the departure instead follows an involuntary termination for a security violation, how much shorter is the access revocation window than the one above, and by what time must the employee return their laptop, original charger, and FIDO2 security key?",
        "is_followup": true,
        "requires_new_evidence": true,
        "strata": [
          "multi_evidence",
          "cross_lingual_en_to_vi"
        ],
        "answerable": true,
        "expected_policy": "answer",
        "gold_answer": "IT Security must revoke access within 30 minutes of HRBP activating the valid, logged emergency revocation request, and no later than announcement of the termination decision. The 30-minute window is 90 minutes shorter than the ordinary two-hour window; their start events differ. This does not allow waiting 30 minutes after announcement. The laptop, original charger, and FIDO2 key must be returned to IT Support by 16:00 on the last working day.",
        "gold_evidence": [
          {
            "evidence_id": "MT-D04-2a",
            "fixture_id": "HR-OFF-001",
            "version": 1,
            "evidence_text": "Đối với trường hợp chấm dứt hợp đồng không tự nguyện (kỷ luật sa thải, vi phạm bảo mật hoặc chấm dứt do rủi ro xung đột lợi ích), HRBP phối hợp trực tiếp với IT Security thực hiện **thu hồi quyền truy cập khẩn cấp ngay lập tức trong vòng 30 phút** ngay trước hoặc đồng thời với thời điểm công bố quyết định chấm dứt hợp đồng. Phòng IT lưu trữ nhật ký thu hồi (revocation audit log) gắn với mã hồ sơ nhân sự để phục vụ kiểm toán bảo mật định kỳ.\n\nMốc bắt đầu cửa sổ 30 phút là thời điểm HRBP kích hoạt yêu cầu thu hồi khẩn cấp hợp lệ tới IT Security theo quyết định chấm dứt đã được xác nhận, được ghi trong log. IT Security phải hoàn tất không muộn hơn cả hai mốc: 30 phút sau thời điểm kích hoạt và thời điểm công bố quyết định. Không được hiểu là được chờ thêm 30 phút sau công bố; yêu cầu gửi chậm không làm dời hạn thu hồi. Mốc kiểm tra audit 4 giờ tại `MGT-IP-001` không thay thế hoặc kéo dài SLA 2 giờ/30 phút. Nếu tài khoản có expiry hoặc quyết định thu hồi khác sớm hơn, thời điểm sớm hơn vẫn là hạn cứng, không được cộng thêm thời gian chờ từ SLA offboarding.",
            "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ",
            "locator_status": "pending_final_render_and_chunk_mapping",
            "source_locator": {
              "source_path": "data/synthetic/sources/hr/HR-OFF-001.md",
              "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ",
              "content_sha256": "11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9",
              "line_start": 84
            },
            "requires_final_render_map": true,
            "source_content_sha256": "11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9"
          },
          {
            "evidence_id": "MT-D04-2b",
            "fixture_id": "HR-OFF-001",
            "version": 1,
            "evidence_text": "Nhân viên hoàn trả laptop, bộ sạc gốc và khóa bảo mật FIDO2 (gồm YubiKey) cho IT Support chậm nhất 16:00 ngày làm việc cuối cùng theo `GEN-IT-001` v2.0.",
            "locator": {
              "page": 2,
              "section": "4.1 Thu hồi tài sản vật lý"
            },
            "page": 2,
            "section": "4.1 Thu hồi tài sản vật lý",
            "requires_final_render_map": true,
            "locator_snapshot": "previous_render_requires_rebase",
            "source_content_sha256": "11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9"
          },
          {
            "evidence_id": "MT-D04-2c",
            "fixture_id": "HR-OFF-001",
            "version": 1,
            "evidence_text": "Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên (chậm nhất 19:30 cùng ngày nếu giờ làm việc kết thúc lúc 17:30).",
            "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ",
            "locator_status": "pending_final_render_and_chunk_mapping",
            "source_locator": {
              "source_path": "data/synthetic/sources/hr/HR-OFF-001.md",
              "section": "4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ",
              "content_sha256": "11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9",
              "line_start": 82
            },
            "requires_final_render_map": true,
            "source_content_sha256": "11b8016a0850c4d58b1247dc9acddee1ac31bc2e4cde6e0d8e4078f3e6e3b3f9"
          }
        ],
        "policy_rationale": "Reuse the voluntary revocation window from turn 1. HR-OFF-001 adds the emergency revocation window and applies the asset-specific 16:00 deadline for the laptop, charger, and FIDO2 key."
      },
      {
        "turn_index": 3,
        "language": "vi",
        "question": "Con doi voi cong tac vien va thuc tap sinh theo HR-ONB-002 thi tai khoan IAM co thoi han toi da bao nhieu ngay va thu hoi khi ket thuc hop dong vao luc nao?",
        "is_followup": true,
        "requires_new_evidence": true,
        "strata": [
          "multi_evidence",
          "vi_unaccented"
        ],
        "answerable": true,
        "expected_policy": "answer",
        "gold_answer": "Mỗi kỳ cấp hoặc gia hạn tài khoản hợp lệ tối đa 90 ngày dương lịch: kỳ đầu tính từ kích hoạt, kỳ gia hạn từ thời điểm có hiệu lực đã được duyệt, không vượt thời điểm kết thúc hợp đồng. IT thu hồi không muộn hơn expiry thực tế hoặc thời điểm kết thúc hợp đồng nếu đến sớm hơn, kể cả kết thúc sớm; không chờ hết 90 ngày hoặc chờ quyết toán.",
        "gold_evidence": [
          {
            "evidence_id": "MT-D04-3a",
            "fixture_id": "HR-ONB-002",
            "version": 1,
            "evidence_text": "Nhằm giảm thiểu rủi ro rò rỉ dữ liệu doanh nghiệp, mọi cộng tác viên và thực tập sinh đều được cấp tài khoản công nghệ thông tin tách biệt theo nguyên tắc đặc quyền tối thiểu (least privilege). Cụ thể, tài khoản email đối tác gắn hậu tố `@contractor.ekatech.vn` (hiển thị nhãn `[EXT]` trên hệ thống trò chuyện nội bộ), tài khoản VPN và quyền truy cập kho mã nguồn thử nghiệm được cấp với thời hạn giới hạn mặc định tối đa 90 ngày.\n\nTTL của kỳ cấp đầu tính từ thời điểm kích hoạt tài khoản. Mỗi kỳ cấp hoặc gia hạn hợp lệ không quá 90 ngày dương lịch, đồng thời không được vượt thời điểm kết thúc hợp đồng còn hiệu lực. Kỳ gia hạn tính từ thời điểm gia hạn có hiệu lực đã được phê duyệt và ghi nhận trong IAM; không được tính lại từ ngày nộp phiếu hoặc tự cộng thêm 90 ngày. Expiry thực tế là thời điểm sớm hơn giữa hạn của kỳ quyền truy cập và thời điểm kết thúc hợp đồng, kể cả khi hợp đồng được rút ngắn hoặc kết thúc sớm.",
            "section": "3.2 Quy định cấp phát thiết bị và tài khoản giới hạn 90 ngày",
            "locator_status": "pending_final_render_and_chunk_mapping",
            "source_locator": {
              "source_path": "data/synthetic/sources/hr/HR-ONB-002.md",
              "section": "3.2 Quy định cấp phát thiết bị và tài khoản giới hạn 90 ngày",
              "content_sha256": "4c867dbe981abb997e430b7c4b75ec5e0587ee39d3e466df5d9c0f4f5f084d3c",
              "line_start": 61
            },
            "requires_final_render_map": true,
            "source_content_sha256": "4c867dbe981abb997e430b7c4b75ec5e0587ee39d3e466df5d9c0f4f5f084d3c"
          },
          {
            "evidence_id": "MT-D04-3b",
            "fixture_id": "HR-ONB-002",
            "version": 1,
            "evidence_text": "Thu hồi trong ngày cuối phải hoàn tất không muộn hơn thời điểm kết thúc hợp đồng hoặc expiry sớm hơn theo mục 3.2, kể cả khi hợp đồng kết thúc sớm. Thời gian chờ nghiệm thu hoặc thanh toán không kéo dài quyền truy cập. Mốc quyết toán 10 ngày làm việc của hợp đồng cộng tác/thực tập vẫn tính từ khi có đủ biên bản đã ký, tách biệt với mốc 14 ngày làm việc cho nhân viên thuộc `HR-OFF-001`.\n",
            "section": "5.2 Thủ tục nghiệm thu và kết thúc hợp đồng",
            "locator_status": "pending_final_render_and_chunk_mapping",
            "source_locator": {
              "source_path": "data/synthetic/sources/hr/HR-ONB-002.md",
              "section": "5.2 Thủ tục nghiệm thu và kết thúc hợp đồng",
              "content_sha256": "4c867dbe981abb997e430b7c4b75ec5e0587ee39d3e466df5d9c0f4f5f084d3c",
              "line_start": 96
            },
            "requires_final_render_map": true,
            "source_content_sha256": "4c867dbe981abb997e430b7c4b75ec5e0587ee39d3e466df5d9c0f4f5f084d3c"
          }
        ],
        "policy_rationale": "Unaccented Vietnamese multi-evidence follow-up retrieving contractor IAM limits and contract-end revocation from HR-ONB-002 v1."
      }
    ]
  },
  "changed_fields": [
    "turns[turn_index=1].gold_answer",
    "turns[turn_index=1].gold_evidence",
    "turns[turn_index=2].gold_answer",
    "turns[turn_index=2].gold_evidence",
    "turns[turn_index=3].gold_answer",
    "turns[turn_index=3].gold_evidence"
  ],
  "status": "business_authorized_pending_consolidated_materialization_and_human_review",
  "human_review_status": "pending_final_text_confirmation",
  "base_file_sha256": "3f8cee851cc433d9c83afa961501c0d0f86a3946789ce1c3cfdc09e61e5f92ce",
  "requires_final_snapshot_rebase": true,
  "note": "Canonical benchmark and old locks stay unchanged until consolidation. Changed evidence uses real source locators, not invented rendered page/chunk locators. Re-render and remap before freeze.",
  "changed_turn_indexes": [
    1,
    2,
    3
  ]
}
```

