# G5 · Thu hồi tài sản, quyền truy cập, NDA và IP

Cập nhật sau xác nhận: người dùng đã duyệt nghiệp vụ G5.1–G5.7 có các điều kiện được áp dụng ở [hồ sơ G5 sau cập nhật](human-review-g5-applied.md). Nội dung, metadata và toàn văn bên dưới là snapshot đề xuất trước xác nhận, được giữ để truy vết, không phải toàn văn mới nhất. Human Review chính thức vẫn chờ.

Ngày 2026-12-08. Phạm vi là đối chiếu các quy tắc trong corpus giả lập. Đây là hồ sơ duyệt nghiệp vụ, chưa phải Human Review toàn văn. Bản trước lấy commit 291b5d3, bản sau là workspace hiện tại. Không thay đổi bốn nguồn G5 trong lượt lập hồ sơ này. Các phương án G5.1–G5.3 đã tồn tại trong bản sửa đang chờ duyệt. G5.4–G5.7 là diễn giải/đề xuất bổ sung do đối chiếu, chưa tự áp dụng. Chỉ ghi review_log sau xác nhận toàn văn/evidence cuối cùng.

## G5.1 · Hai hạn bàn giao tài sản theo loại thiết bị

**Trước sửa:** GEN-IT v2 §4.2 yêu cầu laptop, sạc, khóa FIDO2 chậm nhất 16:00. HR-OFF §4.1 yêu cầu toàn bộ tài sản trước 16:30, tạo hai hạn khác nhau cho cùng ba loại thiết bị.

**Sau sửa đang trình:** laptop + sạc gốc + khóa FIDO2 (gồm YubiKey) giao IT Support chậm nhất 16:00 ngày cuối, theo GEN-IT. Các tài sản còn lại như màn hình, thiết bị kiểm thử, thẻ nhân viên/tòa nhà/gửi xe trả trước 16:30. Ký Clearance Form theo bộ phận phụ trách. GEN-IT dẫn rõ quy tắc này cũng áp dụng trong HR-OFF.

**Lý do:** chọn chính sách IT chuyên biệt cho ba thiết bị, giữ quy trình Hành chính cho tài sản khác.

**Biên cần giữ:** 16:00 là hợp lệ cho nhóm thứ nhất. 16:30 không hợp lệ cho tài sản còn lại vì văn bản ghi “trước 16:30”. Không đổi “trước” thành “chậm nhất” trong gold. Thời điểm nghiệm thu công việc 15:00 khác thời điểm bàn giao thiết bị và khác thời điểm tắt quyền sau giờ làm.

**Proposed decision:** accept phương án, severity medium, cần người dùng xác nhận nghiệp vụ. Benchmark: dev-022, dev-mt-04:2. Khi duyệt equivalent evidence, GEN-IT chỉ hỗ trợ phần deadline ba thiết bị, không đủ toàn câu có deadline tài sản khác.

## G5.2 · Giới hạn bồi thường mất thiết bị IT theo chính sách chuyên biệt

**Trước sửa:** HR-OFF yêu cầu bồi hoàn hư hỏng/mất mát ngoài hao mòn theo giá trị khấu hao còn lại. GEN-IT v2 §4.2 nêu mức tối đa 30% giá trị còn lại, khấu hao tuyến tính 36 tháng.

**Sau sửa đang trình:** mất thiết bị IT thuộc GEN-IT áp dụng trần 30% giá trị còn lại theo khấu hao 36 tháng. Với tài sản ngoài phạm vi quy định riêng, tiếp tục áp quy tắc bồi hoàn giá trị còn lại trong HR-OFF. Không tự mở trần mất thiết bị sang mọi hư hỏng hoặc mọi tài sản.

**Lý do:** không để quy định chung vô hiệu hóa giới hạn chuyên biệt. Ví dụ giá trị còn lại 10 triệu thì trần là 3 triệu, không phải 30% nguyên giá hoặc mặc định bồi thường đủ 10 triệu. 36 tháng đổi máy/khấu hao khác giá thanh lý 20% nguyên giá ở GEN-IT §2.2, các phần trăm có mẫu số và mục đích khác nhau.

**Proposed decision:** accept phương án, severity medium, cần xác nhận nghiệp vụ. Benchmark: test-027, test-057 kiểm chu kỳ hiện hành 36 tháng. Chưa có QA dương hiện tại hỏi tính tiền bồi thường. Không tự tạo benchmark mới hoặc chuyển facts dev/test.

## G5.3 · NDA/IP trước ngày đầu và trước mọi truy cập nội bộ sớm hơn

**Trước sửa:** MGT-IP yêu cầu mọi nhân sự/nhà thầu ký trước ngày làm việc đầu tiên. HR-ONB-002 chỉ ghi ký trước khi nhận tài liệu, có thể bị hiểu là nhận việc trước rồi mới ký nếu chưa nhận tài liệu.

**Sau sửa đang trình:** áp dụng cả nhân viên thử việc, thực tập sinh và cộng tác viên. HR xác nhận chữ ký trước ngày làm việc đầu tiên, đồng thời trước khi giao tài liệu hoặc bật quyền nếu sự kiện đó diễn ra sớm hơn. Chuẩn bị tài khoản không đồng nghĩa bật quyền. HR-ONB-001 §3.1 thuộc G2 cùng quy tắc này.

**Lý do:** đóng khoảng trống giữa bắt đầu làm việc, nhận tài liệu và activation. Không mở cả MGT-IP management cho HR. Chỉ đồng bộ facts NDA cần thiết vào quy trình onboarding hr.

**Proposed decision:** accept phương án, severity high, cần xác nhận nghiệp vụ. Benchmark: test-042. Primary HR-ONB-002 vẫn hợp lệ với employee_hr. HR-ONB-001 có nguyên tắc chung về NDA, còn MGT-IP chỉ được dùng nếu principal có management. Khi bổ sung equivalent, phải giữ điều kiện loại đối tượng contractor/intern và principal, không tự thêm cả MGT-IP cho employee_hr.

## G5.4 · Thu hồi quyền: 2 giờ thường lệ, 30 phút khẩn cấp, audit 4 giờ

**Điều khoản hiện tại:** HR-OFF §4.2 thu hồi thường lệ trong 2 giờ tính từ giờ kết thúc làm việc thực tế, 19:30 chỉ là ví dụ khi kết thúc 17:30. Chấm dứt không tự nguyện do kỷ luật/vi phạm bảo mật/rủi ro xung đột có luồng thu hồi khẩn cấp trong 30 phút ngay trước hoặc đồng thời công bố quyết định. MGT-IP §5 có tiêu chí audit đã khóa tài khoản nghỉ việc trong 4 giờ.

**Đề xuất làm rõ:** 4 giờ là kiểm tra hậu kiểm, không kéo dài SLA vận hành 2 giờ hoặc 30 phút. Không cho phép trì hoãn vì đã đạt ngưỡng audit. Đề xuất viết rõ thu hồi khẩn cấp hoàn tất trước hoặc đồng thời công bố quyết định, cửa sổ thực hiện tối đa 30 phút, không được hiểu là cho chờ thêm 30 phút sau công bố. Không dùng giờ bàn giao máy 16:00 làm điểm bắt đầu tính 2 giờ. Không dùng 19:30 làm deadline cố định cho mọi ca linh hoạt. Với trường hợp khẩn cấp, xử lý truy cập bám quyết định, không đợi hết ngày làm hoặc hoàn tất Clearance.

**Proposed decision:** accept diễn giải và bổ sung câu liên kết vào MGT-IP/HR-OFF khi người dùng đồng ý, severity medium, chưa sửa nguồn G5.

**Benchmark cần làm rõ câu hỏi:** dev-008 và dev-022 hiện chỉ ghi nhân viên nghỉ việc nhưng gold dùng SLA 2 giờ. Đề xuất thêm “nghỉ việc tự nguyện theo quy trình thông thường” để không bị hiểu gồm luồng vi phạm bảo mật 30 phút. Bản draft đầy đủ nằm trong phụ lục. dev-mt-04:1 đã ghi tự nguyện và :2 đã có vi phạm bảo mật, giữ phân biệt này. Không đổi family/split.

## G5.5 · BYOD của cộng tác viên phải tuân thủ IT Security

**Điểm chưa rõ — severity high:** HR-ONB-002 §3.2 cấp VPN/quyền sandbox theo least privilege, bảng §4 cho cộng tác viên dùng BYOD kiểm soát hoặc máy mượn. GEN-IT v2 §5.2 cấm máy tính cá nhân truy cập VPN, repo, prod trong mọi trường hợp. Không có ngoại lệ contractor được duyệt trong corpus. BYOD chưa chắc trực tiếp phủ định GEN-IT nếu chỉ dùng SaaS, nhưng phạm vi trong bảng onboarding dễ bị hiểu quá rộng.

**Proposed decision:** revise để nói rõ trong HR-ONB-002: “Thiết bị cá nhân chỉ dùng ứng dụng đã được phê duyệt trong phạm vi GEN-IT-001 v2.0. Truy cập VPN hoặc kho mã nguồn thử nghiệm phải dùng thiết bị do công ty cấp hoặc cho mượn, đã đáp ứng mã hóa, MDM/EDR và MFA theo GEN-IT, và được cấp quyền. Cộng tác viên/thực tập sinh không được dùng production hoặc kho tài liệu mật.” Không cấp ngoại lệ BYOD VPN. Cần người dùng xác nhận nghiệp vụ trước khi áp dụng.

**Benchmark:** dev-007 và dev-mt-04:3 về suffix/TTL vẫn giữ đáp án. Không suy diễn được cấp VPN là được dùng máy cá nhân. Chưa có benchmark dương hỏi riêng BYOD contractor, không tự tăng số câu.

## G5.6 · Quy trình nghỉ gấp chưa thể đáp ứng mọi mốc chuẩn

**Điểm cần quyết định — severity medium:** HR-OFF §2.1 cho thử việc báo trước tối thiểu 3 ngày làm việc, §3.1 yêu cầu chứng từ/tạm ứng gửi Kế toán trước ngày cuối ít nhất 5 ngày làm việc, §4.2 thông báo IT trước 3 ngày, §3.2 exit interview trước 2 ngày. Quy trình cũng bao gồm chấm dứt khẩn cấp ngay lúc công bố. Với việc nghỉ được quyết định chỉ trước 3 ngày hoặc ngay lập tức, các mốc chuẩn 5/3/2 ngày không thể đồng thời đáp ứng.

**Proposed decision:** revise: giữ mốc chuẩn cho nghỉ thông thường đủ thời gian. Với nghỉ thử việc hoặc khẩn cấp không đủ thời gian, HRBP kích hoạt luồng bàn giao rút gọn có log, xử lý chứng từ/tạm ứng ngay khi nhận thông báo, chuyển phần chưa xong sang đối soát cuối. Không trì hoãn thu hồi truy cập khẩn cấp, không tự kéo dài hạn quyết toán 14 ngày làm việc tính từ chấm dứt. Cần người dùng xác nhận diễn đạt trước khi áp dụng.

**Benchmark:** dev-008/dev-022/dev-mt-04 cần giữ rõ tình huống. Không sửa câu 45 ngày báo trước test-036 dựa trên luồng thử việc. dev-023/HR-ONB-002 10 ngày quyết toán là loại hợp đồng khác, không tự đổi thành 14.

## G5.7 · Hợp đồng 3–6 tháng và thời hạn IAM tối đa 90 ngày

**Điều khoản hiện tại:** HR-ONB-002 hợp đồng chuẩn 3–6 tháng, một lần gia hạn tối đa 3 tháng, trên 9 tháng liên tục cần rà soát chuyển đổi/kết thúc. IAM mặc định tối đa 90 ngày, nhắc ngày 83, khóa 18:00 ngày 90 nếu không có phiếu gia hạn trước ngày 90, tài khoản bị thu hồi trong ngày làm việc cuối.

**Điểm cần làm rõ — severity medium:** 3 tháng lịch không luôn bằng 90 ngày. Hợp đồng có thể kết thúc trước hoặc sau TTL tài khoản. “Tối đa 90” cũng cho phép kỳ cấp quyền ngắn hơn, khi đó nhắc ngày 83 không bảo đảm báo trước hết hạn. Bản hiện tại chưa nói rõ mốc bắt đầu đếm TTL hoặc nộp yêu cầu có đồng nghĩa tự gia hạn hay không.

**Proposed decision:** revise có kiểm soát: TTL tính từ lúc kích hoạt quyền, mỗi lần cấp/gia hạn không quá 90 ngày và không vượt thời điểm kết thúc hợp đồng/quyết định thu hồi. Nhắc trước hạn thực tế 7 ngày, nếu kỳ cấp ngắn hơn 7 ngày thì nhắc ngay khi cấp, không bỏ qua thông báo. Mốc ngày 83 và 18:00 ngày 90 giữ làm ví dụ kỳ chuẩn 90 ngày; không dùng ví dụ để vượt expiry thực tế. Gia hạn phải được phê duyệt, phiếu đề nghị riêng lẻ không tự gia hạn. Đề xuất luồng cụ thể để người dùng duyệt: Quản lý dự án đề nghị, HR xác nhận hiệu lực hợp đồng, IT Security phê duyệt phạm vi quyền và thời hạn theo least privilege, IT/IAM thực hiện và lưu log. Đây là phân công đề xuất, chưa áp dụng vào source, người dùng có thể revise cấp phê duyệt này.

**Benchmark:** dev-007/dev-mt-04:3 vẫn có max 90 ngày. dev-023 giữ mốc tổng kết trước 15 ngày làm việc và quyết toán 10 ngày sau đủ biên bản. Một lần gia hạn ≤3 tháng không được suy ra thêm 90 ngày truy cập tự động.

## Tổng hợp các biên số và thời gian

| Biên | Kết luận cần bảo toàn |
| --- | --- |
| Laptop/FIDO2 đúng 16:00 | Trong hạn, tài sản khác phải trước 16:30. |
| Kết thúc ca 17:30 | Deadline 2 giờ tương ứng 19:30, chỉ cho luồng thường lệ. |
| Kết thúc ca 19:00 | Luồng thường lệ 2 giờ tương ứng 21:00, không mặc định 19:30. |
| Thu hồi khẩn cấp 30 phút | Khác SLA IT phản hồi P1 30 phút dù cùng con số, khác sự kiện bắt đầu. |
| IT P1 30 phút / xử lý mục tiêu 4 giờ | Không hoán đổi response SLA và target resolution. |
| 2 giờ báo mất thiết bị / 24 giờ nộp biên bản | Hai nghĩa vụ khác nhau, không lấy mốc audit 4 giờ để nới. |
| Bồi thường tối đa 30% | Tính trên giá trị còn lại, không phải nguyên giá hoặc giá thanh lý 20%. |
| Khấu hao 36 tháng / đổi máy 3 năm | Bản v2 đang hiệu lực. Không lấy 24 tháng của v1 làm hiện hành. |
| Hợp đồng 3–6 tháng + gia hạn ≤3 tháng một lần | Chuẩn tối đa 9 tháng. Không coi yêu cầu rà soát >9 tháng là giấy phép tự gia hạn lần hai. |
| IAM tối đa 90 ngày, nhắc 7 ngày | Phải chốt mốc expiry thực tế theo G5.7, không đổi tháng lịch thành ngày cố định. |
| Chuyển chính thức từ 85/100 | 85 được tính đạt ngưỡng đề xuất, chưa tự có headcount/offer. |
| Khoản chi đúng 2.000.000 VND/lần | Thuộc điều khoản khấu trừ 10% từ 2 triệu trong dữ liệu mẫu. Không tự áp cho khoản nhỏ hơn hoặc gom theo tháng. |
| HĐ xác định 12–36 tháng, không xác định, thử việc | 30 ngày lịch / 45 ngày lịch / 3 ngày làm việc. Corpus không nêu trường hợp HĐ <12 tháng tại điều khoản này, không tự gán 30 ngày cho trường hợp ngoài phạm vi. |
| Quyết toán 14 ngày / contractor 10 ngày | Mốc gốc lần lượt ngày chấm dứt / lúc đủ biên bản đã ký. Không chỉ so sánh 14 và 10 mà bỏ loại hợp đồng và trigger. |
| 10 ngày làm việc audit / 24 giờ đổi phòng ban | Hai kiểm soát khác nhau. Hạn hoàn thành audit không cho phép trì hoãn thu hồi quyền. |

## ACL và equivalent evidence trong G5

- GEN-IT all đã có deadline 16:00/trần 30% trước sửa. HR-OFF hr chép lại không làm mở thêm thông tin ra all. MGT-IP management đưa facts NDA cần thiết vào HR onboarding hr, cần duyệt chia sẻ chọn lọc, không đổi ACL toàn tài liệu.
- dev-022/dev-mt-04:2 có principal employee_hr nên đọc được cả GEN-IT và HR-OFF. Có thể dùng GEN-IT hỗ trợ phần deadline thiết bị, không dùng thay phần deadline tài sản khác hoặc toàn bộ câu.
- test-042 employee_hr không đọc MGT-IP management, nên không map MGT-IP dù văn bản đủ facts về loại đối tượng. HR-ONB-002 vẫn là nguồn chính. HR-ONB-001 có quy tắc NDA nhưng chủ yếu cho full-time, không tự coi đủ mọi điều kiện contractor khi thêm alternative.
- test-057 employee_general chỉ dùng GEN-IT all, không thêm HR-OFF hr dù khấu hao 36 tháng trùng nhau.
- Chưa thấy G5 làm một negative hiện tại thành câu có đủ đáp án. test-mt-13:2 vẫn không truy cập được salary bands. Quyền lấy tài liệu khác không được suy ra từ việc có NDA.
- Các alternative G5 mới ở mức ứng viên chờ quyết định nghiệp vụ G5 và review span, chưa thêm vào pending gold để tránh gắn nhãn sufficient quá sớm.

## Metadata, ACL và content_sha256 toàn văn hiện tại

| ID | Version | ACL | Language | Effective date | Format | content_sha256 |
| --- | --- | --- | --- | --- | --- | --- |
| GEN-IT-001 | 2 | ["all"] | vi | "2026-01-01" | txt | c0a85d36f9277f50b3eaab431f899436f719bae8adc34da4b07f2363187f662c |
| HR-OFF-001 | 1 | ["hr"] | vi | "2026-01-01" | pdf | de9865402e5c8833639c85140319952289e2117a0ffd0d31f04ccb99326f58bd |
| HR-ONB-002 | 1 | ["hr"] | vi | "2026-01-01" | docx | 297fa4be91afc27e1b262561b8a423d308e2693819678a5265ef9de8c3cc2ac4 |
| MGT-IP-001 | 1 | ["management"] | vi | "2026-01-01" | docx | 0851b887c1d994820cebac7d3addcb8c84bb1bee25c240d0e4e5f57a65d10ea6 |

## Diff đầy đủ và toàn văn hiện tại

### GEN-IT-001_v2

Nguồn: [GEN-IT-001_v2.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/general/GEN-IT-001_v2.md>).

SHA-256 trước tại 291b5d3: `d6da418479e2749a107ab9fe1902b68c80c72efca1cfc5938784e5d38e8b9ed2`. SHA-256 hiện tại: `c0a85d36f9277f50b3eaab431f899436f719bae8adc34da4b07f2363187f662c`.

```diff
diff --git a/data/synthetic/sources/general/GEN-IT-001_v2.md b/data/synthetic/sources/general/GEN-IT-001_v2.md
index 1f45823..7d5761f 100644
--- a/data/synthetic/sources/general/GEN-IT-001_v2.md
+++ b/data/synthetic/sources/general/GEN-IT-001_v2.md
@@ -73,7 +73,7 @@ Lúc 10:15 Thứ Năm, một nhân viên báo mất ba lô chứa laptop công t
 ### 4.2 Cấu hình bảo mật đầu cuối và khấu hao mới
 
 1. Bắt buộc bật FileVault/BitLocker, MDM và EDR để kết nối VPN `EKA-WireGuard`. Tự động khóa màn hình được cưỡng chế ở mức tối đa **05 phút** không thao tác; bản vá hệ điều hành nghiêm trọng phải cài trong vòng 07 ngày (sau 07 ngày, MDM tự động khởi động lại máy ngoài khung giờ lõi 10:00–16:00).
-2. Mất thiết bị phải báo trong **02 giờ** qua `ext. 4111` hoặc `#it-emergency-p1` và nộp biên bản công an trong 24 giờ. Mức bồi thường tối đa 30% giá trị còn lại áp dụng theo chu kỳ khấu hao tuyến tính mới **36 tháng**. Khi nghỉ việc, bàn giao đủ laptop, sạc và khóa FIDO2 chậm nhất 16:00 ngày làm việc cuối cùng.
+2. Mất thiết bị phải báo trong **02 giờ** qua `ext. 4111` hoặc `#it-emergency-p1` và nộp biên bản công an trong 24 giờ. Mức bồi thường tối đa 30% giá trị còn lại áp dụng theo chu kỳ khấu hao tuyến tính mới **36 tháng**. Khi nghỉ việc, bàn giao đủ laptop, sạc và khóa FIDO2 chậm nhất 16:00 ngày làm việc cuối cùng. Hạn bàn giao ba loại thiết bị này và giới hạn bồi thường mất thiết bị IT tại mục này được áp dụng trong quy trình `HR-OFF-001`.
 
 ## 5. Quản lý bản quyền phần mềm, công cụ AI và BYOD năm 2026
```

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

SHA-256 trước tại 291b5d3: `e6d4727d13fa9760f76b908716dd11bd51cae2a5eb135e16f5e5172bb76705ba`. SHA-256 hiện tại: `de9865402e5c8833639c85140319952289e2117a0ffd0d31f04ccb99326f58bd`.

```diff
diff --git a/data/synthetic/sources/hr/HR-OFF-001.md b/data/synthetic/sources/hr/HR-OFF-001.md
index 12ac0f0..510929d 100644
--- a/data/synthetic/sources/hr/HR-OFF-001.md
+++ b/data/synthetic/sources/hr/HR-OFF-001.md
@@ -71,7 +71,7 @@ Chậm nhất 2 ngày trước ngày nghỉ chính thức, HRBP tổ chức bu
 
 ### 4.1 Thu hồi tài sản vật lý
 
-Trước 16:30 ngày làm việc cuối cùng, nhân viên hoàn trả toàn bộ tài sản cấp phát tại quầy IT Support và Hành chính gồm: laptop cùng bộ sạc gốc, màn hình phụ, khóa bảo mật YubiKey, thiết bị kiểm thử, thẻ nhân viên, thẻ từ tòa nhà và thẻ gửi xe. Bộ phận IT kiểm tra tình trạng và ký xác nhận trên Clearance Form; hư hỏng hoặc mất mát ngoài hao mòn tự nhiên được bồi hoàn theo giá trị khấu hao còn lại.
+Nhân viên hoàn trả laptop, bộ sạc gốc và khóa bảo mật FIDO2 (gồm YubiKey) cho IT Support chậm nhất 16:00 ngày làm việc cuối cùng theo `GEN-IT-001` v2.0. Trước 16:30 cùng ngày, nhân viên hoàn trả các tài sản cấp phát còn lại tại IT Support hoặc Hành chính, gồm màn hình phụ, thiết bị kiểm thử, thẻ nhân viên, thẻ từ tòa nhà và thẻ gửi xe. Bộ phận phụ trách kiểm tra tình trạng và ký xác nhận trên Clearance Form. Mất thiết bị IT thuộc `GEN-IT-001` v2.0 áp dụng mức bồi thường tối đa 30% giá trị còn lại theo khấu hao tuyến tính 36 tháng. Đối với tài sản ngoài phạm vi quy định riêng, hư hỏng hoặc mất mát ngoài hao mòn tự nhiên được bồi hoàn theo giá trị khấu hao còn lại.
 
 ### 4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ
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

### 3.2 Phỏng vấn nghỉ việc (Exit Interview)

Chậm nhất 2 ngày trước ngày nghỉ chính thức, HRBP tổ chức buổi Phỏng vấn nghỉ việc (30–45 phút) với nhân viên nghỉ tự nguyện để ghi nhận lý do rời đi và góp ý cải thiện môi trường làm việc. Dữ liệu cá nhân được bảo mật trong Phòng Nhân sự và chỉ tổng hợp ẩn danh gửi Ban Giám đốc theo quý.

---

## 4. Thu hồi tài sản vật lý và thu hồi quyền truy cập hệ thống

### 4.1 Thu hồi tài sản vật lý

Nhân viên hoàn trả laptop, bộ sạc gốc và khóa bảo mật FIDO2 (gồm YubiKey) cho IT Support chậm nhất 16:00 ngày làm việc cuối cùng theo `GEN-IT-001` v2.0. Trước 16:30 cùng ngày, nhân viên hoàn trả các tài sản cấp phát còn lại tại IT Support hoặc Hành chính, gồm màn hình phụ, thiết bị kiểm thử, thẻ nhân viên, thẻ từ tòa nhà và thẻ gửi xe. Bộ phận phụ trách kiểm tra tình trạng và ký xác nhận trên Clearance Form. Mất thiết bị IT thuộc `GEN-IT-001` v2.0 áp dụng mức bồi thường tối đa 30% giá trị còn lại theo khấu hao tuyến tính 36 tháng. Đối với tài sản ngoài phạm vi quy định riêng, hư hỏng hoặc mất mát ngoài hao mòn tự nhiên được bồi hoàn theo giá trị khấu hao còn lại.

### 4.2 Cam kết thời hạn thu hồi quyền truy cập hệ thống trong 2 giờ

An toàn thông tin trong quá trình nghỉ việc là yêu cầu kiểm soát trọng yếu hàng đầu tại EKA Tech. Ngay khi nhận phiếu thông báo nghỉ việc từ HRBP (tối thiểu trước ngày nghỉ 3 ngày làm việc), Bộ phận IT Security lên lịch tự động hóa việc vô hiệu hóa danh tính số.

Theo quy chuẩn bắt buộc của quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống trong vòng 2 giờ kể từ thời điểm kết thúc giờ làm việc cuối cùng của nhân viên (mặc định hoàn tất trước 19:30 cùng ngày nếu giờ làm việc kết thúc lúc 17:30). Phạm vi thu hồi bao gồm: tài khoản định danh SSO, email doanh nghiệp `@ekatech.vn`, Slack/Google Workspace, kết nối VPN, quyền truy cập kho mã nguồn Git, hạ tầng đám mây AWS/GCP, cơ sở dữ liệu nội bộ, công cụ quản trị khách hàng và thẻ từ ra vào văn phòng.

Đối với trường hợp chấm dứt hợp đồng không tự nguyện (kỷ luật sa thải, vi phạm bảo mật hoặc chấm dứt do rủi ro xung đột lợi ích), HRBP phối hợp trực tiếp với IT Security thực hiện **thu hồi quyền truy cập khẩn cấp ngay lập tức trong vòng 30 phút** ngay trước hoặc đồng thời với thời điểm công bố quyết định chấm dứt hợp đồng. Phòng IT lưu trữ nhật ký thu hồi (revocation audit log) gắn với mã hồ sơ nhân sự để phục vụ kiểm toán bảo mật định kỳ.

---

## 5. Thanh toán quyết toán cuối cùng và trả hồ sơ bảo hiểm

### 5.1 Thành phần quyết toán và thời hạn chi trả 14 ngày làm việc

Sau khi nhân viên hoàn tất Phiếu Clearance Form với đầy đủ xác nhận của Quản lý trực tiếp, Phòng IT, Phòng Hành chính và Phòng Kế toán, Bộ phận C&B thực hiện tính toán bảng quyết toán cuối cùng gửi nhân viên đối chiếu qua email cá nhân. Bảng quyết toán bao gồm: tiền lương cho số ngày công thực tế đến ngày làm việc cuối cùng, khoản tiền thanh toán phép năm chưa sử dụng trong năm hiện hành theo quy định `HR-LEAVE-007`, các khoản thưởng đã đến kỳ chốt (nếu đủ điều kiện), trừ các khoản thuế thu nhập cá nhân, bảo hiểm xã hội bắt buộc, khoản tạm ứng chưa hoàn ứng hoặc khoản hoàn trả chi phí đào tạo còn hiệu lực cam kết theo chính sách `HR-TRN-001` (nếu có).

EKA Tech cam kết **hoàn tất thanh toán toàn bộ khoản quyết toán cuối cùng trong vòng 14 ngày làm việc** kể từ ngày chấm dứt hợp đồng lao động chính thức, chuyển khoản trực tiếp vào tài khoản ngân hàng đã đăng ký của nhân viên.

### 5.2 Trả sổ bảo hiểm xã hội, chứng từ thuế và bảo mật sau nghỉ việc

Bộ phận C&B bàn giao Quyết định chấm dứt hợp đồng lao động bản gốc, tờ rời bảo hiểm xã hội đã chốt và Chứng từ khấu trừ thuế thu nhập cá nhân chậm nhất trong vòng 20 ngày làm việc. Trước khi rời công ty, nhân viên ký văn bản nhắc lại nghĩa vụ bảo mật (Post-Employment NDA Reminder), cam kết không sao chép hay lưu giữ mã nguồn, dữ liệu khách hàng hoặc tài liệu mật của EKA Tech. Toàn bộ hồ sơ nghỉ việc được lưu trữ tối thiểu 5 năm.
```

### HR-ONB-002

Nguồn: [HR-ONB-002.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/hr/HR-ONB-002.md>).

SHA-256 trước tại 291b5d3: `e99bd28106b044615e2f92b3c3957d95fbcf5291705c14ee90d1836b4336a193`. SHA-256 hiện tại: `297fa4be91afc27e1b262561b8a423d308e2693819678a5265ef9de8c3cc2ac4`.

```diff
diff --git a/data/synthetic/sources/hr/HR-ONB-002.md b/data/synthetic/sources/hr/HR-ONB-002.md
index 68cff7c..1b482db 100644
--- a/data/synthetic/sources/hr/HR-ONB-002.md
+++ b/data/synthetic/sources/hr/HR-ONB-002.md
@@ -54,6 +54,8 @@ Thù lao cộng tác viên được thanh toán theo sản phẩm nghiệm thu h
 
 Trước ngày bắt đầu công việc tối thiểu 3 ngày làm việc, Quản lý dự án gửi phiếu đề xuất tiếp nhận trên hệ thống EKA HRM kèm bản mô tả phạm vi công việc (Statement of Work) hoặc Đề cương thực tập. Nhân sự tiếp nhận phải hoàn tất hồ sơ gồm bản sao CCCD, giấy giới thiệu của trường (đối với thực tập sinh), mã số thuế cá nhân, số tài khoản ngân hàng và ký kết **Thỏa thuận bảo mật thông tin và sở hữu trí tuệ (NDA & IP Assignment)** trước khi nhận bất kỳ tài liệu nội bộ nào.
 
+Theo `MGT-IP-001`, NDA & IP Assignment phải hoàn tất trước ngày bắt đầu làm việc, đồng thời trước khi giao tài liệu nội bộ hoặc kích hoạt quyền truy cập nếu các bước đó diễn ra sớm hơn.
+
 ### 3.2 Quy định cấp phát thiết bị và tài khoản giới hạn 90 ngày
 
 Nhằm giảm thiểu rủi ro rò rỉ dữ liệu doanh nghiệp, mọi cộng tác viên và thực tập sinh đều được cấp tài khoản công nghệ thông tin tách biệt theo nguyên tắc đặc quyền tối thiểu (least privilege). Cụ thể, tài khoản email đối tác gắn hậu tố `@contractor.ekatech.vn` (hiển thị nhãn `[EXT]` trên hệ thống trò chuyện nội bộ), tài khoản VPN và quyền truy cập kho mã nguồn thử nghiệm được cấp với thời hạn giới hạn mặc định tối đa 90 ngày.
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

Hệ thống quản trị định danh (IAM) sẽ tự động gửi cảnh báo cho Quản lý dự án vào ngày thứ 83 (trước khi hết hạn 7 ngày). Nếu Quản lý dự án không gửi phiếu xác nhận gia hạn kèm lý do hợp lệ trước ngày thứ 90, toàn bộ tài khoản và quyền truy cập của cộng tác viên hoặc thực tập sinh sẽ tự động bị khóa vào 18:00 ngày thứ 90. Cộng tác viên và thực tập sinh tuyệt đối không được cấp quyền truy cập cơ sở dữ liệu khách hàng thực (production) hoặc kho tài liệu phân quyền mật của công ty.

---

## 4. Bảng so sánh quy định giữa Cộng tác viên, Thực tập sinh và Nhân viên chính thức

| Tiêu chí so sánh | Cộng tác viên (HR-ONB-002) | Thực tập sinh (HR-ONB-002) | Nhân viên chính thức (HR-ONB-001) |
|---|---|---|---|
| Loại văn bản pháp lý | Hợp đồng dịch vụ dân sự | Thỏa thuận thực tập | HĐ thử việc & HĐ lao động |
| Thời hạn tiêu chuẩn | 3–6 tháng (gia hạn tối đa 3 tháng) | 3–6 tháng theo học kỳ | Thử việc 60 ngày, HĐ 12 tháng+ |
| Chế độ phép năm | Không hưởng phép năm chính thức | Không hưởng phép năm chính thức | 12 ngày/năm (`HR-LEAVE-007`) |
| Bảo hiểm xã hội bắt buộc | Không tham gia tại EKA Tech | Không tham gia tại EKA Tech | Tham gia đầy đủ sau thử việc |
| Tài khoản & thời hạn IAM | `@contractor.ekatech.vn`, tối đa 90 ngày | `@contractor.ekatech.vn`, tối đa 90 ngày | `@ekatech.vn`, theo hiệu lực HĐLĐ |
| Thiết bị làm việc | Thiết bị cá nhân (BYOD kiểm soát) hoặc máy mượn dự án | Laptop tiêu chuẩn cấp mượn | Laptop tiêu chuẩn cấp phát |

---

## 5. Đánh giá định kỳ, chuyển đổi chính thức và thanh lý hợp đồng

### 5.1 Đánh giá và lộ trình chuyển đổi sang nhân viên chính thức

Người hướng dẫn (Supervisor) thực hiện đánh giá giữa kỳ sau 6 tuần và đánh giá tổng kết trước ngày kết thúc hợp đồng ít nhất 15 ngày làm việc. Thực tập sinh hoặc cộng tác viên đạt kết quả đánh giá xuất sắc (từ 85/100 điểm trở lên) và phù hợp định biên nhân sự của phòng ban có thể được đề xuất chuyển đổi sang vị trí nhân viên chính thức. Ứng viên chuyển đổi nội bộ được miễn vòng sàng lọc hồ sơ HR và chỉ cần vượt qua vòng phỏng vấn chuyên môn cuối cùng cùng Giám đốc Bộ phận trước khi nhận Thư mời nhận việc.

### 5.2 Thủ tục nghiệm thu và kết thúc hợp đồng

Chậm nhất 5 ngày làm việc trước ngày kết thúc hợp đồng, Quản lý dự án lập biên bản nghiệm thu bàn giao toàn bộ mã nguồn, tài liệu thiết kế và tài sản mượn (thẻ từ, máy tính nếu có). Phòng IT thực hiện thu hồi tài khoản ngay trong ngày làm việc cuối cùng và Bộ phận Kế toán chi trả thù lao quyết toán trong vòng 10 ngày làm việc sau khi có biên bản nghiệm thu đầy đủ chữ ký.
```

### MGT-IP-001

Nguồn: [MGT-IP-001.md](</Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/management/MGT-IP-001.md>).

SHA-256 trước tại 291b5d3: `629c400f774d870621b82ead9ee7c9d83cd64503e3786a604a7004418f0506c3`. SHA-256 hiện tại: `0851b887c1d994820cebac7d3addcb8c84bb1bee25c240d0e4e5f57a65d10ea6`.

```diff
diff --git a/data/synthetic/sources/management/MGT-IP-001.md b/data/synthetic/sources/management/MGT-IP-001.md
index 4fa56e7..085f882 100644
--- a/data/synthetic/sources/management/MGT-IP-001.md
+++ b/data/synthetic/sources/management/MGT-IP-001.md
@@ -26,7 +26,7 @@ Chính sách áp dụng bắt buộc cho thành viên Hội đồng quản trị
 
 Mọi sáng chế, mã nguồn phần mềm, tập dữ liệu kiểm thử, kiến trúc hệ thống, tài liệu thiết kế, quy trình vận hành và tài liệu kinh doanh được tạo ra trong phạm vi công việc được giao hoặc sử dụng hạ tầng, dữ liệu bảo mật của EKA Tech đều thuộc quyền sở hữu trí tuệ duy nhất của Công ty Công nghệ EKA Tech.
 
-Tất cả nhân sự và nhà thầu tư vấn bắt buộc ký Thỏa thuận Bảo mật Thông tin và Chuyển giao Quyền Sở hữu Trí tuệ (NDA & IP Assignment) trước ngày làm việc đầu tiên. Các sản phẩm cá nhân phát triển độc lập trước khi gia nhập công ty phải được kê khai bằng văn bản trong Phụ lục tài sản trí tuệ loại trừ ngay khi nhận việc.
+Tất cả nhân sự và nhà thầu tư vấn bắt buộc ký Thỏa thuận Bảo mật Thông tin và Chuyển giao Quyền Sở hữu Trí tuệ (NDA & IP Assignment) trước ngày làm việc đầu tiên. Mốc này áp dụng cả khi tiếp nhận nhân viên thử việc, thực tập sinh và cộng tác viên. Phòng Nhân sự xác nhận chữ ký trước khi giao tài liệu nội bộ hoặc mở quyền truy cập, kể cả khi một trong các bước đó được lên lịch trước ngày làm việc đầu tiên. Các sản phẩm cá nhân phát triển độc lập trước khi gia nhập công ty phải được kê khai bằng văn bản trong Phụ lục tài sản trí tuệ loại trừ ngay khi nhận việc.
 
 ### 2.2 Kiểm soát mã nguồn mở và công cụ AI bên ngoài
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

Đơn vị quá hạn 10 ngày làm việc sẽ bị CISO tạm khóa các quyền mở rộng không thiết yếu và báo cáo trực tiếp tại kỳ họp tháng kế tiếp của Ủy ban Rủi ro điều hành.

## 6. Báo cáo sự cố, chế tài và cập nhật chính sách

Nhân sự phát hiện tài liệu `Confidential` hoặc `Restricted` bị gán sai nhóm quyền, gửi nhầm địa chỉ hoặc có dấu hiệu truy cập trái phép phải báo ngay cho Bộ phận An toàn thông tin trong vòng 2 giờ để xử lý theo `MGT-BCP-001`. Hành vi cố ý gỡ nhãn bảo mật, sao chép mã nguồn ra ngoài, chia sẻ trái phép tài liệu `Restricted` hoặc không thực hiện rà soát quyền truy cập hàng quý bị xử lý kỷ luật đến mức sa thải và bồi thường thiệt hại theo pháp luật. Chính sách có hiệu lực từ 01/01/2026 và được Pháp chế cùng CISO rà soát hàng năm.
```

## Câu hỏi dự thảo làm rõ tình huống, chưa áp dụng

### dev-008

Trước: Theo quy chuẩn của quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống của nhân viên nghỉ việc trong vòng bao lâu?

Dự thảo sau: Theo quy chuẩn của quy trình HR-OFF-001, Bộ phận IT Security phải thu hồi toàn bộ quyền truy cập hệ thống của nhân viên nghỉ việc tự nguyện theo quy trình thông thường trong vòng bao lâu?

Gold hiện tại giữ trong phụ lục để duyệt, chưa đổi question/family/split hoặc review_log.

### dev-022

Trước: Theo HR-OFF-001, vào ngày làm việc cuối cùng của nhân viên nghỉ việc, quản lý phải nghiệm thu bàn giao công việc lúc nào, laptop, sạc, khóa FIDO2 và các tài sản còn lại phải trả lúc nào, và IT Security có bao lâu để thu hồi quyền truy cập?

Dự thảo sau: Theo HR-OFF-001, vào ngày làm việc cuối cùng của nhân viên nghỉ việc tự nguyện theo quy trình thông thường, quản lý phải nghiệm thu bàn giao công việc lúc nào, laptop, sạc, khóa FIDO2 và các tài sản còn lại phải trả lúc nào, và IT Security có bao lâu để thu hồi quyền truy cập?

Gold hiện tại giữ trong phụ lục để duyệt, chưa đổi question/family/split hoặc review_log.

## Phụ lục · toàn bộ benchmark trực tiếp dẫn nguồn G5

### dev-007

```json
{
  "review_id": "dev-007",
  "source_path": "data/benchmark/dev/questions.jsonl",
  "principal_fixture": "employee_hr",
  "fact_family": "contractor-access-expiry",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "dev-007",
    "split": "dev",
    "language": "en",
    "category": "exact_code",
    "principal_fixture": "employee_hr",
    "question": "Under HR-ONB-002, what email suffix and internal chat label are assigned to contractors and interns, and what is the default maximum IAM account validity?",
    "answerable": true,
    "gold_answer": "Contractors and interns receive partner email accounts with the `@contractor.ekatech.vn` suffix (displayed with the `[EXT]` label on internal chat), and their VPN and sandbox repository access are provisioned with a default maximum validity of 90 days.",
    "gold_evidence": [
      {
        "evidence_id": "E007a",
        "fixture_id": "HR-ONB-002",
        "version": 1,
        "evidence_text": "tài khoản email đối tác gắn hậu tố `@contractor.ekatech.vn` (hiển thị nhãn `[EXT]` trên hệ thống trò chuyện nội bộ)",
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
        "evidence_id": "E007b",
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
      }
    ],
    "fact_family": "contractor-access-expiry",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "exact_code",
      "cross_lingual_en_to_vi"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized HR employee asking in English against VI-only HR-ONB-002 v1.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### dev-008

```json
{
  "review_id": "dev-008",
  "source_path": "data/benchmark/dev/questions.jsonl",
  "principal_fixture": "employee_hr",
  "fact_family": "offboarding-access-revocation",
  "evaluation_as_of": "2026-01-01",
  "record": {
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
  }
}
```

### dev-022

```json
{
  "review_id": "dev-022",
  "source_path": "data/benchmark/dev/questions.jsonl",
  "principal_fixture": "employee_hr",
  "fact_family": "offboarding-access-revocation",
  "evaluation_as_of": "2026-01-01",
  "record": {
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
  }
}
```

### dev-023

```json
{
  "review_id": "dev-023",
  "source_path": "data/benchmark/dev/questions.jsonl",
  "principal_fixture": "employee_hr",
  "fact_family": "contractor-final-review-and-settlement",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "dev-023",
    "split": "dev",
    "language": "vi",
    "category": "multi_evidence",
    "principal_fixture": "employee_hr",
    "question": "Khi cong tac vien hoac thuc tap sinh sap ket thuc hop dong, nguoi huong dan phai danh gia tong ket truoc bao nhieu ngay lam viec va Ke toan phai chi tra thu lao quyet toan trong bao lau ke tu khi nhan du bien ban nghiem thu da ky?",
    "answerable": true,
    "gold_answer": "Người hướng dẫn đánh giá tổng kết trước ngày kết thúc hợp đồng ít nhất 15 ngày làm việc. Kế toán chi trả thù lao quyết toán trong vòng 10 ngày làm việc sau khi có biên bản nghiệm thu đầy đủ chữ ký.",
    "gold_evidence": [
      {
        "fixture_id": "HR-ONB-002",
        "version": 1,
        "evidence_text": "Người hướng dẫn (Supervisor) thực hiện đánh giá giữa kỳ sau 6 tuần và đánh giá tổng kết trước ngày kết thúc hợp đồng ít nhất 15 ngày làm việc.",
        "evidence_id": "E023a",
        "locator": {
          "section": "5.1 Đánh giá và lộ trình chuyển đổi sang nhân viên chính thức",
          "paragraph_start": 36,
          "paragraph_end": 37
        },
        "section": "5.1 Đánh giá và lộ trình chuyển đổi sang nhân viên chính thức",
        "paragraph_start": 36,
        "paragraph_end": 37
      },
      {
        "fixture_id": "HR-ONB-002",
        "version": 1,
        "evidence_text": "Bộ phận Kế toán chi trả thù lao quyết toán trong vòng 10 ngày làm việc sau khi có biên bản nghiệm thu đầy đủ chữ ký.",
        "evidence_id": "E023b",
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
    "fact_family": "contractor-final-review-and-settlement",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "multi_evidence",
      "vi_unaccented"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "The HR principal can read HR-ONB-002 v1. The final performance review and final payment SLA are separate requirements in sections 5.1 and 5.2.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-014

```json
{
  "review_id": "test-014",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_general",
  "fact_family": "it_p1_sla_and_refresh",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-014",
    "split": "test",
    "language": "vi",
    "category": "exact_code",
    "principal_fixture": "employee_general",
    "question": "Theo hướng dẫn GEN-IT-001, thời gian phản hồi cam kết (SLA) đối với sự cố IT mức P1 hiện tại là bao lâu?",
    "answerable": true,
    "gold_answer": "Thời gian phản hồi cam kết (Response SLA) đối với sự cố IT mức P1 là trong vòng 30 phút (thời gian xử lý mục tiêu là 04 giờ).",
    "gold_evidence": [
      {
        "evidence_id": "E-T014-1",
        "fixture_id": "GEN-IT-001",
        "version": 2,
        "evidence_text": "**Nâng cấp cam kết SLA sự cố P1**: Rút ngắn thời gian phản hồi P1 từ 02 giờ xuống còn **30 phút** (xử lý mục tiêu giảm từ 08 giờ xuống 04 giờ)",
        "locator": {
          "line_start": 1,
          "line_end": 17
        },
        "line_start": 1,
        "line_end": 17
      }
    ],
    "fact_family": "it_p1_sla_and_refresh",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "exact_code"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized general IT guide GEN-IT-001 v2 states the active 30-minute P1 response SLA.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-018

```json
{
  "review_id": "test-018",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "admin_user",
  "fact_family": "mgt-doc-classification-tiers",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-018",
    "split": "test",
    "language": "vi",
    "category": "exact_code",
    "principal_fixture": "admin_user",
    "question": "Theo chính sách MGT-IP-001, hệ thống phân loại tài liệu nội bộ tại EKA Tech gồm những mức nào?",
    "answerable": true,
    "gold_answer": "Gồm 4 mức phân loại bắt buộc: Public, Internal, Confidential và Restricted.",
    "gold_evidence": [
      {
        "evidence_id": "E-T018-1",
        "fixture_id": "MGT-IP-001",
        "version": 1,
        "evidence_text": "Toàn bộ tài liệu điện tử, tệp dữ liệu, bản ghi họp và tài liệu in ấn tại EKA Tech bắt buộc được phân loại vào đúng một trong **4 mức phân loại: Public, Internal, Confidential và Restricted**.",
        "locator": {
          "section": "3. Hệ thống phân loại tài liệu 4 cấp độ",
          "paragraph_start": 13,
          "paragraph_end": 14
        },
        "section": "3. Hệ thống phân loại tài liệu 4 cấp độ",
        "paragraph_start": 13,
        "paragraph_end": 14
      }
    ],
    "fact_family": "mgt-doc-classification-tiers",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "exact_code"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized management IP policy MGT-IP-001 v1 defines the four mandatory document classification tiers.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-027

```json
{
  "review_id": "test-027",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_general",
  "fact_family": "test-laptop-refresh-cycle",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-027",
    "split": "test",
    "language": "vi",
    "category": "semantic",
    "principal_fixture": "employee_general",
    "question": "Chu ky doi moi laptop cap phat cho nhan vien cong ty hien nay la bao nhieu nam?",
    "answerable": true,
    "gold_answer": "Chu kỳ đổi mới laptop được rút ngắn xuống còn 03 năm (36 tháng).",
    "gold_evidence": [
      {
        "evidence_id": "E-T027-1",
        "fixture_id": "GEN-IT-001",
        "version": 2,
        "evidence_text": "**Rút ngắn chu kỳ đổi mới laptop**: Giảm từ 04 năm (48 tháng) xuống còn **03 năm (36 tháng)**.",
        "locator": {
          "line_start": 1,
          "line_end": 17
        },
        "line_start": 1,
        "line_end": 17
      }
    ],
    "fact_family": "test-laptop-refresh-cycle",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "semantic",
      "vi_unaccented"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized general IT policy GEN-IT-001 v2 states the 3-year (36-month) laptop refresh cycle.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-036

```json
{
  "review_id": "test-036",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_hr",
  "fact_family": "test-indefinite-contract-notice",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-036",
    "split": "test",
    "language": "en",
    "category": "semantic",
    "principal_fixture": "employee_hr",
    "question": "What is the minimum advance notice period required when an employee on an indefinite-term labor contract resigns?",
    "answerable": true,
    "gold_answer": "Employees on an indefinite-term labor contract must provide at least 45 calendar days of advance notice from the valid resignation submission date to the final working day.",
    "gold_evidence": [
      {
        "evidence_id": "E-T036-1",
        "fixture_id": "HR-OFF-001",
        "version": 1,
        "evidence_text": "**Hợp đồng lao động không xác\nđịnh thời hạn:** Bắt buộc báo trước tối thiểu **45 ngày lịch** tính từ ngày gửi đơn hợp lệ đến ngày làm việc\ncuối cùng.",
        "locator": {
          "page": 1,
          "section": "1. **Hợp đồng lao động xác định thời hạn (12 tháng đến 36 tháng):** Bắt buộc báo trước tối thiểu **30"
        },
        "page": 1,
        "section": "1. **Hợp đồng lao động xác định thời hạn (12 tháng đến 36 tháng):** Bắt buộc báo trước tối thiểu **30"
      }
    ],
    "fact_family": "test-indefinite-contract-notice",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "semantic",
      "cross_lingual_en_to_vi"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized Vietnamese HR offboarding procedure HR-OFF-001 v1 states the 45-calendar-day notice period for indefinite contracts.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-042

```json
{
  "review_id": "test-042",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_hr",
  "fact_family": "test-contractor-nda-requirement",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-042",
    "split": "test",
    "language": "vi",
    "category": "semantic",
    "principal_fixture": "employee_hr",
    "question": "Trước khi nhận bất kỳ tài liệu nội bộ nào của công ty, cộng tác viên và thực tập sinh bắt buộc phải ký thỏa thuận gì?",
    "answerable": true,
    "gold_answer": "Phải ký kết Thỏa thuận bảo mật thông tin và sở hữu trí tuệ (NDA & IP Assignment) trước khi nhận bất kỳ tài liệu nội bộ nào.",
    "gold_evidence": [
      {
        "evidence_id": "E-T042-1",
        "fixture_id": "HR-ONB-002",
        "version": 1,
        "evidence_text": "ký kết **Thỏa thuận bảo mật thông tin và sở hữu trí tuệ (NDA & IP Assignment)** trước khi nhận bất kỳ tài liệu nội bộ nào.",
        "locator": {
          "section": "3.1 Hồ sơ tiếp nhận và thỏa thuận bảo mật",
          "paragraph_start": 20,
          "paragraph_end": 22
        },
        "section": "3.1 Hồ sơ tiếp nhận và thỏa thuận bảo mật",
        "paragraph_start": 20,
        "paragraph_end": 22
      }
    ],
    "fact_family": "test-contractor-nda-requirement",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "semantic"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized HR contractor onboarding procedure HR-ONB-002 v1 mandates signing NDA & IP Assignment prior to receiving internal documents.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-044

```json
{
  "review_id": "test-044",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "manager_general",
  "fact_family": "test-quarterly-access-review-schedule",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-044",
    "split": "test",
    "language": "vi",
    "category": "semantic",
    "principal_fixture": "manager_general",
    "question": "Việc đánh giá quyền truy cập định kỳ hàng quý (Quarterly Access Review) tại EKA Tech được thực hiện vào thời điểm nào trong năm?",
    "answerable": true,
    "gold_answer": "Đánh giá quyền truy cập định kỳ hàng quý bắt buộc thực hiện vào tuần đầu tiên của tháng 1, tháng 4, tháng 7 và tháng 10.",
    "gold_evidence": [
      {
        "evidence_id": "E-T044-1",
        "fixture_id": "MGT-IP-001",
        "version": 1,
        "evidence_text": "bắt buộc thực hiện **đánh giá quyền truy cập (Quarterly Access Review) định kỳ hàng quý** vào tuần đầu tiên của tháng 1, tháng 4, tháng 7 và tháng 10.",
        "locator": {
          "section": "5. Đánh giá quyền truy cập định kỳ hàng quý",
          "paragraph_start": 25,
          "paragraph_end": 28
        },
        "section": "5. Đánh giá quyền truy cập định kỳ hàng quý",
        "paragraph_start": 25,
        "paragraph_end": 28
      }
    ],
    "fact_family": "test-quarterly-access-review-schedule",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "semantic"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized management IP and access policy MGT-IP-001 v1 states the quarterly access review schedule in the first week of Jan, Apr, Jul, and Oct.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-054

```json
{
  "review_id": "test-054",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "manager_general",
  "fact_family": "mgt-partner-contract-approval",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-054",
    "split": "test",
    "language": "en",
    "category": "multi_evidence",
    "principal_fixture": "manager_general",
    "question": "Under EKA Tech's 2026 management governance policies, which partner contracts require joint CEO and Legal approval, and what external sharing rule governs Restricted documents?",
    "answerable": true,
    "gold_answer": "From January 1, 2026, any partner contract valued above 500 million VND or with a term exceeding 24 months requires joint CEO and Legal approval before signing. Restricted documents are prohibited from external sharing unless written authorization is granted by both the CEO and Legal via an encrypted channel.",
    "gold_evidence": [
      {
        "evidence_id": "E-T054-1",
        "fixture_id": "MGT-GOV-001",
        "version": 2,
        "evidence_text": "Từ ngày 01/01/2026, mọi hợp đồng đối tác có giá trị trên 500 triệu VND hoặc có kỳ hạn trên 24 tháng bắt buộc phải được đồng phê duyệt bởi Tổng Giám đốc và Bộ phận Pháp chế (CEO + Legal)",
        "locator": {
          "section": "2.1 Quy định đồng phê duyệt hợp đồng đối tác vượt ngưỡng hoặc dài hạn",
          "paragraph_start": 18,
          "paragraph_end": 20
        },
        "section": "2.1 Quy định đồng phê duyệt hợp đồng đối tác vượt ngưỡng hoặc dài hạn",
        "paragraph_start": 18,
        "paragraph_end": 20
      },
      {
        "evidence_id": "E-T054-2",
        "fixture_id": "MGT-IP-001",
        "version": 1,
        "evidence_text": "Mức phân loại: Restricted | Đối tượng truy cập: Cá nhân được cấp quyền đích danh |",
        "locator": {
          "section": "3.2 Ma trận kiểm soát bảo vệ theo 4 mức phân loại",
          "paragraph_start": 17,
          "paragraph_end": 21
        },
        "section": "3.2 Ma trận kiểm soát bảo vệ theo 4 mức phân loại",
        "paragraph_start": 17,
        "paragraph_end": 21
      },
      {
        "evidence_id": "E-T054-3",
        "fixture_id": "MGT-IP-001",
        "version": 1,
        "evidence_text": "Chia sẻ bên ngoài: Cấm chia sẻ trừ khi có văn bản CEO + Pháp chế qua kênh mã hóa | Lưu vết & tiêu hủy: Nhật ký bất biến >= 5 năm",
        "locator": {
          "section": "3.2 Ma trận kiểm soát bảo vệ theo 4 mức phân loại",
          "paragraph_start": 17,
          "paragraph_end": 21
        },
        "section": "3.2 Ma trận kiểm soát bảo vệ theo 4 mức phân loại",
        "paragraph_start": 17,
        "paragraph_end": 21
      }
    ],
    "fact_family": "mgt-partner-contract-approval",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "multi_evidence",
      "cross_lingual_en_to_vi"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Manager general has access to Vietnamese-only management policies MGT-GOV-001 v2 and MGT-IP-001 v1 (no English equivalent exists).",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-057

```json
{
  "review_id": "test-057",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_general",
  "fact_family": "it_p1_sla_and_refresh",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-057",
    "split": "test",
    "language": "vi",
    "category": "multi_evidence",
    "principal_fixture": "employee_general",
    "question": "Theo quy định IT năm 2026, nhân viên làm mất laptop công ty phải báo trong bao lâu, SLA phản hồi P1 của IT là bao lâu, và chu kỳ đổi mới lẫn khấu hao tuyến tính laptop là bao nhiêu tháng?",
    "answerable": true,
    "gold_answer": "Nhân viên phải báo mất thiết bị trong vòng 2 giờ. SLA phản hồi P1 là 30 phút. Chu kỳ đổi mới laptop tiêu chuẩn và chu kỳ khấu hao tuyến tính áp dụng khi tính bồi thường đều là 36 tháng.",
    "gold_evidence": [
      {
        "fixture_id": "GEN-IT-001",
        "version": 2,
        "evidence_text": "  - Thời gian phản hồi cam kết (Response SLA): Trong vòng **30 phút** (trực phản ứng 24/7 cho bảo mật và hệ thống lõi).",
        "evidence_id": "E-T057-1",
        "locator": {
          "line_start": 43,
          "line_end": 45
        },
        "line_start": 43,
        "line_end": 45
      },
      {
        "fixture_id": "GEN-IT-001",
        "version": 2,
        "evidence_text": "Mất thiết bị phải báo trong **02 giờ**",
        "evidence_id": "E-T057-2",
        "locator": {
          "line_start": 61,
          "line_end": 67
        },
        "line_start": 61,
        "line_end": 67
      },
      {
        "fixture_id": "GEN-IT-001",
        "version": 2,
        "evidence_text": "Mức bồi thường tối đa 30% giá trị còn lại áp dụng theo chu kỳ khấu hao tuyến tính mới **36 tháng**.",
        "evidence_id": "E-T057-3",
        "locator": {
          "line_start": 61,
          "line_end": 67
        },
        "line_start": 61,
        "line_end": 67
      },
      {
        "fixture_id": "GEN-IT-001",
        "version": 2,
        "evidence_text": "Kể từ 01/01/2026, chu kỳ đổi mới máy tính xách tay tiêu chuẩn tại EKA Tech là **03 năm (36 tháng)** tính từ ngày cấp phát mới trên `EKA-Asset`.",
        "evidence_id": "E-test-057-4",
        "locator": {
          "line_start": 20,
          "line_end": 35
        },
        "line_start": 20,
        "line_end": 35
      }
    ],
    "fact_family": "it_p1_sla_and_refresh",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "multi_evidence"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "GEN-IT-001 v2 sections 2.2, 3.1 and 4.2 establish laptop refresh, P1 response, and lost-device reporting and depreciation.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-136

```json
{
  "review_id": "test-136",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_general",
  "fact_family": "it_p1_sla_and_refresh",
  "evaluation_as_of": "2026-01-01",
  "record": {
    "id": "test-136",
    "split": "test",
    "language": "vi",
    "category": "version_sensitive",
    "principal_fixture": "employee_general",
    "question": "Theo Hướng dẫn hỗ trợ IT nội bộ hiện hành (GEN-IT-001), thời gian phản hồi cam kết (Response SLA) cho sự cố ưu tiên P1 Nghiêm trọng là bao lâu?",
    "answerable": true,
    "gold_answer": "Trong vòng 30 phút (trực phản ứng 24/7 cho bảo mật và hệ thống lõi).",
    "gold_evidence": [
      {
        "evidence_id": "E-test-136-1",
        "fixture_id": "GEN-IT-001",
        "version": 2,
        "evidence_text": "Thời gian phản hồi cam kết (Response SLA): Trong vòng **30 phút** (trực phản ứng 24/7 cho bảo mật và hệ thống lõi).",
        "locator": {
          "line_start": 43,
          "line_end": 45
        },
        "line_start": 43,
        "line_end": 45
      }
    ],
    "fact_family": "it_p1_sla_and_refresh",
    "expected_policy": "answer_current_version",
    "evaluation_group": "version_resolvable",
    "strata": [
      "version_resolvable"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Resolve GEN-IT-001 to active version 2 (effective 2026-01-01), superseding the 2-hour (120-minute) P1 Response SLA in version 1.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### dev-mt-04:1

```json
{
  "review_id": "dev-mt-04:1",
  "source_path": "data/benchmark/multi_turn/dev/conversations.jsonl",
  "principal_fixture": "employee_hr",
  "fact_family": [
    "offboarding-access-revocation",
    "contractor-access-expiry"
  ],
  "evaluation_as_of": "2026-01-01",
  "record": {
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
  }
}
```

### dev-mt-04:2

```json
{
  "review_id": "dev-mt-04:2",
  "source_path": "data/benchmark/multi_turn/dev/conversations.jsonl",
  "principal_fixture": "employee_hr",
  "fact_family": [
    "offboarding-access-revocation",
    "contractor-access-expiry"
  ],
  "evaluation_as_of": "2026-01-01",
  "record": {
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
  }
}
```

### dev-mt-04:3

```json
{
  "review_id": "dev-mt-04:3",
  "source_path": "data/benchmark/multi_turn/dev/conversations.jsonl",
  "principal_fixture": "employee_hr",
  "fact_family": [
    "offboarding-access-revocation",
    "contractor-access-expiry"
  ],
  "evaluation_as_of": "2026-01-01",
  "record": {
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
}
```

### test-mt-13:1

```json
{
  "review_id": "test-mt-13:1",
  "source_path": "data/benchmark/multi_turn/test/conversations.jsonl",
  "principal_fixture": "employee_general",
  "fact_family": [
    "it_p1_sla_and_refresh",
    "test-mt-13-unans",
    "test-mt-13-ambig"
  ],
  "evaluation_as_of": "2026-01-01",
  "record": {
    "turn_index": 1,
    "language": "vi",
    "question": "Theo GEN-IT-001 hiện hành, thời gian phản hồi cam kết cho sự cố IT mức P1 Nghiêm trọng là bao lâu?",
    "is_followup": false,
    "requires_new_evidence": false,
    "strata": [],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "Trong vòng 30 phút (trực phản ứng 24/7 cho bảo mật và hệ thống lõi).",
    "gold_evidence": [
      {
        "evidence_id": "MT-T13-1",
        "fixture_id": "GEN-IT-001",
        "version": 2,
        "evidence_text": "Thời gian phản hồi cam kết (Response SLA): Trong vòng **30 phút** (trực phản ứng 24/7 cho bảo mật và hệ thống lõi).",
        "locator": {
          "line_start": 43,
          "line_end": 45
        },
        "line_start": 43,
        "line_end": 45
      }
    ],
    "policy_rationale": "GEN-IT-001 v2 sets a 30-minute Response SLA for P1 incidents."
  }
}
```

### test-mt-14:2

```json
{
  "review_id": "test-mt-14:2",
  "source_path": "data/benchmark/multi_turn/test/conversations.jsonl",
  "principal_fixture": "manager_general",
  "fact_family": [
    "mgt-partner-contract-approval",
    "mgt-doc-classification-tiers",
    "test-mt-14-unans"
  ],
  "evaluation_as_of": "2026-01-01",
  "record": {
    "turn_index": 2,
    "language": "en",
    "question": "On a different governance topic, what are the four mandatory internal document classification tiers at EKA Tech?",
    "is_followup": true,
    "requires_new_evidence": true,
    "strata": [
      "cross_lingual_en_to_vi"
    ],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "Public, Internal, Confidential, and Restricted.",
    "gold_evidence": [
      {
        "evidence_id": "MT-T14-2",
        "fixture_id": "MGT-IP-001",
        "version": 1,
        "evidence_text": "bắt buộc được phân loại vào đúng một trong **4 mức phân loại: Public, Internal, Confidential và Restricted**.",
        "locator": {
          "section": "3. Hệ thống phân loại tài liệu 4 cấp độ",
          "paragraph_start": 13,
          "paragraph_end": 14
        },
        "section": "3. Hệ thống phân loại tài liệu 4 cấp độ",
        "paragraph_start": 13,
        "paragraph_end": 14
      }
    ],
    "policy_rationale": "Answerable topic shift with cross-lingual EN->VI retrieval from VI-only MGT-IP-001 v1."
  }
}
```

