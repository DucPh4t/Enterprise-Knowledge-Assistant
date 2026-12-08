# G1 · Toàn văn cuối cùng chờ xác nhận Human Review

Quyết định nghiệp vụ G1 đã được người dùng đồng ý. Việc chấp nhận toàn bộ từng file với hash dưới đây đang chờ xác nhận.

## FIN-EXP-003_v2

content_sha256 `9f64cc44b59254b0bdba91e819218dffb087e1d87528b0c71321d6e0ad0751fe`

```markdown
---
fixture_id: FIN-EXP-003
title: "Quy định thanh toán công tác phí và chi phí tiếp khách"
language: vi
group_slugs: ["finance"]
version: 2
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Quy định thanh toán công tác phí và chi phí tiếp khách (Phiên bản 2.0)

**Mã tài liệu:** FIN-EXP-003  
**Phiên bản:** 2.0 (Thay thế phiên bản 1.0 hiệu lực từ 01/01/2025)  
**Ngày hiệu lực:** 01/01/2026  
**Đơn vị ban hành:** Phòng Tài chính – Kế toán, Công ty Cổ phần Công nghệ EKA Tech  
**Phạm vi truy cập:** Nội bộ nhóm Tài chính (`finance`)

## 1. Mục đích, phạm vi và tóm tắt thay đổi phiên bản

### 1.1 Mục đích và phạm vi áp dụng
Phiên bản 2.0 cập nhật hạn mức chi tiêu, cơ chế phê duyệt tự động trên hệ thống ERP tài chính và chu kỳ chuyển khoản hoàn ứng cho toàn bộ khoản công tác phí và chi phí tiếp khách tại Công ty Cổ phần Công nghệ EKA Tech (**EKA Tech**). Chính sách áp dụng cho mọi khoản chi có ngày phát sinh từ 01/01/2026 trở đi đối với toàn thể cán bộ nhân viên chính thức, nhân viên thử việc được cử đi công tác và ban điều hành.

Chi phí lập theo hồ sơ `EXP-DOM` áp dụng `GEN-TRV-001`; chi phí lập theo hồ sơ `EXP-INT` áp dụng `GEN-TRV-002`. Quy trình chuyên biệt ưu tiên đối với hạn mức, điều kiện và mức tạm ứng, hạn nộp, tỷ giá và thời hạn xử lý hoàn ứng của loại hồ sơ tương ứng. Các mục 2–4 dưới đây là mặc định cho khoản ngoài phạm vi chuyên biệt hoặc khoản được quy trình chuyên biệt dẫn chiếu rõ về `FIN-EXP-003`. Khoản tiếp khách có hồ sơ duyệt riêng áp dụng mục 3.2, kể cả khi phát sinh trong chuyến công tác. Các kiểm soát chứng từ và phê duyệt chung tiếp tục áp dụng khi quy trình chuyên biệt không quy định khác.

### 1.2 Tóm tắt thay đổi trọng yếu so với Phiên bản 1.0
Bảng sau đối chiếu các điểm cập nhật chính giữa phiên bản 1.0 (2025) và phiên bản 2.0 (2026) đối với các khoản áp dụng quy định chung tại mục 1.1:

| Nội dung chính sách | Phiên bản 1.0 (2025) | Phiên bản 2.0 (2026) | Ghi chú áp dụng |
|---|---|---|---|
| Thời hạn nộp chứng từ | 10 ngày làm việc | 15 ngày làm việc | Tính từ ngày kết thúc công tác |
| Hạn mức chi phí tiếp khách | 500.000 VND/người | 750.000 VND/người | Đã bao gồm VAT và phí phục vụ |
| Hồ sơ dưới 2.000.000 VND | Duyệt thủ công 2 cấp | Phê duyệt tự động bởi Manager | Hậu kiểm ngẫu nhiên 15% hàng tháng |
| Lịch chuyển khoản hoàn ứng | Ngày 28 hàng tháng | Ngày 10 và ngày 25 hàng tháng | Chuyển ngày liền trước nếu trùng nghỉ |
| Yêu cầu hóa đơn VAT | Mọi khoản >= 200.000 VND | Giữ nguyên >= 200.000 VND | Quét XML tự động trên cổng ERP |

## 2. Quy chuẩn chứng từ và thời hạn nộp hồ sơ năm 2026

### 2.1 Hóa đơn điện tử và chứng từ hợp lệ
Nhân viên tạo đề nghị hoàn ứng trên cổng EKA Expense Portal kèm bản chụp chứng từ và tệp XML/PDF hóa đơn điện tử. Công ty duy trì quy định bắt buộc hóa đơn VAT điện tử hợp lệ cho mọi khoản chi từ 200.000 VND trở lên, thể hiện đúng tên pháp nhân, mã số thuế và địa chỉ trụ sở EKA Tech. Khoản chi lẻ dưới 200.000 VND (vé cầu đường, gửi xe, bưu phẩm, taxi ngắn) đính kèm biên lai bán lẻ với tổng giá trị không quá 1.200.000 VND mỗi hồ sơ.

### 2.2 Thời hạn nộp chứng từ thanh toán (15 ngày làm việc)
Nhằm tạo thuận lợi cho lịch trình công tác dài ngày và xử lý hóa đơn điều chỉnh, thời hạn nộp chứng từ thanh toán trong phiên bản 2.0 được nâng lên thành 15 ngày làm việc kể từ ngày kết thúc chuyến công tác hoặc ngày phát sinh chi phí tiếp khách. Hệ thống gửi cảnh báo tự động vào ngày làm việc thứ 10 và thứ 13. Hồ sơ nộp từ ngày làm việc thứ 16 đến hết ngày thứ 25 cần giải trình của Trưởng bộ phận. Hồ sơ nộp từ ngày làm việc thứ 26 đến hết ngày thứ 30 cần thêm phê duyệt ngoại lệ của CFO trước khi giải ngân. Chứng từ quá 30 ngày làm việc hoặc sau ngày 12/01 năm liền kề không được giải ngân.

## 3. Hạn mức công tác phí và chi phí tiếp khách năm 2026

### 3.1 Biểu hạn mức chi tiêu cập nhật
Biểu này áp dụng theo phạm vi mặc định tại mục 1.1. Đơn vị tính: VND (đã bao gồm thuế GTGT và phí phục vụ). Mức chi thực tế thấp hơn hạn mức được thanh toán theo chứng từ gốc:

| Hạng mục chi phí | Nhân viên (L1–L3) | Quản lý (L4–L5) | Giám đốc khối (L6+) | Chứng từ chính |
|---|---|---|---|---|
| Vé máy bay nội địa | Phổ thông tiêu chuẩn | Phổ thông linh hoạt | Phổ thông đặc biệt | Vé điện tử, thẻ lên bay, hóa đơn VAT |
| Khách sạn (Hà Nội, TP.HCM, Đà Nẵng) | Tối đa 1.400.000/đêm | Tối đa 2.000.000/đêm | Tối đa 3.200.000/đêm | Hóa đơn VAT, bảng kê phòng |
| Khách sạn (tỉnh thành khác) | Tối đa 1.000.000/đêm | Tối đa 1.500.000/đêm | Tối đa 2.200.000/đêm | Hóa đơn VAT, bảng kê phòng |
| Phụ cấp ăn uống công tác | 400.000/ngày | 500.000/ngày | 650.000/ngày | Lịch công tác xác nhận |
| Di chuyển tại địa bàn công tác | Tối đa 450.000/ngày | Tối đa 650.000/ngày | Theo thực tế hợp lý | Hóa đơn VAT / biên lai điện tử |
| Chi phí tiếp khách đối tác | Tối đa 750.000/người | Tối đa 750.000/người | Tối đa 750.000/người | Hóa đơn VAT, phiếu món ăn, danh sách khách |

### 3.2 Quy định hạn mức tiếp khách 750.000 VND/người
Kể từ ngày 01/01/2026, hạn mức chi phí tiếp khách tối đa được điều chỉnh tăng lên 750.000 VND/người cho mỗi buổi đón tiếp đối tác và khách hàng, đã bao gồm VAT và phí dịch vụ nhà hàng. Hồ sơ phải khai báo đủ danh sách người tham dự (họ tên, chức vụ, tên tổ chức, mã cơ hội CRM) kèm bảng kê món ăn. Đồ uống có cồn không vượt quá 20% tổng hóa đơn trước thuế; các sự kiện tiếp đón lãnh đạo đối tác vượt 750.000 VND/người phải xin duyệt trước của CFO tối thiểu 24 giờ.

### 3.3 Hạn mức công tác nước ngoài theo quy định chung
Mức dưới đây áp dụng khi hồ sơ nằm ngoài `EXP-INT` hoặc quy trình chuyên biệt dẫn chiếu về mục này. Hồ sơ `EXP-INT` dùng biểu khu vực và tỷ giá của `GEN-TRV-002`.

Hạn mức phòng khách sạn quốc tế tối đa 200 USD/đêm tại Đông Nam Á và 290 USD/đêm tại châu Âu, Bắc Mỹ, Nhật Bản, Hàn Quốc và Úc; phụ cấp ăn uống tương ứng 65 USD/ngày và 90 USD/ngày. Tỷ giá quy đổi áp dụng theo tỷ giá bán ra của ngân hàng thanh toán chính tại ngày phát sinh giao dịch.

## 4. Phê duyệt tự động và lịch chuyển khoản hoàn ứng hai đợt

### 4.1 Cơ chế phê duyệt tự động dưới 2.000.000 VND bởi Manager
Phiên bản 2.0 áp dụng luồng xét duyệt phân tầng trên hệ thống ERP tài chính nhằm rút ngắn thời gian xử lý:
- **Hồ sơ dưới 2.000.000 VND:** Được áp dụng cơ chế phê duyệt tự động bởi Quản lý trực tiếp (Manager) mà không cần bước ký duyệt thứ hai của Kế toán trưởng, miễn là hệ thống XML/OCR xác nhận hợp lệ hóa đơn VAT và không có cảnh báo vượt định mức. Phòng Tài chính thực hiện hậu kiểm ngẫu nhiên tối thiểu 15% tổng số hồ sơ diện này hàng tháng.
- **Hồ sơ từ 2.000.000 VND đến dưới 20.000.000 VND:** Cần Quản lý trực tiếp và Kế toán thanh toán đối soát chứng từ.
- **Hồ sơ từ 20.000.000 VND trở lên hoặc vượt định mức:** Bắt buộc duyệt ba cấp gồm Quản lý trực tiếp, Kế toán trưởng và Giám đốc Tài chính (CFO).

### 4.2 Tạm ứng và lịch chuyển khoản hoàn ứng ngày 10 và 25 hàng tháng
Quy định tạm ứng và lịch chuyển khoản dưới đây áp dụng cho các hồ sơ theo quy trình chung tại mục 1.1. Với `EXP-DOM` và `EXP-INT`, thực hiện theo thời hạn xử lý hoặc chi trả ghi tại quy trình tương ứng.

Nhân viên công tác từ 03 ngày hoặc dự toán trên 5.000.000 VND được tạm ứng tối đa 80% dự toán và quyết toán trong vòng 15 ngày làm việc sau chuyến đi. Quá thời hạn này, khoản dư tạm ứng chưa hoàn trả sẽ bị thông báo khấu trừ vào kỳ lương kế tiếp.

EKA Tech thực hiện chuyển khoản hoàn ứng định kỳ hai đợt mỗi tháng vào ngày 10 và ngày 25 hàng tháng vào tài khoản lương của nhân viên: hồ sơ hoàn tất duyệt trước 17 giờ ngày 05 được chi trả vào ngày 10; hồ sơ duyệt xong từ 17 giờ ngày 05 đến trước 17 giờ ngày 20 được chi trả vào ngày 25; hồ sơ duyệt xong từ 17 giờ ngày 20 được chuyển sang đợt ngày 10 của tháng kế tiếp. Nếu ngày 10 hoặc ngày 25 trùng ngày nghỉ, lệnh chuyển khoản được đẩy sớm sang ngày làm việc liền trước.

## 5. Chi phí loại trừ và chế tài hậu kiểm

### 5.1 Danh mục loại trừ và kiểm tra tuân thủ
Công ty không hoàn trả chi phí cá nhân (minibar, spa, người thân đi kèm, tiền phạt hành chính, nâng hạng ghế không được duyệt). Khi hậu kiểm 15% hồ sơ dưới 2.000.000 VND phát hiện sai sót hành chính, nhân viên có 05 ngày làm việc để bổ sung chứng từ. Hành vi cố ý chia nhỏ hóa đơn để né ngưỡng 2.000.000 VND nhằm hưởng phê duyệt tự động hoặc gian lận chứng từ sẽ bị thu hồi quyền phê duyệt tự động trong 12 tháng và xử lý kỷ luật lao động.
```

## GEN-TRV-001

content_sha256 `4803b77111c3510a365b2ae93c5ca23e35a748dad53d27e0f04e54b8bdf4bf7e`

```markdown
---
fixture_id: GEN-TRV-001
title: "Chính sách công tác nội địa và thanh toán công tác phí"
language: vi
group_slugs: ["all"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Chính sách công tác nội địa và thanh toán công tác phí

Mã tài liệu: `GEN-TRV-001` | Phiên bản: `1.0` | Hiệu lực: `01/01/2026` | Đơn vị ban hành: Phòng Tài chính – Kế toán & Hành chính | Phạm vi: Nhân sự EKA Tech đi công tác trong lãnh thổ Việt Nam.

## 1. Mục đích, phạm vi và định nghĩa công tác nội địa

### 1.1 Mục đích và ranh giới áp dụng

Chính sách công tác nội địa quy định thẩm quyền phê duyệt, đặt vé phương tiện, hạn mức lưu trú, phụ cấp công tác phí theo vùng và quy trình hoàn ứng cho mọi chuyến công tác **trong lãnh thổ Việt Nam**. Các chuyến công tác ra nước ngoài áp dụng riêng theo tài liệu `GEN-TRV-002`.

Chuyến công tác nội địa hợp lệ phải phục vụ mục tiêu công việc, có địa điểm cách văn phòng thường xuyên từ **40 km trở lên** (một chiều), thời lượng từ 01 ngày làm việc trở lên và có phiếu `TRV-DOM-REQ` được phê duyệt trước trên cổng `EKA-Travel`.

## 2. Phê duyệt và quy định đặt vé phương tiện nội địa

### 2.1 Thẩm quyền phê duyệt

1. **Tổng dự toán dưới 15.000.000 VND**: Cần phê duyệt của Quản lý trực tiếp và Trưởng bộ phận (Department Head).
2. **Tổng dự toán từ 15.000.000 VND trở lên** hoặc đoàn từ 04 người trở lên: Cần bổ sung phê duyệt của Giám đốc khối (VP).
3. Chuyến đi khẩn cấp xử lý sự cố P1 dưới 48 giờ có thể duyệt nhanh qua Slack `#approvals-travel` và bổ sung phiếu `EKA-Travel` trong vòng 01 ngày làm việc.

### 2.2 Đặt vé máy bay và di chuyển nội địa

- **Thời hạn đặt vé máy bay**: Đặt vé máy bay công tác nội địa **trước tối thiểu 05 ngày làm việc** so với ngày khởi hành. Đặt gấp dưới 05 ngày làm việc phải ghi rõ lý do và có xác nhận Trưởng bộ phận.
- **Hạng vé tiêu chuẩn**: Áp dụng **hạng Phổ thông (Economy)** của các hãng bay nội địa được phê duyệt (kèm hành lý ký gửi 20 kg nếu đi từ 03 ngày trở lên). Không thanh toán nâng hạng Thương gia cho chuyến bay nội địa dưới 03 giờ.
- **Di chuyển mặt đất**: Hành trình dưới 150 km ưu tiên xe công ty hoặc taxi/xe công nghệ có hóa đơn điện tử; dùng ô tô cá nhân có duyệt trước được thanh toán định mức 6.500 VND/km cộng phí cầu đường thực tế. Chi phí taxi nội địa tại điểm đến thanh toán theo biên lai thực tế tối đa 600.000 VND/ngày (không tính chặng sân bay).

## 3. Phân vùng địa lý, hạn mức khách sạn và phụ cấp công tác phí

### 3.1 Phân loại hai vùng địa lý nội địa

- **Vùng I (Đô thị lớn và trung tâm du lịch trọng điểm)**: Hà Nội, TP.HCM, Đà Nẵng, Hải Phòng, Cần Thơ, Nha Trang, Phú Quốc và Hạ Long.
- **Vùng II**: Toàn bộ các tỉnh, thành phố còn lại trên lãnh thổ Việt Nam.

### 3.2 Bảng hạn mức lưu trú và phụ cấp công tác phí (VND)

| Cấp bậc nhân sự | Khách sạn Vùng I (VND/đêm) | Khách sạn Vùng II (VND/đêm) | Phụ cấp ăn uống Vùng I (VND/ngày) | Phụ cấp ăn uống Vùng II (VND/ngày) |
| :--- | :--- | :--- | :--- | :--- |
| Chuyên viên / Kỹ sư (IC1–IC4) | 1.400.000 | 950.000 | 350.000 | 280.000 |
| Quản lý / Trưởng nhóm (M1–M2) | 1.800.000 | 1.200.000 | 400.000 | 320.000 |
| Giám đốc khối / Lãnh đạo (VP+) | 2.500.000 | 1.600.000 | 500.000 | 400.000 |

### 3.3 Quy tắc tính ngày phụ cấp và ví dụ minh họa

- Khởi hành trước 12:00 trưa hoặc trở về sau 18:00 chiều tính 1,0 ngày phụ cấp; khởi hành từ 12:00 trở đi hoặc về trước 14:00 tính 0,5 ngày. Công tác trong ngày từ 06 giờ trở lên hưởng 0,5 ngày phụ cấp.
- Phụ cấp ăn uống khoán trọn gói không cần hóa đơn lẻ. Nếu hội thảo hoặc đối tác tài trợ bữa trưa/tối, giảm 30% phụ cấp ngày cho mỗi bữa được tài trợ. Lưu trú nhà người thân không thanh toán khách sạn nhưng hỗ trợ khoán 250.000 VND/đêm.
- **Ví dụ minh họa**: Kỹ sư cấp IC3 đi công tác từ TP.HCM ra Hà Nội (Vùng I) 03 ngày 02 đêm (bay 08:00 Thứ Ba, về 19:30 Thứ Năm): hưởng 3,0 ngày phụ cấp = `3 × 350.000 = 1.050.000 VND`; khách sạn 02 đêm × 1.350.000 = `2.700.000 VND`; vé máy bay Economy đặt trước 07 ngày làm việc = `3.400.000 VND`; taxi sân bay = `1.100.000 VND`. Tổng `8.250.000 VND` (dưới 15 triệu nên chỉ cần Quản lý trực tiếp và Trưởng bộ phận duyệt).

## 4. Tạm ứng, chứng từ và hoàn ứng nội địa

### 4.1 Tạm ứng và thời hạn hoàn ứng

Hồ sơ `EXP-DOM` dùng định mức và quy trình công tác nội địa tại văn bản này, gồm điều kiện và mức tạm ứng, hạn nộp chứng từ và hạn chi trả sau duyệt. Các khoản tiếp khách làm hồ sơ riêng áp dụng quy định tài chính được dẫn chiếu tại mục 4.3.

1. Nhân viên được tạm ứng tối đa **70%** dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên (không tính vé máy bay và phòng khách sạn do đại lý công ty thanh toán công nợ trực tiếp). Đề nghị tạm ứng gửi trên `EKA-Finance` tối thiểu 03 ngày làm việc trước ngày khởi hành để Phòng Tài chính kịp chuyển khoản.
2. Nhân viên lập hồ sơ hoàn ứng `EXP-DOM` trên `EKA-Finance` trong vòng **07 ngày làm việc** sau khi kết thúc chuyến công tác, đính kèm đầy đủ hóa đơn GTGT điện tử đứng tên Công ty Cổ phần Công nghệ EKA Tech (đúng mã số thuế và địa chỉ trụ sở), cuống vé lên máy bay (Boarding Pass bản giấy hoặc ảnh chụp điện tử) và biên lai taxi/xe công nghệ hợp lệ.
3. Phòng Tài chính – Kế toán kiểm tra chứng từ và chuyển khoản hoàn ứng vào tài khoản lương của nhân viên trong vòng **05 ngày làm việc** sau khi hồ sơ hợp lệ được phê duyệt hoàn chỉnh. Trường hợp nộp hồ sơ trễ quá 15 ngày làm việc không có lý do bất khả kháng, Phòng Tài chính có quyền tạm khấu trừ khoản tạm ứng chưa tất toán vào kỳ lương kế tiếp cho đến khi hoàn tất chứng từ.

### 4.2 Thay đổi lịch trình, hủy chuyến và chi phí không hợp lệ

- **Đổi vé hoặc hủy chuyến do yêu cầu công việc**: Nếu lịch họp khách hàng thay đổi đột xuất hoặc dự án điều chỉnh kế hoạch, phí đổi vé, phí chênh lệch giá vé và phí hủy phòng khách sạn phát sinh hợp lý được công ty thanh toán 100% kèm xác nhận bằng email hoặc Slack của Quản lý trực tiếp.
- **Thay đổi do nhu cầu cá nhân**: Nhân sự kết hợp nghỉ phép cá nhân vào cuối tuần liền kề chuyến công tác phải tự thanh toán toàn bộ chi phí phòng khách sạn, ăn uống và di chuyển trong các ngày nghỉ cá nhân; phần chênh lệch giá vé máy bay (nếu có) so với lịch trình công tác gốc cũng do nhân viên tự chi trả.
- **Danh mục chi phí không hoàn trả**: Công ty không thanh toán đồ uống có cồn không nằm trong hóa đơn tiếp khách đã được phê duyệt riêng, dịch vụ minibar tại phòng, dịch vụ spa/giải trí, giặt ủi cho chuyến đi dưới 04 đêm, phí hành lý quá cước ngoài định mức 20 kg không phục vụ mang thiết bị mẫu của công ty, tiền phạt vi phạm giao thông cá nhân và chi phí nâng hạng ghế tự ý không có duyệt trước.

### 4.3 Lưu ý về chi phí tiếp khách trong chuyến công tác

Nếu trong chuyến công tác nội địa nhân sự cần tổ chức bữa ăn tiếp khách hàng hoặc đối tác, khoản chi phí này phải hạch toán riêng theo ngân sách tiếp khách của bộ phận (không gộp vào phụ cấp công tác phí cá nhân), có danh sách người tham dự kèm tên tổ chức đối tác và hóa đơn GTGT hợp lệ. Mức phụ cấp ăn uống ngày hôm đó của nhân viên sẽ được giảm trừ 30% tương ứng với bữa ăn đã hạch toán vào quỹ tiếp khách.
```

## GEN-TRV-002

content_sha256 `d0fa6d1bba67e7f711ab20a331fd193c661d53065e47bba7e234407938036310`

```markdown
---
fixture_id: GEN-TRV-002
title: "Chính sách công tác nước ngoài và thanh toán công tác phí quốc tế"
language: vi
group_slugs: ["all"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Chính sách công tác nước ngoài và thanh toán công tác phí quốc tế

Mã tài liệu: `GEN-TRV-002` | Phiên bản: `1.0` | Hiệu lực: `01/01/2026` | Đơn vị ban hành: Phòng Tài chính – Kế toán & Hành chính | Phạm vi: Nhân sự EKA Tech đi công tác ngoài lãnh thổ Việt Nam.

## 1. Mục đích, phạm vi và định nghĩa công tác nước ngoài

### 1.1 Mục đích và ranh giới áp dụng

Chính sách công tác nước ngoài quy định thẩm quyền phê duyệt, thị thực, bảo hiểm du lịch quốc tế bắt buộc, đặt vé máy bay, hạn mức lưu trú và phụ cấp công tác phí bằng Đô la Mỹ (USD) theo khu vực cho mọi chuyến công tác **ngoài lãnh thổ Việt Nam**. Các chuyến công tác trong nước áp dụng riêng tại `GEN-TRV-001`.

Chuyến công tác quốc tế hợp lệ phải có thư mời đối tác hoặc xác nhận hội nghị, lịch trình chi tiết và phiếu `TRV-INT-REQ` hoàn tất đầy đủ chữ ký phê duyệt trên `EKA-Travel` trước khi xuất vé.

## 2. Thẩm quyền phê duyệt, đặt vé quốc tế và bảo hiểm bắt buộc

### 2.1 Phê duyệt bắt buộc của Giám đốc khối (VP)

Mọi chuyến công tác nước ngoài không phân biệt ngân sách đều bắt buộc qua 03 bước duyệt trên `EKA-Travel`:

1. **Quản lý trực tiếp**: Xác nhận mục tiêu nghiệp vụ và kế hoạch bàn giao công việc.
2. **Giám đốc khối (VP)**: Phê duyệt bắt buộc cho toàn bộ chuyến công tác nước ngoài (không ủy quyền cấp thấp hơn với chặng EU/UK và US).
3. **Phòng Tài chính – Kế toán**: Thẩm định ngân sách; chuyến đi dự toán trên 8.000 USD/người hoặc đoàn từ 03 người trở lên cần thêm phê duyệt của CFO.

### 2.2 Đặt vé máy bay quốc tế và thị thực (Visa)

- **Thời hạn đặt vé máy bay quốc tế**: Trình duyệt và đặt vé máy bay công tác nước ngoài **trước tối thiểu 14 ngày làm việc** so với ngày xuất cảnh. Trường hợp đặt gấp dưới 14 ngày làm việc bắt buộc có duyệt ngoại lệ bằng văn bản của Giám đốc khối (VP).
- **Hạng vé tiêu chuẩn**: Áp dụng hạng **Phổ thông (Economy)** cho chặng bay dưới 10 giờ. Với chuyến bay thẳng liên lục địa từ **10 giờ trở lên**, có thể xét nâng lên **Phổ thông Đặc biệt (Premium Economy)** nếu chênh lệch giá không vượt 35% và có duyệt VP.
- **Visa và hộ chiếu**: Công ty thanh toán 100% lệ phí visa công tác, dịch thuật công chứng và sinh trắc học theo biên lai; nhân viên tự lo hộ chiếu cá nhân còn hạn tối thiểu 06 tháng.

### 2.3 Bảo hiểm du lịch quốc tế bắt buộc

100% nhân sự công tác nước ngoài bắt buộc được Bộ phận Hành chính mua gói **bảo hiểm du lịch quốc tế** trước tối thiểu 03 ngày làm việc với hạn mức y tế khẩn cấp và hồi hương tối thiểu **50.000 USD/người/chuyến đi** (kèm bảo hiểm thất lạc hành lý và chậm chuyến). Không được xuất cảnh khi chưa nhận giấy chứng nhận bảo hiểm điện tử, eSIM/roaming công ty cấp (tối đa 15 USD/tuần) và cấu hình VPN `EKA-WireGuard`.

## 3. Phân khu vực quốc tế, hạn mức lưu trú và phụ cấp (USD)

### 3.1 Phân loại ba khu vực quốc tế

- **APAC**: Singapore, Nhật Bản, Hàn Quốc, Thái Lan, Malaysia, Indonesia, Philippines, Ấn Độ, Đài Loan, Hồng Kông, Úc, New Zealand.
- **EU & UK**: Toàn bộ quốc gia thành viên EU, Vương quốc Anh, Thụy Sĩ và Na Uy.
- **US & Bắc Mỹ**: Hoa Kỳ (US) và Canada. Các khu vực khác áp dụng tạm thời mức APAC trừ khi CFO có thông báo riêng.

### 3.2 Bảng hạn mức khách sạn và phụ cấp công tác phí quốc tế (USD)

| Khu vực điểm đến | Phụ cấp ăn uống & công tác phí (USD/ngày) | Khách sạn IC & Quản lý (USD/đêm) | Khách sạn VP+ (USD/đêm) | Di chuyển nội địa (USD/ngày) |
| :--- | :--- | :--- | :--- | :--- |
| APAC (Châu Á – Thái Bình Dương) | 75 USD/ngày | 180 USD/đêm | 240 USD/đêm | 45 USD/ngày |
| EU & UK (Châu Âu & Anh) | 110 USD/ngày | 240 USD/đêm | 320 USD/đêm | 60 USD/ngày |
| US & Bắc Mỹ (Hoa Kỳ & Canada) | 130 USD/ngày | 280 USD/đêm | 360 USD/đêm | 75 USD/ngày |

### 3.3 Quy tắc tính ngày và ví dụ minh họa

- Ngày xuất cảnh hoặc nhập cảnh có tổng thời gian di chuyển/công tác dưới 12 giờ tính 0,5 ngày phụ cấp; từ 12 giờ trở lên tính 1,0 ngày. Nếu đối tác hoặc hội nghị đài thọ bữa trưa/tối, giảm 30% phụ cấp ngày cho mỗi bữa.
- Tại các thành phố mùa hội nghị lớn (San Francisco, London, Tokyo), được xét vượt trần khách sạn tối đa 25% khi kèm báo giá so sánh 03 khách sạn và duyệt của VP cùng Tài chính.
- **Ví dụ minh họa**: Quản lý cấp M1 công tác tại San Francisco (khu vực US & Bắc Mỹ) 05 ngày 04 đêm: phụ cấp cơ bản `5 × 130 = 650 USD`, trừ 02 bữa trưa hội nghị đài thọ (`2 × 39 = 78 USD`) còn `572 USD`; khách sạn 04 đêm × 275 = `1.100 USD`; vé máy bay Economy đặt trước 18 ngày làm việc = `1.450 USD`; bảo hiểm quốc tế = `65 USD`; visa & eSIM = `200 USD`; Uber/sân bay = `220 USD`. Tổng `3.607 USD` (duyệt bởi Quản lý trực tiếp, VP và Tài chính).

## 4. Tạm ứng ngoại tệ, quy đổi tỷ giá và hoàn ứng quốc tế

### 4.1 Tạm ứng và thời hạn quyết toán

Hồ sơ `EXP-INT` dùng định mức khu vực tại mục 3.2 và quy định tạm ứng, quyết toán, tỷ giá và thời hạn xử lý tại mục 4.1 của văn bản này. Các hạn mức và lịch hoàn ứng chung của `FIN-EXP-003` chỉ áp dụng cho khoản ngoài phạm vi chuyên biệt hoặc khi có dẫn chiếu cụ thể.

1. Nhân sự được tạm ứng tối đa **80%** dự toán chi phí tự chi trả chậm nhất 05 ngày làm việc trước khi xuất cảnh (nhận USD tiền mặt trong hạn mức mang ngoại tệ xuất cảnh theo quy định Ngân hàng Nhà nước hoặc chuyển khoản VND theo tỷ giá bán ra Vietcombank). Cấp Quản lý trở lên có thể dùng thẻ tín dụng doanh nghiệp `EKA-CorpCard` cho khách sạn và di chuyển.
2. Lập hồ sơ hoàn ứng `EXP-INT` trên `EKA-Finance` trong vòng **10 ngày làm việc** sau khi nhập cảnh về Việt Nam, đính kèm Invoice/Receipt gốc tại nước ngoài (ghi rõ tên khách sạn, số đêm, thuế địa phương), Boarding Pass, ảnh dấu xuất nhập cảnh trên hộ chiếu và báo cáo kết quả công tác ngắn gọn.
3. Chi phí bằng ngoại tệ khác USD (EUR, GBP, JPY, SGD) quy đổi về VND theo sao kê giao dịch thẻ thực tế hoặc **tỷ giá bán ra chuyển khoản của Ngân hàng Vietcombank** tại ngày phát sinh chi phí. Thời gian xử lý hoàn ứng của Phòng Tài chính là 07 ngày làm việc kể từ khi nhận đủ hồ sơ hợp lệ.

### 4.2 Thay đổi lịch trình quốc tế, tuân thủ và chi phí loại trừ

- **Đổi vé, lỡ chuyến và hủy công tác**: Phí đổi vé hoặc hủy phòng khách sạn do thay đổi yêu cầu từ khách hàng quốc tế, sự cố hàng không bất khả kháng hoặc từ chối thị thực khách quan được công ty thanh toán 100% theo chứng từ thực tế. Trường hợp nhân sự tự ý kéo dài chuyến đi kết hợp du lịch cá nhân, nhân viên tự chịu toàn bộ chi phí phát sinh thêm (đêm khách sạn, chênh lệch giá vé, bảo hiểm du lịch bổ sung cho ngày cá nhân).
- **Tuân thủ phòng chống hối lộ và tặng quà nước ngoài**: Mọi hoạt động tiếp khách, chiêu đãi hoặc tặng quà lưu niệm cho đối tác, khách hàng hoặc quan chức nước ngoài trong chuyến công tác bắt buộc tuân thủ tuyệt đối ngưỡng kiểm soát tại Bộ Quy tắc Ứng xử `GEN-ETH-001` (ngưỡng quà tặng 50 USD/người/năm, nghiêm cấm tuyệt đối tiền mặt hoặc quà tặng cho quan chức nhà nước khi chưa có chấp thuận bằng văn bản của Giám đốc Pháp chế).
- **Danh mục chi phí không hoàn trả**: Công ty không thanh toán chi phí mua sắm cá nhân, minibar, đồ uống có cồn ngoài hóa đơn tiếp khách được duyệt riêng, dịch vụ giải trí/spa, phạt vi phạm hành chính hoặc giao thông tại nước sở tại và phí làm lại hộ chiếu cá nhân do bất cẩn.
```
