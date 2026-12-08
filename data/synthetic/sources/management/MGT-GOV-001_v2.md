---
fixture_id: MGT-GOV-001
title: "Ma trận phân quyền phê duyệt và quản trị rủi ro điều hành"
language: vi
group_slugs: ["management"]
version: 2
effective_from: "2026-01-01"
target_format: docx
fixture_kind: standard
length_exception_reason: null
---

# Ma trận phân quyền phê duyệt và quản trị rủi ro điều hành

**Mã tài liệu:** `MGT-GOV-001` | **Phiên bản:** 2.0 | **Ngày hiệu lực:** 01/01/2026 | **Thay thế:** Phiên bản 1.0 (01/01/2025) | **Đơn vị ban hành:** Ban Điều hành & Ủy ban Rủi ro | **Nhóm quyền:** `management`

## 1. Bối cảnh cập nhật và định hướng kiểm soát năm 2026

Phiên bản 2.0 thay thế hoàn toàn Phiên bản 1.0 kể từ ngày 01/01/2026 nhằm đồng bộ hóa cơ chế kiểm soát nội bộ với chiến lược giai đoạn 2026–2028 của EKA Tech, bao gồm thương mại hóa trụ cột Nền tảng AI, mở rộng thị trường châu Á — Thái Bình Dương (APAC) và đạt chứng nhận bảo mật quốc tế. Khung phân quyền mới nới rộng tính chủ động cho giao dịch trung bình nhưng siết chặt thẩm định pháp lý đối với hợp đồng đối tác giá trị lớn hoặc cam kết dài hạn.

### 1.1 Điểm sửa đổi trọng tâm so với Phiên bản 1.0

1. **Nâng ngưỡng và bắt buộc đồng phê duyệt CEO + Legal:** Hợp đồng đối tác có tổng giá trị trên 500 triệu VND hoặc kỳ hạn trên 24 tháng bắt buộc có đồng phê duyệt của Tổng Giám đốc và Bộ phận Pháp chế (CEO + Legal), thay thế ngưỡng 300 triệu VND chỉ yêu cầu CEO của năm 2025.
2. **Ủy ban Rủi ro họp định kỳ hàng tháng:** Chuyển nhịp rà soát rủi ro điều hành từ hàng quý sang họp Ủy ban Rủi ro (Executive Risk Committee) định kỳ mỗi tháng nhằm bám sát rủi ro AI, bảo mật dữ liệu và mở rộng APAC.
3. **Thẩm định bảo mật bắt buộc với nhà cung cấp xử lý dữ liệu:** Mọi hợp đồng nhà cung cấp tiếp cận dữ liệu nội bộ hoặc dữ liệu khách hàng đều phải qua bước đánh giá của CISO cùng Pháp chế không phụ thuộc giá trị hợp đồng.

## 2. Ma trận phân quyền phê duyệt điều hành (Phiên bản 2026)

Ngưỡng giá trị được tính theo Tổng giá trị hợp đồng (Total Contract Value — TCV) trước thuế GTGT trong toàn bộ kỳ hạn cam kết. Hệ thống ERP tự động cộng dồn giao dịch theo từng đối tác trong 12 tháng để ngăn chặn hành vi chia nhỏ đơn hàng. Khi tiêu chí giá trị và tiêu chí kỳ hạn dẫn tới hai cấp phê duyệt khác nhau, luôn áp dụng cấp kiểm soát cao hơn. Phê duyệt quản trị theo ma trận này phải được đáp ứng đồng thời với quy trình mua sắm (`FIN-PRC-001`, `FIN-PRC-002`) và kiểm soát thanh toán (`FIN-AUD-001`); phê duyệt ở một quy trình không mặc nhiên thay thế quy trình còn lại.

| Nhóm quyết định | Điều kiện / Ngưỡng áp dụng | Cấp đề xuất | Cấp thẩm định | Cấp phê duyệt cuối |
| :--- | :--- | :--- | :--- | :--- |
| Tuyển dụng mới trong định biên | Chuyên viên đến Quản lý cấp trung | Trưởng bộ phận | Nhân sự (HR) | VP phụ trách khối + Giám đốc Nhân sự (VP + HR) |
| Tuyển dụng ngoài định biên hoặc cấp lãnh đạo | Ngoài kế hoạch năm hoặc cấp Director trở lên | VP phụ trách khối | HR & CFO | Tổng Giám đốc (CEO) |
| Hợp đồng đối tác / nhà cung cấp cấp 1 | Giá trị <= 200 triệu VND và kỳ hạn <= 12 tháng | Trưởng bộ phận | Mua sắm | VP phụ trách khối |
| Hợp đồng đối tác / nhà cung cấp cấp 2 | Trên 200 đến 500 triệu VND và kỳ hạn <= 24 tháng, hoặc giá trị <= 200 triệu VND và kỳ hạn trên 12 đến 24 tháng | Trưởng bộ phận | CFO & Pháp chế | VP phụ trách khối + CFO |
| Hợp đồng đối tác / nhà cung cấp trọng yếu | Giá trị > 500 triệu VND hoặc kỳ hạn > 24 tháng | VP phụ trách khối | CFO & CISO (nếu có dữ liệu) | Tổng Giám đốc + Pháp chế (CEO + Legal) |
| Hợp đồng khách hàng điều khoản đặc thù | Giá trị > 1 tỷ VND hoặc sửa giới hạn bồi thường | VP Kinh doanh (CRO) | CFO & CISO | Tổng Giám đốc + Pháp chế (CEO + Legal) |
| Cam kết hạ tầng Cloud / API mô hình AI | Tổng cam kết > 500 triệu VND hoặc kỳ hạn > 24 tháng | CTO / VP Kỹ thuật | CFO & CISO | Tổng Giám đốc + Pháp chế (CEO + Legal) |
| Đầu tư CapEx lớn hoặc lập công ty con APAC | Trên 2 tỷ VND hoặc thành lập pháp nhân mới | Ban Điều hành | CFO & Pháp chế | Hội đồng quản trị |

### 2.1 Quy định đồng phê duyệt hợp đồng đối tác vượt ngưỡng hoặc dài hạn

Từ ngày 01/01/2026, mọi hợp đồng đối tác có giá trị trên 500 triệu VND hoặc có kỳ hạn trên 24 tháng bắt buộc phải được đồng phê duyệt bởi Tổng Giám đốc và Bộ phận Pháp chế (CEO + Legal) trước khi ký kết. Quy định này bao trùm hợp đồng đối tác phân phối APAC, hợp đồng hạ tầng đám mây, bản quyền phần mềm và hợp đồng tích hợp công nghệ.

Bộ phận Pháp chế thẩm định độc lập điều khoản giới hạn trách nhiệm, sở hữu trí tuệ, thỏa thuận xử lý dữ liệu (DPA), luật điều chỉnh và quyền chấm dứt sớm. Hệ thống quản lý hợp đồng không cho phép chuyển bước ký của Tổng Giám đốc nếu thiếu xác nhận thẩm định và chữ ký điện tử của Pháp chế.

### 2.2 Kiểm soát tuyển dụng và giới hạn ủy quyền

Phê duyệt tuyển dụng mới trong định biên vẫn áp dụng cơ chế đồng phê duyệt VP + HR nhằm giữ tỷ lệ quỹ lương đúng ngân sách. Riêng tuyển dụng tại khu vực APAC phải bổ sung rà soát khung lương và nghĩa vụ lao động sở tại. Ủy quyền phê duyệt tạm thời chỉ có hiệu lực tối đa 14 ngày lịch và không cho phép chuyển thẩm quyền Pháp chế sang bộ phận kinh doanh hoặc kỹ thuật.

## 3. Cơ cấu và nhịp họp hàng tháng của Ủy ban Rủi ro điều hành

Phiên bản 2.0 chính thức hóa Ủy ban Rủi ro điều hành (Executive Risk Committee — ERC) gồm Tổng Giám đốc (Chủ tịch), CFO, CTO, CISO, Trưởng Pháp chế và COO.

### 3.1 Lịch họp định kỳ mỗi tháng và tiêu chí cảnh báo

Ủy ban Rủi ro điều hành họp định kỳ mỗi tháng một lần vào thứ Năm tuần đầu tiên của tháng để rà soát toàn diện các chỉ báo rủi ro trọng yếu (KRI) và theo dõi tiến độ khắc phục. Khi xảy ra sự cố an ninh mạng mức độ cao hoặc tranh chấp lớn, Chủ tịch Ủy ban triệu tập họp khẩn trong vòng 24 giờ.

| Hạng mục rà soát | Tần suất | Đơn vị báo cáo | Tiêu chí cảnh báo đỏ (Red Trigger) |
| :--- | :--- | :--- | :--- |
| An toàn thông tin, ACL & lộ trình ISO/SOC 2 | Mỗi tháng | CISO & VP Kỹ thuật | Lỗ hổng Critical quá hạn 72 giờ hoặc trễ mốc kiểm toán > 2 tuần |
| Rủi ro pháp lý, DPA & hợp đồng APAC | Mỗi tháng | Pháp chế (Legal) | Hợp đồng trọng yếu thiếu DPA hoặc tranh chấp > 200 triệu VND |
| Chất lượng & an toàn Nền tảng AI | Mỗi tháng | CTO & Khối AI | Phát sinh bất kỳ lỗi rò rỉ ACL hoặc sai trích dẫn vượt ngưỡng kiểm thử |
| Thanh khoản, công nợ & tập trung doanh thu | Mỗi tháng | CFO | Một khách hàng > 15% tổng ARR hoặc nợ quá hạn 60 ngày > 8% |
| Ngoại lệ phân quyền (DoA Exceptions) | Mỗi tháng | COO & Kiểm soát nội bộ | Có giao dịch ký trước khi hoàn tất phê duyệt hệ thống |

## 4. Lưu vết kiểm toán, chế tài và chuyển tiếp hiệu lực

Toàn bộ lịch sử phê duyệt hợp đồng và biên bản họp hàng tháng của Ủy ban Rủi ro được lưu trữ mã hóa ở mức `Confidential` tối thiểu 5 năm phục vụ kiểm toán SOC 2 Type II. Hành vi cố ý bỏ qua đồng phê duyệt CEO + Legal cho hợp đồng trên 500 triệu VND hoặc kỳ hạn trên 24 tháng chịu kỷ luật nghiêm đến mức chấm dứt hợp đồng lao động. Hợp đồng đã ký hợp lệ trước 01/01/2026 giữ nguyên đến hết kỳ hạn gốc; mọi phụ lục gia hạn hoặc điều chỉnh giá trị ký từ 01/01/2026 áp dụng đầy đủ Phiên bản 2.0 này.
