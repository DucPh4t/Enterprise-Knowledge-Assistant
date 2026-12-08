---
fixture_id: MGT-KPI-001
title: "Hệ thống chỉ số điều hành cấp công ty và báo cáo Hội đồng quản trị"
language: vi
group_slugs: ["management"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Hệ thống chỉ số điều hành cấp công ty và báo cáo Hội đồng quản trị

**Mã tài liệu:** `MGT-KPI-001` | **Phiên bản:** 1.0 | **Ngày hiệu lực:** 01/01/2026 | **Đơn vị ban hành:** Giám đốc Tài chính (CFO) & Văn phòng Chiến lược | **Nhóm quyền:** `management`

## 1. Mục đích và nguyên tắc thống nhất dữ liệu điều hành

Tài liệu này ban hành bộ định nghĩa chuẩn hóa cho Hệ thống chỉ số điều hành cấp công ty (Corporate Executive KPIs), các mục tiêu tài chính năm 2026 và quy trình phát hành bộ tài liệu họp Hội đồng quản trị (Board Pack) tại Công ty Công nghệ EKA Tech. Mục tiêu là duy trì một nguồn dữ liệu sự thật duy nhất (Single Source of Truth) giữa Ban Điều hành và Hội đồng quản trị, tránh sai lệch công thức giữa các khối chức năng.

Mọi số liệu trình bày trong báo cáo Hội đồng quản trị, báo cáo nhà đầu tư và chấm điểm OKR quý đều phải tuân thủ định nghĩa tại tài liệu này. Mọi thay đổi phương pháp ghi nhận doanh thu định kỳ (ARR), giá vốn dịch vụ (COGS) hoặc tỷ lệ giữ chân khách hàng bắt buộc có phê duyệt bằng văn bản của CFO và Ủy ban Kiểm toán.

### 1.1 Nguyên tắc kiểm soát chất lượng số liệu

1. **Đối soát từ hệ thống lõi:** Toàn bộ chỉ số ARR, Net Revenue Retention (NRR), Gross Margin và dòng tiền được kết xuất trực tiếp từ hệ thống kế toán ERP và CRM đã khóa sổ kỳ.
2. **Tính nhất quán chuỗi thời gian:** Nếu điều chỉnh phân bổ chi phí hạ tầng AI vào giá vốn, phòng Tài chính phải trình bày song song số cũ và số mới trong tối thiểu hai quý để bảo đảm khả năng so sánh.
3. **Tách bạch số thực hiện và dự báo:** Báo cáo phải phân biệt rõ số đã khóa sổ (Actual), dự báo quý hiện tại (Forecast) và kế hoạch năm (Budget).
4. **Giải trình độ lệch trên 5%:** Mọi chỉ số cấp công ty lệch vượt quá 5% so với kế hoạch quý đều phải kèm phân tích nguyên nhân gốc rễ và kế hoạch khắc phục gắn tên người phụ trách.

## 2. Danh mục chỉ số điều hành cấp công ty năm 2026

EKA Tech quản trị điều hành thông qua bảy chỉ số cốt lõi bao quát bốn khía cạnh: tăng trưởng doanh thu, hiệu quả biên lợi nhuận, khả năng giữ chân và mở rộng khách hàng, cùng an toàn dòng tiền và vận hành.

### 2.1 Bảng chuẩn hóa công thức và ngưỡng mục tiêu

| Mã KPI | Chỉ số điều hành | Công thức tính chuẩn | Mục tiêu 2026 | Cảnh báo (Amber / Red) | Chủ sở hữu |
| :--- | :--- | :--- | :--- | :--- | :--- |
| KPI-01 | Tăng trưởng ARR (YoY) | (ARR cuối kỳ − ARR cùng kỳ năm trước) / ARR cùng kỳ năm trước | >= 45% YoY | Amber < 42% / Red < 38% | CRO & CFO |
| KPI-02 | Tỷ lệ giữ chân doanh thu ròng (NRR) | (ARR đầu kỳ + Expansion − Contraction − Churn) / ARR đầu kỳ | >= 115% | Amber < 112% / Red < 108% | VP CS & CFO |
| KPI-03 | Tỷ lệ giữ chân doanh thu gộp (GRR) | (ARR đầu kỳ − Contraction − Churn) / ARR đầu kỳ (tối đa 100%) | >= 92% | Amber < 90% / Red < 88% | VP CS |
| KPI-04 | Biên lợi nhuận gộp (Gross Margin) | (Doanh thu thuần − Giá vốn Cloud, AI API & Vận hành) / Doanh thu thuần | 72% | Amber < 69% / Red < 66% | CFO & CTO |
| KPI-05 | Thời gian hoàn vốn CAC Payback | Chi phí Sales & Marketing quý trước / (Net New MRR × Gross Margin) | <= 16 tháng | Amber > 18 / Red > 22 tháng | CFO & CRO |
| KPI-06 | Thời gian duy trì tiền mặt (Runway) | Tiền & tương đương tiền / Mức tiêu tiền ròng bình quân 3 tháng | >= 24 tháng | Amber < 18 / Red < 12 tháng | CFO |
| KPI-07 | Độ khả dụng & An toàn ACL | Tỷ lệ uptime cụm Production & số sự cố rò rỉ phân quyền ACL | >= 99.95%; 0 lỗi ACL | Amber < 99.9% / Red >= 1 lỗi ACL | CTO & CISO |

### 2.2 Hướng dẫn chuyên sâu đối với NRR và Gross Margin

Chỉ số **Net Revenue Retention (NRR)** với mục tiêu đạt **>= 115%** phản ánh sức khỏe mở rộng doanh thu trên tập khách hàng hiện hữu trong chu kỳ 12 tháng. Doanh thu mở rộng hợp lệ gồm tăng số lượng tài khoản sử dụng, bán thêm mô-đun Nền tảng AI và mở rộng sang đơn vị thành viên. Doanh thu dịch vụ triển khai một lần không được tính vào ARR hay NRR.

Chỉ số **Biên lợi nhuận gộp (Gross Margin)** đặt **mục tiêu 72%** cho năm tài chính 2026. Giá vốn dịch vụ (COGS) hạch toán đầy đủ chi phí hạ tầng đám mây và lưu trữ vector, chi phí gọi API mô hình ngôn ngữ và embedding, bản quyền giám sát hệ thống sản xuất, chi phí nhân sự SRE và hỗ trợ kỹ thuật trực tiếp, cùng khấu hao phần mềm thương mại hóa. Khi Gross Margin giảm xuống dưới 69% trong một tháng bất kỳ, CTO và CFO kích hoạt ngay kế hoạch tối ưu bộ nhớ đệm ngữ nghĩa và phân tầng định tuyến mô hình AI.

## 3. Quy trình lập và phát hành tài liệu Hội đồng quản trị (Board Pack)

Hội đồng quản trị EKA Tech họp định kỳ bốn lần mỗi năm (tháng 1, 4, 7 và 10) và một phiên phê duyệt ngân sách vào tháng 12. Kỷ luật gửi tài liệu sớm giúp các thành viên HĐQT nghiên cứu trước số liệu và tập trung thảo luận chiến lược tại phiên họp.

### 3.1 Thời hạn gửi Board Pack trước tối thiểu 5 ngày làm việc

Toàn bộ bộ tài liệu họp Hội đồng quản trị (Board Pack) hoàn chỉnh bắt buộc phải được tải lên Cổng quản trị mã hóa (Encrypted Board Portal) và gửi thông báo tới tất cả thành viên HĐQT **trước tối thiểu 5 ngày làm việc** so với ngày họp chính thức. Mọi cập nhật phát sinh sau thời điểm này chỉ được phát hành dưới dạng phụ lục đính chính không quá 2 trang có chữ ký duyệt của Tổng Giám đốc.

| Mốc tiến độ | Thời điểm (trước ngày họp — T) | Đơn vị phụ trách | Đầu ra bắt buộc |
| :--- | :--- | :--- | :--- |
| Khóa sổ kế toán và chốt số KPI | T − 12 ngày làm việc | Kế toán & FP&A | Bảng số liệu Actual KPI đã kiểm duyệt (ARR, NRR đối chiếu mục tiêu >= 115%, Gross Margin đối chiếu mục tiêu 72%, cùng Forecast/variance) |
| Tổng hợp báo cáo khối chức năng | T − 10 ngày làm việc | CRO, CPO, CTO, CISO | Dự thảo tình hình kinh doanh, APAC, sản phẩm AI và rủi ro |
| Rà soát nội bộ Ban Điều hành | T − 7 ngày làm việc | CEO, CFO & Chiến lược | Đối chiếu chéo số liệu, thống nhất thông điệp và câu hỏi Q&A |
| Phê duyệt bản cuối & gắn nhãn mật | T − 6 ngày làm việc | CEO & Pháp chế | Bản PDF hoàn chỉnh gắn nhãn `Restricted` kèm watermark định danh |
| Phát hành chính thức Board Pack | Trước tối thiểu 5 ngày làm việc (T − 5) | Thư ký HĐQT & Chiến lược | Đăng tải lên Board Portal và gửi thông báo toàn bộ thành viên HĐQT |

### 3.2 Cấu trúc chuẩn của bộ tài liệu Board Pack

Mỗi bộ Board Pack tối đa 35 trang chính (chưa tính phụ lục tài chính chi tiết), gồm năm phần cố định: (1) Thư điều hành của CEO tóm tắt thành tựu, thách thức và nội dung xin biểu quyết; (2) Bảng tổng hợp KPI điều hành báo cáo trung thực Actual KPI đối chiếu với Target/Budget và Forecast tương ứng (bao gồm NRR mục tiêu >= 115% và Gross Margin mục tiêu 72%; nếu chưa đạt KPI, trình bày variance, cảnh báo và remediation plan theo §1.1 mà không trì hoãn phát hành Board Pack), báo cáo P&L, dòng tiền; (3) Tiến độ thương mại, tỷ lệ gắn kèm Nền tảng AI và mở rộng APAC; (4) Kết quả OKR sản phẩm và kiểm định chất lượng hệ thống AI; (5) Báo cáo Ủy ban Rủi ro hàng tháng, tiến độ chứng nhận ISO 27001 / SOC 2 Type II và các tờ trình phê duyệt của HĐQT.

## 4. Bảo mật tài liệu và trách nhiệm tuân thủ

Toàn bộ Board Pack và bảng tính dữ liệu KPI gốc mang mức phân loại bảo mật `Restricted` theo `MGT-IP-001`. Nghiêm cấm chuyển tiếp Board Pack qua email cá nhân, ứng dụng chat không mã hóa hoặc tải lên công cụ AI công cộng. CFO chịu trách nhiệm về tính chính xác của số liệu KPI; Văn phòng Chiến lược bảo đảm tuân thủ tuyệt đối chu kỳ gửi Board Pack trước tối thiểu 5 ngày làm việc. Chính sách này được rà soát thường niên vào quý IV hàng năm.
