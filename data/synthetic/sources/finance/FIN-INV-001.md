---
fixture_id: FIN-INV-001
title: "Quy trình xuất hóa đơn điện tử và đối soát công nợ khách hàng"
language: vi
group_slugs: ["finance"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Quy trình xuất hóa đơn điện tử và đối soát công nợ khách hàng

**Mã tài liệu:** FIN-INV-001  
**Phiên bản:** 1.0  
**Ngày hiệu lực:** 01/01/2026  
**Đơn vị ban hành:** Phòng Tài chính – Kế toán (Bộ phận Công nợ Phải thu – AR), EKA Tech  
**Phạm vi truy cập:** Nội bộ nhóm Tài chính (`finance`)

## 1. Mục đích, phạm vi và cơ sở áp dụng

### 1.1 Mục đích ban hành
Quy trình này chuẩn hóa nghiệp vụ lập và phát hành hóa đơn giá trị gia tăng (GTGT) điện tử, quản lý điều khoản thanh toán chuẩn Net-30, nhắc nợ tự động, tính phạt chậm thanh toán và đối soát công nợ khách hàng tại Công ty Cổ phần Công nghệ EKA Tech (**EKA Tech**). Mục tiêu nhằm ghi nhận doanh thu đúng kỳ kế toán, rút ngắn chu kỳ thu hồi tiền (DSO) và ngăn ngừa rủi ro nợ xấu phát sinh.

### 1.2 Phạm vi áp dụng
Quy định áp dụng bắt buộc cho Bộ phận Kế toán Công nợ Phải thu (AR), Kế toán thuế, Đội ngũ Kinh doanh (AE/AM), Bộ phận Triển khai và Pháp chế trong toàn bộ giao dịch cung cấp bản quyền phần mềm, dịch vụ đám mây, tư vấn kỹ thuật và bảo trì cho khách hàng trong nước và quốc tế. Hoạt động phát hành hóa đơn tuân thủ quy định về hóa đơn điện tử có mã cơ quan thuế và Chuẩn mực Kế toán Việt Nam (VAS 14).

## 2. Quy trình lập và phát hành hóa đơn điện tử

### 2.1 Điều kiện kích hoạt xuất hóa đơn
Kế toán AR chỉ khởi tạo hóa đơn điện tử khi nhận đủ bộ hồ sơ hợp lệ đồng bộ từ hệ thống CRM sang ERP, bao gồm: Hợp đồng khung (MSA) hoặc Đơn đặt hàng (PO) đã ký hợp lệ; Biên bản nghiệm thu bàn giao (UAT Sign-off) đối với dự án theo mốc hoặc Báo cáo sử dụng định kỳ đối với hợp đồng SaaS; và thông tin pháp nhân xuất hóa đơn đã xác thực (tên công ty, mã số thuế đang hoạt động, địa chỉ đăng ký thuế và email nhận hóa đơn).

### 2.2 Kiểm tra, ký số và xử lý sai sót hóa đơn
Trong vòng 02 ngày làm việc từ khi nhận đủ hồ sơ, Kế toán AR lập hóa đơn nháp kiểm tra đơn giá và thuế suất GTGT (0% cho xuất khẩu đủ điều kiện, không chịu thuế cho phần mềm ưu đãi hoặc 8%–10% cho dịch vụ vận hành, tư vấn). Kế toán thuế rà soát, ký số doanh nghiệp (HSM) và gửi cổng cơ quan thuế cấp mã xác thực trong ngày, sau đó tự động gửi tệp PDF và XML tới khách hàng đồng thời ghi nhận công nợ trên tài khoản 131.

Nếu phát hiện sai sót sau khi phát hành: trường hợp chỉ sai tên hoặc địa chỉ nhưng đúng mã số thuế và số tiền, lập thông báo sai sót (Mẫu 04/SS-HĐĐT) gửi cơ quan thuế; trường hợp sai mã số thuế, số tiền hoặc thuế suất, hai bên lập Biên bản thỏa thuận và EKA Tech phát hành hóa đơn điều chỉnh hoặc thay thế trong vòng 03 ngày làm việc.

## 3. Kỳ thanh toán chuẩn Net-30 và quy trình nhắc nợ tự động

### 3.1 Điều khoản thanh toán chuẩn Net-30
Toàn bộ hóa đơn thương mại do EKA Tech phát hành áp dụng **kỳ thanh toán chuẩn Net-30**, yêu cầu khách hàng thanh toán đủ 100% giá trị hóa đơn trong vòng **30 ngày lịch** kể từ ngày phát hành hóa đơn điện tử hợp lệ. Ngày đến hạn được ghi rõ trên tiêu đề hóa đơn và theo dõi tự động trên hệ thống ERP. Đối với hợp đồng trên 2.000.000.000 VND hoặc khách hàng mới thành lập dưới 12 tháng, Phòng Tài chính có quyền yêu cầu đặt cọc 30%–50%. Mọi đề nghị kéo dài kỳ thanh toán sang Net-45 hoặc Net-60 phải được Giám đốc Tài chính (CFO) phê duyệt trước bằng văn bản.

### 3.2 Lộ trình nhắc nợ tự động ngày +7, +15, +30 và bảng leo thang
Hệ thống ERP gửi email nhắc lịch thân thiện trước 05 ngày đến hạn, sau đó tự động kích hoạt quy trình **nhắc nợ tự động vào các mốc ngày +7, +15 và +30** sau ngày đến hạn nếu chưa ghi nhận khoản thanh toán khớp số hóa đơn:

| Mốc so với ngày đến hạn | Hành động hệ thống & Phụ trách | Kênh thông báo & Người nhận | Biện pháp kiểm soát thương mại |
|---|---|---|---|
| Ngày -5 (Trước hạn 5 ngày) | Nhắc lịch tự động trên ERP | Email tới Kế toán khách hàng | Gửi lại PDF/XML hóa đơn và số tài khoản |
| Ngày +7 (Quá hạn 7 ngày) | Nhắc nợ tự động đợt 1 (AR) | Email tự động tới Kế toán khách hàng | Đề nghị xác nhận lịch chuyển khoản |
| Ngày +15 (Quá hạn 15 ngày) | Nhắc nợ tự động đợt 2 (AR + AM) | Email tự động CC Account Manager & Trưởng phòng Kinh doanh | AM liên hệ điện thoại trực tiếp làm rõ vướng mắc |
| Ngày +30 (Quá hạn 30 ngày) | Nhắc nợ tự động đợt 3 & Thư cảnh báo | Công văn điện tử tới CFO khách hàng | Tạm dừng cấp thêm tài khoản/mở rộng dịch vụ |
| Sau ngày +45 (Quá hạn > 45 ngày) | Kích hoạt phạt chậm trả & Chuyển Pháp chế | Bảng tính lãi phạt và thư yêu cầu thanh toán | Tính phạt 0,05%/ngày; xem xét tạm ngừng dịch vụ |

### 3.3 Chính sách phạt chậm thanh toán 0,05%/ngày sau 45 ngày
Nhằm bảo đảm kỷ luật dòng tiền, EKA Tech áp dụng phạt chậm thanh toán 0,05%/ngày (tương đương 18,25%/năm) tính trên số dư quá hạn chưa thanh toán đối với các hóa đơn quá hạn sau 45 ngày kể từ ngày đến hạn (tính từ ngày quá hạn thứ 46 đến ngày tiền thực tế ghi có tại tài khoản EKA Tech). Kế toán trưởng phát hành bảng kê tiền phạt vào cuối mỗi tháng. Việc miễn hoặc giảm tiền phạt chậm thanh toán vì lý do khách quan chỉ có hiệu lực khi có văn bản phê duyệt của CFO.

## 4. Gạch nợ, đối soát công nợ và trích lập dự phòng

### 4.1 Hạch toán thu tiền và đối soát cuối tháng
Vào 10 giờ và 16 giờ mỗi ngày làm việc, Kế toán AR tải sao kê ngân hàng VND và USD để gạch nợ theo đúng số hóa đơn. Khoản tiền thiếu nội dung tham chiếu được tạm treo trên tài khoản Tiền chưa định danh (Unapplied Cash) và xác minh trong vòng 02 ngày làm việc.

Chậm nhất ngày làm việc thứ 03 của tháng kế tiếp, Kế toán AR gửi Thư xác nhận đối soát công nợ (Statement of Account) cho toàn bộ khách hàng còn số dư và lập Báo cáo Tuổi nợ (AR Aging Report) phân theo nhóm Trong hạn, Quá hạn 1–30 ngày, 31–60 ngày, 61–90 ngày và trên 90 ngày trình CFO và Giám đốc Kinh doanh.

### 4.2 Trích lập dự phòng nợ xấu và lưu trữ chứng từ
Cuối mỗi quý, Phòng Tài chính trích lập dự phòng nợ phải thu khó đòi theo quy định: 30% cho nợ quá hạn từ 06 tháng đến dưới 01 năm, 50% từ 01 đến dưới 02 năm, 70% từ 02 đến dưới 03 năm và 100% cho nợ quá hạn từ 03 năm trở lên. Mọi biện pháp tạm ngừng dịch vụ với khách hàng quá hạn trên 45 ngày phải được Phòng Pháp chế rà soát điều khoản báo trước trong hợp đồng. Toàn bộ hóa đơn XML/PDF, nhật ký nhắc nợ ngày +7/+15/+30 và biên bản đối soát được lưu trữ tối thiểu 10 năm theo chính sách kế toán EKA Tech.
