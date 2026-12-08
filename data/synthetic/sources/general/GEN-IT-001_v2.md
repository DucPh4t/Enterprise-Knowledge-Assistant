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
