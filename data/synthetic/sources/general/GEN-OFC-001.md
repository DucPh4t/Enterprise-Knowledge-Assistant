---
fixture_id: GEN-OFC-001
title: "Nội quy văn phòng, đặt phòng họp và thẻ ra vào"
language: vi
group_slugs: ["all"]
version: 1
effective_from: "2026-01-01"
target_format: txt
fixture_kind: standard
length_exception_reason: null
---

# Nội quy văn phòng, đặt phòng họp và thẻ ra vào

Mã tài liệu: `GEN-OFC-001` | Phiên bản: `1.0` | Hiệu lực: `01/01/2026` | Đơn vị ban hành: Phòng Hành chính & Cơ sở Vật chất (Workplace Ops) | Phạm vi: Toàn thể nhân sự, cộng tác viên và khách tại trụ sở TP.HCM và chi nhánh Hà Nội.

## 1. Giờ hoạt động văn phòng và khu vực hạn chế

### 1.1 Giờ vận hành chuẩn và đăng ký ngoài giờ

Văn phòng EKA Tech mở cửa từ 07:30 đến 20:00 (Thứ Hai – Thứ Sáu). Nhân sự cần làm việc sau 20:00 hoặc cuối tuần phải gửi biểu mẫu `OFC-AFTERHOURS` trên `EKA-Office` trước ít nhất 04 giờ để kích hoạt quyền cửa và điều hòa cục bộ. Phòng máy chủ (`Server Room — B01`), tủ mạng tầng và kho hồ sơ nhân sự là khu vực hạn chế, chỉ mở quyền thẻ cho nhân sự được Trưởng bộ phận IT hoặc HR phê duyệt.

## 2. Quy định sử dụng thẻ ra vào (Thẻ từ RFID)

### 2.1 Nghĩa vụ đeo thẻ và nguyên tắc an ninh cửa

Mỗi nhân sự được cấp 01 thẻ từ RFID in ảnh, họ tên và mã nhân viên (`NV-EKA-XXXX`) vào ngày nhận việc.

- Nhân sự bắt buộc đeo thẻ ở vị trí dễ nhìn thấy suốt thời gian làm việc tại văn phòng.
- Tự quẹt thẻ cá nhân mỗi lần qua cửa kiểm soát; nghiêm cấm đi nối đuôi (Tailgating), mượn thẻ, cho mượn thẻ hoặc chấm công hộ. Gian lận thẻ là vi phạm kỷ luật nghiêm trọng theo `GEN-HBK-001`.

### 2.2 Quên thẻ, hỏng thẻ và phí cấp lại thẻ mất

1. **Quên thẻ**: Xuất trình CCCD hoặc định danh `EKA-HR` tại Lễ tân để mượn thẻ tạm (`TEMP-ACCESS`) và trả trong cùng ngày (không trả trong 24 giờ sẽ bị khóa thẻ và ghi nhận nhắc nhở).
2. **Hỏng thẻ kỹ thuật**: Phòng Hành chính kiểm tra và đổi miễn phí trong 01 ngày làm việc.
3. **Mất thẻ**: Báo ngay Lễ tân hoặc gửi phiếu trên `EKA-Office` trong vòng **02 giờ** để vô hiệu hóa thẻ cũ. Lần mất đầu tiên được cấp lại miễn phí; từ **lần mất thứ 02 trở đi**, nhân sự đóng phí cấp lại là **150.000 VND/lần** (khấu trừ vào kỳ lương gần nhất).

## 3. Quy trình đón tiếp khách đến thăm

### 3.1 Đăng ký trước 24 giờ và bảo lãnh khách

- Nhân viên mời khách (Host) đăng ký thông tin khách trên cổng `EKA-Visitor` **trước tối thiểu 24 giờ** (họ tên, đơn vị, mục đích, khung giờ, phòng họp). Ứng viên phỏng vấn do Bộ phận Tuyển dụng đăng ký tập trung.
- Khi đến Lễ tân, khách xuất trình CCCD/Hộ chiếu, ký thỏa thuận bảo mật điện tử (`Visitor NDA`) và đeo thẻ `VISITOR` suốt thời gian lưu lại.
- Nhân viên mời khách trực tiếp đón khách tại Lễ tân, đi kèm trong toàn bộ quá trình di chuyển tại văn phòng và tiễn khách trả thẻ khi kết thúc. Khách chỉ kết nối Wi-Fi cô lập `EKA-Guest`, tuyệt đối không tự di chuyển vào khu làm việc khối Kỹ thuật khi không có người bảo lãnh.

## 4. Quy định đặt và sử dụng phòng họp

### 4.1 Quy tắc đặt phòng và tự động hủy sau 15 phút

Toàn bộ phòng họp (14 phòng tại TP.HCM, sức chứa 04–30 người; 08 phòng tại Hà Nội, sức chứa 04–20 người) được quản lý qua `Google Calendar` đồng bộ màn hình cảm ứng `EKA-Room` trước cửa phòng.

- Chọn đúng quy mô phòng theo số người thực tế (phòng nhỏ 02–04 người, phòng vừa 06–10 người, phòng lớn 12–30 người).
- **Quy tắc Check-in và tự động giải phóng phòng**: Người đặt phòng hoặc thành viên tham dự bắt buộc bấm **Check-in** trên màn hình `EKA-Room` trong vòng **15 phút** kể từ giờ bắt đầu cuộc họp. Sau **15 phút** không check-in, hệ thống tự động hủy lịch và giải phóng phòng họp cho nhóm khác sử dụng ngay lập tức.
- **Giới hạn đặt phòng lớn**: Phòng họp trên 12 người (`Saigon Hall`, `Hanoi Summit`) chỉ được đặt tối đa **03 giờ liên tục** mỗi phiên; hội thảo nửa ngày hoặc cả ngày cần duyệt trước 03 ngày làm việc qua `EKA-Office`. Không đặt lịch lặp (Recurring) quá 60 ngày dương lịch.
- Trước khi rời phòng, thu dọn ly nước, xếp ghế gọn, xóa bảng trắng (trừ khi ghi `DO NOT ERASE` tối đa 24 giờ), không mang đồ ăn nặng mùi và không rút cáp thiết bị hội nghị cố định.

## 5. Quy định giữ xe, vệ sinh chung và Pantry

### 5.1 Gửi xe tầng hầm và trợ cấp phí gửi xe

Nhân sự gửi xe tại tầng hầm B1–B2 theo thẻ xe đăng ký biển số trên `EKA-Office`, tuân thủ tốc độ tối đa 10 km/h và không để laptop công ty trong cốp xe.

- Công ty chi trả **trợ cấp phí gửi xe máy cố định 200.000 VND/tháng** cho toàn thể nhân sự toàn thời gian (gộp vào kỳ lương hằng tháng, áp dụng cho cả nhân sự đi xe máy lẫn phương tiện công cộng).
- Cấp Giám đốc khối (VP) trở lên gửi ô tô được hỗ trợ 50% phí tháng theo hóa đơn tòa nhà, tối đa 1.200.000 VND/tháng; các cấp khác tự thanh toán phí ô tô.

### 5.2 Quy tắc Clean Desk và khu vực Pantry

Cuối ngày làm việc, cất tài liệu mật vào tủ khóa, không dán mật khẩu lên màn hình và phân loại rác đúng quy định. Ăn trưa tại khu Pantry chung, không mang đồ ăn nặng mùi vào khu bàn làm việc. Đồ ăn cất tủ lạnh bắt buộc dán nhãn tên và ngày; Phòng Hành chính tổng vệ sinh tủ lạnh và loại bỏ đồ không nhãn hoặc quá hạn vào 17:30 mỗi Thứ Sáu.

## 6. An toàn Phòng cháy Chữa cháy (PCCC) và sơ tán khẩn cấp

### 6.1 Các quy định phòng ngừa cháy nổ bắt buộc

- **Cấm hút thuốc tuyệt đối**: Cấm hút thuốc lá truyền thống và thuốc lá điện tử (vape/pod) trong toàn bộ văn phòng, hành lang, nhà vệ sinh và cầu thang bộ; chỉ hút tại khu quy định ngoài trời tầng trệt.
- **Cấm thiết bị gia nhiệt cá nhân**: Không dùng ấm siêu tốc cá nhân, bếp điện mini, lò nướng, đèn sưởi tại bàn làm việc; nghiêm cấm câu nối ổ điện quá tải (Daisy-chaining) hoặc sạc pin xe điện trong văn phòng.
- **Thông thoáng lối thoát hiểm**: Không đặt thùng hàng, vali hay ghế chắn cửa thoát hiểm, hộp vòi chữa cháy và bình cứu hỏa.

### 6.2 Diễn tập PCCC và quy trình thoát nạn

Công ty tổ chức **diễn tập PCCC và thoát nạn định kỳ 02 lần/năm** (quý II và quý IV); toàn thể nhân sự tại văn phòng bắt buộc tham gia theo điều phối của Floor Warden (áo phản quang cam). Khi có báo cháy: giữ bình tĩnh, dừng công việc ngay, di chuyển theo biển `EXIT` xuống cầu thang bộ gần nhất (**tuyệt đối không dùng thang máy**), tập trung tại `Assembly Point A` sân trước tòa nhà để điểm danh theo `EKA-Time` và chỉ quay lại khi có lệnh an toàn chính thức.
