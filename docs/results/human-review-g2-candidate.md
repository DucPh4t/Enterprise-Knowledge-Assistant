# G2 · Toàn văn chờ Human Review

Ngày lập: 2026-12-08 (Asia/Ho_Chi_Minh). Corpus snapshot: `2422a1c23dc3de30732b093f5e0997873aeea11b4d13a7dc747dcaa636ce317e`.

Đây là hồ sơ do agent chuẩn bị để người dùng đọc và đưa ra quyết định. Đồng ý phương án nghiệp vụ chưa phải Human Review accept toàn văn. G1 giữ nguyên phương án đã đồng ý và chờ xác nhận toàn văn. Không có quyết định accept chính thức được ghi trong lượt này. `review_log.jsonl` giữ nguyên, 0 bytes.

Phạm vi kiểm tra là tác động của G2 trên corpus và nhãn/evidence của 50 câu dev, 150 câu test, 20 hội thoại. Đây là đối chiếu tĩnh có mục tiêu, không chạy lại Automated Pre-review, ingestion hoặc retrieval. Không dùng kết quả test để tuning. Mọi đề xuất bên dưới chưa được áp dụng vào corpus, benchmark hoặc SPEC.

Các phương án nghiệp vụ G2 đã được người dùng đồng ý có điều kiện. Cần xử lý annotation tương đương và khoảng trống OT nêu ở [báo cáo tác động](human-review-g2-impact.md). Chỉ ghi accept sau khi người dùng đọc và xác nhận đúng toàn văn/hash cuối cùng. Bảng hash dưới đây không phải quyết định accept.

| ID | Language | Version | ACL | Effective date | Format | content_sha256 |
| --- | --- | --- | --- | --- | --- | --- |
| GEN-HBK-001 | vi | 2 | ["all"] | "2026-01-01" | pdf | 67c0353a8970c08883b3580b4d22d00e4360658014b7222f4ed91f57fcafc666 |
| HR-ONB-001 | vi | 2 | ["hr"] | "2026-01-01" | docx | 71e98cd2bc3430a252836bdcc7e28f4d2e29828129fed525b0a7354dca099c0d |
| GEN-REM-001 | en | 1 | ["all"] | "2026-01-01" | md | 26b13525084c03881eb1b7d958559babfff4cde351ffc5770863f739db6535de |

## GEN-HBK-001 · version 2

Nguồn: [general/GEN-HBK-001_v2.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/general/GEN-HBK-001_v2.md>)

content_sha256: `67c0353a8970c08883b3580b4d22d00e4360658014b7222f4ed91f57fcafc666`. Hash được tính trên toàn bộ bytes của file nguồn, gồm YAML, theo SHA-256.

```markdown
---
fixture_id: GEN-HBK-001
title: "Sổ tay nhân viên EKA Tech (Phiên bản 2.0)"
language: vi
group_slugs: ["all"]
version: 2
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Sổ tay nhân viên EKA Tech — Phiên bản 2.0

Mã tài liệu: `GEN-HBK-001` | Phiên bản: `2.0` | Hiệu lực: `01/01/2026` | Thay thế: Phiên bản `1.0` (01/01/2025) | Đơn vị ban hành: Phòng Nhân sự (HR) | Phạm vi: Toàn thể nhân sự EKA Tech.

## 1. Mục đích, phạm vi và tóm tắt thay đổi

### 1.1 Mục đích cập nhật

Sổ tay nhân viên EKA Tech phiên bản 2.0 triển khai mô hình làm việc linh hoạt Hybrid-First từ ngày 01/01/2026, thay thế hoàn toàn phiên bản 1.0 nhằm tăng cường chủ động, tối ưu hiệu suất và nâng cấp phúc lợi cơ bản cho toàn bộ đội ngũ tại trụ sở TP.HCM và chi nhánh Hà Nội.

### 1.2 Bốn điểm thay đổi trọng yếu so với phiên bản 1.0

1. **Giờ làm việc linh hoạt và Core Hours**: Thay khung giờ cố định 08:30–17:30 bằng khung bắt đầu linh hoạt 08:00–10:00 (đủ 8 giờ/ngày) cùng khung giờ lõi bắt buộc (Core Hours) từ 10:00 đến 16:00.
2. **Nâng hạn mức WFH**: Tăng từ 01 ngày/tuần lên tối đa 02 ngày WFH/tuần đối với nhân viên chính thức sau thử việc.
3. **Tăng trợ cấp ăn trưa**: Điều chỉnh từ 45.000 VND/ngày lên 60.000 VND/ngày công làm việc thực tế.
4. **Mở rộng trang phục Smart-Casual**: Áp dụng Smart-Casual cho cả 05 ngày làm việc (Thứ Hai – Thứ Sáu) thay vì chỉ Thứ Sáu.

## 2. Thời giờ làm việc linh hoạt và giờ lõi (Core Hours)

### 2.1 Khung giờ linh hoạt mới

Áp dụng cho toàn thể nhân sự (trừ các vị trí trực ca như Lễ tân và Trung tâm Hỗ trợ Khách hàng):

- Nhân sự được bắt đầu ngày làm việc linh hoạt từ 08:00 đến 10:00 và kết thúc sau đủ 8 giờ làm việc thực tế cộng 01 giờ nghỉ trưa (tương ứng kết thúc từ 17:00 đến 19:00; tổng 40 giờ/tuần từ Thứ Hai đến Thứ Sáu).
- Khung giờ lõi bắt buộc (Core Hours) là từ 10:00 đến 16:00 hằng ngày (bao gồm nghỉ trưa linh hoạt 60 phút trong khoảng 11:30–13:30), đảm bảo sự hiện diện đồng bộ cho họp nhóm và phối hợp liên phòng ban.

### 2.2 Chấm công và quy tắc giờ lõi

Nhân sự tại văn phòng chấm công trên `EKA-Time` (chu kỳ công ngày 26 tháng trước đến ngày 25 tháng hiện tại).

- Đến sau 10:00 hoặc về trước 16:00 không có đơn phép duyệt trên `EKA-HR` được tính là vi phạm giờ lõi.
- Miễn trừ tối đa 02 lần/kỳ công đối với trường hợp đến trong khoảng 10:01–10:15 do lý do bất khả kháng. Từ lần thứ 03 trở đi hoặc đến sau 10:15 không phép bị trừ 0,25 ngày công/lần.
- Nếu thiếu giờ làm trong ngày nhưng vẫn giữ đủ khung giờ lõi 10:00–16:00, nhân viên được làm bù trong cùng tuần dương lịch tối đa 60 phút/ngày.

### 2.3 Ví dụ áp dụng

Kỹ sư chấm công vào lúc 08:15 và nghỉ trưa 12:00–13:00 hoàn thành đủ 8 giờ lúc 17:15; chuyên viên vào lúc 09:45 nghỉ trưa 12:30–13:30 kết thúc lúc 18:45. Cả hai hợp lệ hoàn toàn. Trường hợp vào lúc 10:20 không có đơn phép nửa ngày sẽ bị trừ 0,25 ngày công.

## 3. Chế độ làm việc tại nhà (WFH)

### 3.1 Hạn mức WFH mở rộng

- Nhân viên chính thức đã hoàn thành thử việc được đăng ký tối đa 02 ngày làm việc tại nhà (WFH) mỗi tuần.
- Nhân viên thử việc (60 ngày) làm việc tập trung tại văn phòng 45 ngày đầu; từ ngày thứ 46 có thể được Quản lý trực tiếp duyệt tối đa 01 ngày WFH/tuần.
- Hạn mức WFH tính độc lập theo từng tuần, không bảo lưu hay cộng dồn.

### 3.2 Quy trình đăng ký lịch Hybrid

1. Trước 16:00 Thứ Sáu hằng tuần, nhân viên khai báo 02 ngày WFH của tuần kế tiếp trên `EKA-HR`.
2. Các phòng ban duy trì 02 ngày hiện diện tập trung tại văn phòng (Team Anchor Days, mặc định Thứ Ba và Thứ Năm).
3. Trong ngày WFH, nhân viên trực tuyến đầy đủ khung giờ lõi 10:00–16:00, tuân thủ `GEN-REM-001` và bật VPN công ty khi dùng mạng công cộng hoặc không tin cậy, hoặc khi truy cập hệ thống nội bộ nhạy cảm kể cả từ mạng tại nhà. Các ứng dụng SaaS thông thường đã được phê duyệt có thể dùng qua mạng gia đình tin cậy mà không cần VPN, trừ khi ứng dụng có kiểm soát truy cập riêng. Trưởng bộ phận có quyền điều chỉnh lịch WFH với thông báo trước 24 giờ khi có sự kiện khách hàng đột xuất.

## 4. Chính sách trợ cấp ăn trưa và đối chiếu phiên bản

### 4.1 Mức trợ cấp ăn trưa cập nhật

- Từ ngày 01/01/2026, mức trợ cấp ăn trưa là 60.000 VND/ngày công làm việc thực tế (tăng 15.000 VND/ngày so với phiên bản 1.0), áp dụng thống nhất cho ngày làm việc tại văn phòng và ngày WFH hợp lệ.
- Ngày phép năm, nghỉ lễ có lương, nghỉ ốm BHXH và nghỉ không lương không hưởng trợ cấp ăn trưa. Làm việc 0,5 ngày công hưởng 30.000 VND.
- Khoản trợ cấp chi trả gộp vào bảng lương ngày làm việc cuối tháng. Với 22 ngày công thực tế, tổng trợ cấp ăn trưa là 1.320.000 VND.

### 4.2 Bảng đối chiếu Phiên bản 1.0 và Phiên bản 2.0

| Hạng mục chế độ | Phiên bản 1.0 (2025) | Phiên bản 2.0 (2026) | Hiệu lực |
| :--- | :--- | :--- | :--- |
| Khung giờ làm việc | Cố định 08:30 – 17:30 | Linh hoạt bắt đầu 08:00 – 10:00 (đủ 8 giờ) | 01/01/2026 |
| Khung giờ lõi (Core Hours) | Không quy định riêng | Bắt buộc 10:00 – 16:00 hằng ngày | 01/01/2026 |
| Hạn mức WFH | Tối đa 01 ngày/tuần | Tối đa 02 ngày/tuần | 01/01/2026 |
| Trợ cấp ăn trưa | 45.000 VND/ngày công thực tế | 60.000 VND/ngày công thực tế | 01/01/2026 |
| Quy chuẩn trang phục | Công sở T2–T5; Casual T6 | Smart-Casual cả tuần (T2–T6) | 01/01/2026 |
| Miễn trừ đi muộn | 03 lần <= 15 phút sau 08:30 | 02 lần <= 15 phút sau 10:00 | 01/01/2026 |

## 5. Thử việc, đánh giá hiệu suất và quy chuẩn văn phòng

### 5.1 Hội nhập và đánh giá định kỳ

Theo `HR-ONB-001` v2.0, thời gian thử việc tiêu chuẩn là 60 ngày dương lịch với mức 90% lương chính thức cho khối Kỹ thuật và 85% cho các khối khác. Nhân viên mới hoàn thành khóa An toàn thông tin & Quy tắc sử dụng AI nội bộ (`SEC-101`) trong 7 ngày làm việc đầu tiên và hoàn thành `ETH-101`, `PRD-101` trong 14 ngày làm việc. Mốc nội bộ của `ETH-101` nằm trong hạn tối đa 30 ngày lịch theo `GEN-ETH-001` và không miễn hạn tối đa này. Đánh giá thử việc trên `EKA-Grow` diễn ra trong cửa sổ ngày 48–53; ngày 50 là mốc dự kiến và Hội đồng chốt vào ngày 53. Hai chu kỳ đánh giá hiệu suất tháng 06 và tháng 12 tiếp tục duy trì như phiên bản 1.0.

### 5.2 Trang phục Smart-Casual và bảo mật

Nhân sự mặc trang phục Smart-Casual gọn gàng, lịch sự cả tuần (áo polo, sơ mi, áo thun trơn, quần kaki hoặc jeans tối màu nguyên vẹn, giày thể thao sạch); chuyển sang Business Casual/Formal khi gặp khách hàng hoặc đối tác.

Nghiêm cấm tải tài liệu mật (`CONFIDENTIAL`) lên dịch vụ đám mây cá nhân hoặc công cụ AI ngoài danh sách phê duyệt. Kỷ luật 04 cấp độ và thời hạn báo trước thôi việc (03 ngày thử việc, 30 ngày hợp đồng xác định thời hạn, 45 ngày hợp đồng không xác định thời hạn) tiếp tục giữ nguyên hiệu lực.
```

## HR-ONB-001 · version 2

Nguồn: [hr/HR-ONB-001_v2.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/hr/HR-ONB-001_v2.md>)

content_sha256: `71e98cd2bc3430a252836bdcc7e28f4d2e29828129fed525b0a7354dca099c0d`. Hash được tính trên toàn bộ bytes của file nguồn, gồm YAML, theo SHA-256.

```markdown
---
fixture_id: HR-ONB-001
title: "Quy trình hội nhập nhân viên chính thức"
language: vi
group_slugs: ["hr"]
version: 2
effective_from: "2026-01-01"
target_format: docx
fixture_kind: standard
length_exception_reason: null
---

# QUY TRÌNH HỘI NHẬP NHÂN VIÊN CHÍNH THỨC

**Mã tài liệu:** HR-ONB-001  
**Phiên bản:** 2.0 (Thay thế Phiên bản 1.0 ngày 01/01/2025)  
**Đơn vị ban hành:** Phòng Nhân sự — Công ty Cổ phần Công nghệ EKA (EKA Tech)  
**Ngày hiệu lực:** 01/01/2026  
**Phân quyền lưu hành:** Nội bộ Phòng Nhân sự (`hr`)  

---

## 1. Mục đích, phạm vi và tóm tắt cập nhật Phiên bản 2.0

### 1.1 Mục đích và phạm vi áp dụng

Quy trình **HR-ONB-001** (Phiên bản 2.0) chuẩn hóa hoạt động tiếp nhận, định hướng, đồng hành và đánh giá thử việc đối với nhân viên toàn thời gian tại Công ty Cổ phần Công nghệ EKA (**EKA Tech**). Văn bản có hiệu lực kể từ ngày **01/01/2026**, thay thế Phiên bản 1.0 và tách biệt hoàn toàn với quy trình tiếp nhận cộng tác viên, thực tập sinh (`HR-ONB-002`).

### 1.2 Tóm tắt 4 nội dung thay đổi so với Phiên bản 1.0

1. **Điều chỉnh lương thử việc theo khối:** Nâng mức hưởng thử việc lên **90% mức lương chính thức cho các vị trí thuộc khối Kỹ thuật**, trong khi giữ mức **85% mức lương chính thức cho các khối còn lại** (thay vì 85% đồng loạt như năm 2025).
2. **Áp dụng chương trình Mentor Buddy bắt buộc:** Mọi nhân viên mới bắt buộc được phân công một **Mentor Buddy đồng hành trong 45 ngày đầu tiên** với lịch họp định kỳ được ghi nhận trên EKA HRM.
3. **Rút ngắn hạn hoàn thành đào tạo bảo mật và bổ sung mốc ngày 15:** Nhân viên mới phải hoàn thành khóa An toàn thông tin & AI nội bộ trong **7 ngày làm việc đầu tiên** (thay cho 14 ngày ở v1.0) và tham gia phiên phản hồi nhanh ngày 15 trước mốc đánh giá giữa kỳ ngày 30.
4. **Đẩy sớm mốc chốt hội đồng thử việc:** Hoàn tất hội đồng duyệt kết quả thử việc chậm nhất vào **ngày thứ 53** (sớm hơn 2 ngày so với Phiên bản 1.0) để kịp hoàn thiện hợp đồng chính thức và bảo hiểm xã hội.

---

## 2. Chế độ thử việc và chính sách lương (Phiên bản 2.0)

### 2.1 Thời gian thử việc và phân loại mức lương

Thời gian thử việc tiêu chuẩn đối với các vị trí chuyên môn trình độ cao đẳng, đại học trở lên là **60 ngày lịch**. Kể từ ngày 01/01/2026, nhân viên thử việc 60 ngày được hưởng 90% mức lương chính thức đối với các vị trí thuộc khối Kỹ thuật (bao gồm Engineering, Data, AI/ML, Security, DevOps và QA Automation) và 85% mức lương chính thức đối với các khối khác (Kinh doanh, Vận hành, Tài chính, Nhân sự, Pháp chế và Marketing).

Phụ cấp ăn trưa và gửi xe áp dụng trong kỳ thử việc. Khi được phép làm việc hybrid trong thời gian thử việc, nhân viên có thể mượn thiết bị làm việc từ xa do công ty quản lý theo phê duyệt của Quản lý trực tiếp. Khoản hoàn chi công thái học một lần 350 USD theo `GEN-REM-001` áp dụng sau khi hoàn thành thử việc và hợp đồng chính thức có hiệu lực. Việc nâng lương thử việc khối Kỹ thuật lên 90% nhằm nâng cao tỷ lệ chấp nhận thư mời nhận việc và cạnh tranh thu hút nhân tài công nghệ.

---

## 3. Chương trình Mentor Buddy bắt buộc và các giai đoạn hội nhập

### 3.1 Chuẩn bị trước nhận việc (D-5 đến D-1) và Ngày đầu tiên (D1)

Chậm nhất trước ngày nhận việc 5 ngày làm việc, HRBP kích hoạt phiếu hội nhập trên EKA Service Desk để Phòng IT cấp tài khoản `@ekatech.vn`, SSO, laptop tiêu chuẩn và phân quyền truy cập cơ bản; Phòng Hành chính chuẩn bị thẻ từ và vị trí ngồi; Bộ phận C&B hướng dẫn nộp hồ sơ nhân sự bản mềm và bản cứng.

Trước ngày làm việc đầu tiên, HRBP xác nhận đã ký Thỏa thuận bảo mật và chuyển giao quyền sở hữu trí tuệ (NDA & IP Assignment) theo `MGT-IP-001`. IT có thể chuẩn bị sẵn tài khoản trước ngày nhận việc và chỉ kích hoạt quyền truy cập nội bộ sau khi HRBP xác nhận. Vào Ngày 1, nhân viên ký Hợp đồng thử việc, nhận thiết bị và tham gia phiên định hướng tập trung 4 giờ cùng HRBP. Trong vòng **7 ngày làm việc đầu tiên**, nhân viên bắt buộc hoàn thành khóa đào tạo An toàn thông tin & Quy tắc sử dụng AI nội bộ trên hệ thống LMS trước khi IT Security mở quyền truy cập môi trường dữ liệu dự án.

Khóa An toàn thông tin & Quy tắc sử dụng AI nội bộ là `SEC-101`. Hạn 7 ngày làm việc áp dụng cho khóa này. Nhân viên mới hoàn thành `ETH-101` và `PRD-101` theo mốc 14 ngày làm việc của Sổ tay `GEN-HBK-001`; với `ETH-101` phải đáp ứng cả hạn tối đa 30 ngày lịch của `GEN-ETH-001`.

### 3.2 Chương trình Mentor Buddy bắt buộc trong 45 ngày đầu

Kể từ Phiên bản 2.0, Quản lý trực tiếp có trách nhiệm phân công một **Mentor Buddy** cho mỗi nhân viên mới chậm nhất trước ngày nhận việc 2 ngày làm việc. Mentor Buddy là nhân viên chính thức cùng bộ phận có thâm niên tối thiểu 6 tháng, điểm hiệu suất kỳ gần nhất từ mức 3 trở lên và không đảm nhận vai trò Quản lý trực tiếp của nhân viên mới.

Mentor Buddy bắt buộc đồng hành cùng nhân viên mới trong **45 ngày đầu tiên** với tần suất trao đổi 1:1 tối thiểu 2 lần/tuần trong 2 tuần đầu và 1 lần/tuần từ tuần 3 đến tuần 6. Nội dung đồng hành tập trung vào hướng dẫn quy trình nội bộ, kiến trúc hệ thống, công cụ giao tiếp và hòa nhập văn hóa. Mỗi Mentor Buddy hoàn tất đủ 45 ngày hỗ trợ kèm phản hồi tích cực từ nhân viên mới sẽ được cộng điểm đóng góp văn hóa trong kỳ đánh giá hiệu suất `HR-PRF-001`.

### 3.3 Lộ trình phản hồi ngày 15, đánh giá giữa kỳ ngày 30 và chốt ngày 53

Để phát hiện sớm chênh lệch kỳ vọng, HRBP tổ chức phiên phản hồi nhanh 15 phút vào ngày thứ 15 (Day-15 Pulse Check) với nhân viên mới. Đến ngày thứ 30, Quản lý trực tiếp và HRBP thực hiện phiên đánh giá giữa kỳ chính thức (Mid-Probation Review), rà soát tiến độ KPI 30–60 ngày và chất lượng phối hợp cùng Mentor Buddy.

Từ ngày 48 đến ngày 53, nhân viên tự đánh giá và Quản lý chấm điểm cuối kỳ thử việc theo 4 nhóm tiêu chí (Chuyên môn 40%, KPI 30%, Phối hợp & Văn hóa 15%, Tuân thủ bảo mật 15%), ngưỡng đạt tối thiểu 70/100 điểm. Hội đồng chốt kết quả vào ngày 53 để Bộ phận C&B phát hành Hợp đồng lao động xác định thời hạn 12 tháng vào ngày 60.

---

## 4. Bảng tổng hợp quy chuẩn hội nhập (Phiên bản 2.0)

| Hạng mục / Mốc | Quy định Phiên bản 2.0 (2026) | Đơn vị phụ trách | Kết quả xác nhận |
|---|---|---|---|
| Lương thử việc khối Kỹ thuật | 90% lương chính thức (60 ngày) | C&B / Tuyển dụng | Hợp đồng thử việc |
| Lương thử việc các khối khác | 85% lương chính thức (60 ngày) | C&B / Tuyển dụng | Hợp đồng thử việc |
| Phân công Mentor Buddy | Bắt buộc đồng hành 45 ngày đầu | Quản lý trực tiếp | Ghi nhận trên EKA HRM |
| Đào tạo An toàn thông tin & AI | Hoàn tất trong 7 ngày làm việc đầu | Nhân viên / IT Sec | Chứng chỉ LMS nội bộ |
| Phản hồi nhanh & Giữa kỳ | Check-in ngày 15 & Đánh giá ngày 30 | HRBP / Quản lý | Biên bản trên EKA HRM |
| Chốt kết quả & Ký HĐ chính thức | Hội đồng ngày 53, ký HĐ ngày 60 | Quản lý / C&B | Hợp đồng lao động 12 tháng |

---

## 5. Chuyển đổi chính thức và xử lý không đạt thử việc

Khi nhân viên đạt yêu cầu thử việc, Bộ phận C&B ký Hợp đồng lao động chính thức, thực hiện báo tăng bảo hiểm xã hội và mở khóa quỹ phép năm tích lũy theo `HR-LEAVE-007`. Trường hợp nhân viên không đạt yêu cầu, Quản lý trực tiếp phải cung cấp hồ sơ minh chứng từ đánh giá ngày 30 và báo cáo HRBP chậm nhất vào ngày 52. Thông báo chấm dứt Hợp đồng thử việc được gửi trước tối thiểu 3 ngày làm việc và quy trình thu hồi tài sản, khóa quyền truy cập được thực thi nghiêm ngặt theo `HR-OFF-001`.
```

## GEN-REM-001 · version 1

Nguồn: [general/GEN-REM-001.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/general/GEN-REM-001.md>)

content_sha256: `26b13525084c03881eb1b7d958559babfff4cde351ffc5770863f739db6535de`. Hash được tính trên toàn bộ bytes của file nguồn, gồm YAML, theo SHA-256.

```markdown
---
fixture_id: GEN-REM-001
title: "Remote Work, Ergonomics and Home-Office Stipend Guide"
language: en
group_slugs: ["all"]
version: 1
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# Remote Work, Ergonomics and Home-Office Stipend Guide

Document ID: `GEN-REM-001` | Version: `1.0` | Effective Date: `2026-01-01` | Owner: Workplace Operations & Information Security | Scope: All EKA Tech employees working remotely or in Hybrid-First schedules.

## 1. Purpose, Hybrid Alignment, and Eligibility

### 1.1 Purpose of This Guide

As EKA Tech operates under our Hybrid-First workplace model introduced in 2026 (aligned with Employee Handbook `GEN-HBK-001` v2.0), this guide defines the operational expectations, collaboration standards, physical ergonomics reimbursement program, and mandatory information-security controls for all employees performing work outside company offices.

### 1.2 Eligibility Criteria

- **Regular Full-Time Employees**: Eligible for up to 2 Work-From-Home (WFH) days per week and eligible for the one-time Home-Office Ergonomic Stipend immediately upon successfully completing the standard **60-day probation period**.
- **Probationary Employees and Interns**: Expected to work primarily on-site during their first 45 calendar days to accelerate onboarding and mentorship. From day 46 onward, direct managers may authorize up to 1 WFH day per week, but probationary hires are not eligible for the Home-Office Ergonomic Stipend until their regular employment contract takes effect.
- **Role-Specific Exceptions**: Certain on-site operational roles (such as Reception, Physical Security, and Hardware Lab Technicians) require physical presence and follow department-specific shift rosters rather than the standard hybrid WFH quota.

Company-issued or loaned equipment may be used for approved remote work during probation or an internship, subject to the applicable onboarding procedure. The $350 USD ergonomic stipend applies only once regular full-time employment takes effect after probation.

## 2. Core Collaboration Hours and Remote Availability

### 2.1 Mandatory Core Collaboration Hours

Effective remote collaboration relies on predictable synchronous overlap across engineering, product, and business units. All remote and hybrid employees must adhere to the following availability rules:

- **Core Collaboration Hours**: Every employee must be actively available online between **10:00 and 16:00 local office time (ICT / UTC+7)**, Monday through Friday (inclusive of a flexible 60-minute lunch break taken between 11:30 and 13:30).
- **Flexible Daily Window**: Employees may start their 8-hour workday any time between 08:00 and 10:00 local time and finish accordingly between 17:00 and 19:00, keeping their Google Calendar working hours updated accurately so teammates can schedule meetings respectfully.
- **Connectivity Baseline**: Remote workspaces must provide a reliable broadband Internet connection of at least **30 Mbps download and 10 Mbps upload** to support crisp video conferencing, screen sharing, and container image pulls. If a residential power or ISP outage persists for longer than 60 minutes during core hours, the employee must notify their manager via Slack mobile or SMS and relocate to the nearest EKA Tech office, move to an approved backup workspace, or log half-day personal leave.

### 2.2 Temporary Work-From-Abroad Policy

Regular employees in good performance standing (rating 3 or above) may request temporary remote work from another country or city outside their assigned office hub for up to **15 business days per calendar year** (maximum 10 consecutive business days per trip). Requests must be submitted via `EKA-HR` at least 15 business days in advance and require joint approval from the employee's Vice President (VP), Information Security (to confirm regional VPN compliance and sanctions clearance), and Finance/Tax (to prevent unintended corporate permanent-establishment or payroll tax exposure). Working from embargoed or high-risk jurisdictions is strictly prohibited.

## 3. Home-Office Ergonomic Stipend ($350 USD One-Time)

### 3.1 Stipend Amount, Timing, and Reimbursement Rules

To ensure every team member has a healthy, sustainable home workstation that prevents musculoskeletal strain, EKA Tech provides a **one-time $350 USD ergonomic home-office stipend** (reimbursed in VND at the Vietcombank selling exchange rate on the expense submission date, or in USD for international payroll personnel) to every regular full-time employee after completing probation.

- **Claim Window**: Newly confirmed regular employees must purchase eligible items and submit their expense claim (`EXP-WFA`) on `EKA-Finance` within **90 calendar days** of passing probation (existing regular employees hired prior to 2026 who have never previously claimed a home-office allowance have until June 30, 2026 to claim). Unused balances expire after the 90-day claim window and cannot be redeemed as cash.
- **Documentation Required**: Itemized commercial invoices or official e-commerce receipts showing vendor name, purchase date, product description, and price paid. Multiple receipts may be combined into up to two claims totaling no more than $350 USD.
- **Ownership and Tax Treatment**: Items purchased with the $350 USD stipend belong to the employee personally and do not need to be returned upon resignation, provided the employee remains employed for at least 6 months following reimbursement (employees departing voluntarily within 6 months of reimbursement refund 50% of the claimed amount via final payroll settlement). Tax withholding applies in accordance with prevailing local personal income tax rules.

### 3.2 Eligible vs. Ineligible Expense Matrix

| Category | Eligible for $350 USD Stipend (Approved) | Ineligible for Stipend (Excluded) |
| :--- | :--- | :--- |
| Seating & Desks | Ergonomic office chair with lumbar support, sit-stand desk converter, compact work desk, ergonomic footrest | Living room sofas, dining tables, decorative shelving, beds, carpets, or home renovation work |
| Displays & Mounts | External monitor (24–32 inch), dual-monitor VESA arm, laptop riser/stand, docking station or USB-C hub | Television sets, gaming projectors, personal tablets, smartphones, or gaming consoles |
| Input & Audio | Ergonomic mechanical/split keyboard, vertical or ergonomic mouse, wrist rest, noise-canceling headset, HD webcam | Gaming controllers, Hi-Fi home theater speakers, musical instruments, or personal smartwatch accessories |
| Lighting & Power | LED desk task lamp, monitor light bar, surge-protected power strip, compact UPS battery backup | General household lighting fixtures, decorative neon signs, air conditioners, or smart home hubs |
| Utilities & Services | None (stipend covers physical ergonomic hardware only) | Monthly residential Internet bills, electricity bills, co-working memberships, coffee, or snacks |

### 3.3 Worked Example of Stipend Reimbursement

After passing her 60-day probation on March 15, 2026, a Data Analyst purchases an ergonomic mesh office chair ($190 USD), a USB-C docking station ($65 USD), an aluminum laptop stand ($35 USD), and a monitor light bar ($40 USD), plus a decorative floor plant ($25 USD). The eligible hardware total is `$190 + $65 + $35 + $40 = $330 USD`, which falls cleanly within the $350 USD cap. The $25 USD decorative plant is rejected as ineligible decor. The analyst uploads the itemized receipts on `EKA-Finance` on April 10, 2026 (within the 90-day window) and receives the VND equivalent of $330 USD in the April payroll cycle.

## 4. Ergonomic Workstation Setup Checklist

### 4.1 Recommended Physical Ergonomics Standards

Employees should configure their home workstation according to the following evidence-based ergonomics guidelines to minimize neck, wrist, and eye fatigue:

1. **Screen Position**: Place the top edge of the primary monitor at or slightly below eye level, positioned approximately an arm's length (50–70 cm) away, perpendicular to windows to prevent screen glare.
2. **Seated Posture**: Adjust chair height so feet rest flat on the floor (or on a footrest) with knees bent at roughly 90 degrees and lower back firmly supported by the lumbar curve.
3. **Keyboard and Mouse Alignment**: Keep elbows close to the torso bent between 90 and 100 degrees, with wrists neutral rather than bent upward or pressed sharply against a hard desk edge.
4. **Micro-Breaks (20-20-20 Rule)**: Every 20 minutes, look at an object at least 20 feet (6 meters) away for 20 seconds, and stand up to stretch for 5 minutes every hour.

## 5. Mandatory Remote Information Security Controls

### 5.1 VPN Requirement on Public and Untrusted Networks

Working outside the corporate office perimeter introduces heightened network interception and shoulder-surfing risks. All employees working remotely must comply strictly with the following security controls:

- **Mandatory VPN (`EKA-WireGuard`)**: Activating the company-managed VPN client **`EKA-WireGuard`** is **strictly mandatory** whenever connecting to any public, hotel, airport, co-working space, or untrusted Wi-Fi network—and required at all times when accessing internal staging environments, production infrastructure, source code repositories, or customer data stores, even from home networks.
- **Approved SaaS on a Trusted Home Network**: Routine approved SaaS can be accessed without the VPN from a trusted home network unless the service has a separate access control.
- **Home Router Hygiene**: Home Wi-Fi networks used for work must employ WPA2-AES or WPA3 encryption with a strong unique passphrase (minimum 12 characters) and must not use factory-default router administrator credentials.
- **Visual Privacy in Shared Spaces**: When working temporarily from cafés, lounges, or transit hubs, employees must attach a physical privacy screen filter (available free of charge from Workplace Ops), sit with their backs to a wall where feasible, and never conduct confidential voice calls discussing customer names, unreleased features, or financial data where bystanders can overhear.
- **Physical Device Security**: In accordance with IT Policy `GEN-IT-001` v2.0, laptops must lock automatically within 5 minutes of inactivity, must never be left unattended in public venues or parked vehicles, and must never be shared with family members or roommates for personal browsing.

### 5.2 Incident Escalation While Working Remotely

If an employee working remotely experiences suspected phishing, unauthorized account alerts, unusual laptop behavior, or device theft, they must immediately disconnect from Wi-Fi if malware is suspected and contact the 24/7 IT & Security Incident line (`ext. 4111`, `#it-emergency-p1`, or `security@ekatech.example.com`) within 2 hours so responders can initiate P1 containment within the 30-minute SLA.
```