---
fixture_id: GEN-IT-001
title: "Hướng dẫn hỗ trợ IT nội bộ và cấp phát laptop (Phiên bản 1.0)"
language: vi
group_slugs: ["all"]
version: 1
effective_from: "2025-01-01"
target_format: txt
fixture_kind: standard
length_exception_reason: null
---

# Hướng dẫn hỗ trợ IT nội bộ và cấp phát laptop — Phiên bản 1.0

Mã tài liệu: `GEN-IT-001` | Phiên bản: `1.0` | Hiệu lực: `01/01/2025` | Đơn vị ban hành: Phòng IT Nội bộ (IT Helpdesk) | Phạm vi: Toàn thể nhân sự EKA Tech.

## 1. Mục đích và kênh tiếp nhận hỗ trợ IT

### 1.1 Mục đích và kênh gửi ticket

Tài liệu quy định chuẩn cấp phát và chu kỳ đổi mới laptop, cam kết mức dịch vụ hỗ trợ kỹ thuật (SLA), tiêu chuẩn mật khẩu và bảo quản thiết bị IT tại EKA Tech trong năm 2025.

Mọi yêu cầu kỹ thuật phải tạo ticket trên Cổng Dịch vụ IT (`helpdesk.ekatech.example.com`) để cấp mã `IT-2025-XXXXX`. Trường hợp khẩn cấp không vào được mạng, liên hệ nội bộ `ext. 4100`, email `it-support@ekatech.example.com` hoặc quầy IT Helpdesk (Tầng 5 TP.HCM / Tầng 8 Hà Nội) trong giờ hành chính 08:30–17:30 (Thứ Hai – Thứ Sáu).

## 2. Cấp phát và chu kỳ đổi mới laptop 04 năm

### 2.1 Cấu hình laptop tiêu chuẩn

Mỗi nhân sự toàn thời gian nhận 01 laptop, sạc chính hãng và chuột không dây vào ngày nhận việc:

- **Nhóm Văn phòng & Kinh doanh**: Laptop Windows 14 inch Intel Core i5 / RAM 16 GB / SSD 512 GB hoặc MacBook Air RAM 16 GB / SSD 512 GB.
- **Nhóm Kỹ thuật, Dữ liệu & Thiết kế**: MacBook Pro 14 inch (chip M Pro, RAM 16–32 GB, SSD 512 GB–1 TB) hoặc máy trạm Linux/Windows RAM 32 GB / SSD 1 TB, kèm 01 màn hình rời 27 inch QHD tại văn phòng.

### 2.2 Chu kỳ đổi mới thiết bị — 04 năm (48 tháng)

Theo phiên bản 1.0, chu kỳ đổi mới máy tính xách tay tiêu chuẩn tại EKA Tech là **04 năm (48 tháng)** tính từ ngày mua mới trên hệ thống `EKA-Asset`.

- Khi thiết bị đủ 48 tháng sử dụng, Phòng IT lập lịch đổi máy mới trong vòng 30 ngày. Thay thế sớm dưới 48 tháng chỉ xét khi hỏng phần cứng nghiêm trọng có chi phí sửa trên 50% giá trị còn lại kèm thẩm định của Trưởng nhóm IT Helpdesk.
- Đến hạn 04 năm, nhân viên có thể mua lại máy cũ với giá thanh lý 15% nguyên giá ban đầu sau khi Phòng IT xóa sạch dữ liệu và gỡ MDM.
- Khi máy chính đi bảo hành, nhân viên được mượn máy dự phòng (Loaner Laptop) tối đa **14 ngày dương lịch** và hoàn trả trong 01 ngày làm việc sau khi nhận lại máy chính.

## 3. Phân loại sự cố và cam kết mức dịch vụ (SLA)

### 3.1 Mức độ ưu tiên và SLA phiên bản 1.0

Thời gian SLA tính trong giờ hành chính 08:30–17:30 từ Thứ Hai đến Thứ Sáu (sự cố P1 diện rộng được hỗ trợ mở rộng đến 21:00):

- **P1 — Nghiêm trọng (Critical)**: Ngừng mạng văn phòng, gián đoạn email/SSO toàn công ty, sự cố bảo mật khẩn cấp (nghi nhiễm mã độc, mất máy chứa dữ liệu mật) hoặc lỗi làm nhóm trên 10 người ngừng việc.
  - Thời gian phản hồi cam kết (Response SLA): Trong vòng **02 giờ** (120 phút).
  - Thời gian xử lý mục tiêu: Trong vòng **08 giờ làm việc**.
- **P2 — Cao (High)**: Laptop không khởi động được, lỗi VPN không truy cập được hệ thống, hỏng thiết bị phòng họp khách hàng.
  - Thời gian phản hồi: **04 giờ làm việc**; xử lý mục tiêu: **16 giờ làm việc** (02 ngày làm việc).
- **P3 — Trung bình (Medium)**: Cài phần mềm chuẩn, cấp quyền kho tài liệu, lỗi máy in cục bộ.
  - Thời gian phản hồi: **01 ngày làm việc**; xử lý mục tiêu: **03 ngày làm việc**.
- **P4 — Thấp (Low)**: Tư vấn thiết bị, đặt phụ kiện dự phòng, cập nhật nhóm email.
  - Thời gian phản hồi: **03 ngày làm việc**; xử lý mục tiêu: **05 ngày làm việc**.

### 3.2 Ví dụ áp dụng SLA

Lúc 09:00 Thứ Tư, Wi-Fi tầng 5 TP.HCM ngừng hoạt động làm 45 nhân sự mất kết nối. Ticket được xếp mức P1. Theo phiên bản 1.0, kỹ sư IT phải phản hồi tiếp nhận và bắt đầu xử lý chậm nhất 11:00 cùng ngày (trong vòng 02 giờ) và đặt mục tiêu khôi phục hoàn toàn trong 08 giờ làm việc.

## 4. Tiêu chuẩn mật khẩu và bảo mật thiết bị

### 4.1 Quy định mật khẩu tài khoản `EKA-SSO`

- Độ dài mật khẩu tối thiểu là **10 ký tự**, bắt buộc kết hợp đủ 04 nhóm: chữ hoa (`A-Z`), chữ thường (`a-z`), chữ số (`0-9`) và ký tự đặc biệt (`!@#$%^&*`).
- Không sử dụng tên đăng nhập, ngày sinh hoặc chuỗi phổ biến.
- **Đổi mật khẩu định kỳ**: Bắt buộc thay đổi mật khẩu `EKA-SSO` mỗi **90 ngày** một lần; không tái sử dụng 05 mật khẩu gần nhất.
- **Xác thực đa yếu tố (MFA)**: Bắt buộc cho tài khoản quản trị hạ tầng (IT Admin, DevOps, DBA) và tài chính; khuyến nghị mạnh mẽ nhưng chưa bắt buộc đại trà cho toàn bộ nhân viên văn phòng ở phiên bản 1.0.

### 4.2 Cấu hình bảo mật đầu cuối và xử lý mất thiết bị

1. Bắt buộc bật mã hóa ổ cứng toàn phần (FileVault trên macOS hoặc BitLocker trên Windows), tác nhân quản lý thiết bị MDM và phần mềm chống mã độc EDR; tự động khóa màn hình (Screen Lock) sau tối đa **10 phút** không tương tác. Nghiêm cấm tự ý gỡ bỏ phần mềm bảo mật, tắt tường lửa hoặc cài đặt phần mềm không có bản quyền.
2. Khi mất cắp hoặc thất lạc laptop, nhân viên phải báo ngay cho Phòng IT và `security@ekatech.example.com` trong vòng **02 giờ** để kỹ sư khóa máy và xóa dữ liệu từ xa (Remote Wipe) qua MDM, đồng thời trình báo cơ quan công an địa phương và nộp biên bản trong vòng 24 giờ.
3. Hư hỏng nặng do lỗi chủ quan nghiêm trọng lặp lại hoặc mất máy không có biên bản trình báo hợp lệ phải bồi thường tối đa 30% giá trị còn lại (khấu hao tuyến tính 48 tháng). Khi nghỉ việc, bàn giao nguyên vẹn laptop, sạc, phụ kiện và thoát tài khoản iCloud/Find My trước 16:00 ngày làm việc cuối cùng.

## 5. Quản lý bản quyền phần mềm và sử dụng thiết bị cá nhân (BYOD)

### 5.1 Quy trình phê duyệt và cài đặt phần mềm mới

Nhân sự chỉ được phép cài đặt các phần mềm nằm trong danh mục đã kiểm định an toàn (`EKA-Approved Software Catalog`) có sẵn trên kho ứng dụng nội bộ `Self-Service`. Nếu công việc phát sinh nhu cầu sử dụng phần mềm trả phí mới hoặc công cụ nguồn mở chưa nằm trong danh mục chuẩn, nhân sự tạo ticket mức P3 trên Cổng Dịch vụ IT nêu rõ mục đích sử dụng, chi phí bản quyền dự kiến và xác nhận của Quản lý trực tiếp. Phòng IT và Bộ phận An ninh thông tin đánh giá rủi ro bảo mật và phản hồi phê duyệt trong vòng 05 ngày làm việc. Mọi giấy phép phần mềm (như JetBrains, Figma, Adobe Creative Cloud) sẽ tự động thu hồi nếu không có hoạt động đăng nhập trong 60 ngày liên tiếp nhằm tối ưu chi phí bản quyền.

### 5.2 Quy định truy cập từ thiết bị cá nhân (BYOD)

Trong phiên bản 1.0, EKA Tech cho phép nhân viên cài đặt ứng dụng email công ty và Slack trên điện thoại thông minh cá nhân với điều kiện thiết bị bật mật khẩu mở khóa màn hình (tối thiểu 6 chữ số hoặc sinh trắc học), hệ điều hành còn trong thời hạn hỗ trợ vá lỗi bảo mật và không bẻ khóa hệ thống (Root/Jailbreak). Tuyệt đối không sử dụng máy tính cá nhân không do công ty cấp phát để sao chép mã nguồn, truy cập cơ sở dữ liệu sản xuất hoặc tải về tài liệu nội bộ mang nhãn `CONFIDENTIAL`.
