# Bản dữ liệu EKA sau sửa

**Ngày 08/12/2026.** Corpus và benchmark đã được dựng lại, kiểm tra cơ học và chạy thử trên dev. Các điều khoản chỉnh sửa và nhãn benchmark vẫn chờ người duyệt xác nhận.

## Nội dung đã sửa

- Sửa 25 file nguồn trong 52 phiên bản của 42 tài liệu. Giữ nguyên ID tài liệu, version, ngày hiệu lực và ACL. Làm rõ phạm vi ưu tiên của quy trình công tác nội địa/quốc tế so với chính sách tài chính chung, lương thử việc theo khối, kỳ xét lương và thăng bậc, điều kiện rollback, SLA sự cố và hạn bàn giao thiết bị. Đồng bộ các ngoại lệ của phúc lợi, mua sắm, chuyển khoản, nghỉ đặc biệt, quản trị và onboarding. Các lựa chọn áp dụng cho corpus giả lập này và cần người duyệt xác nhận.
- Sửa nội dung hoặc gold ở 12 câu dev, 40 câu test, 4 hội thoại dev và 11 hội thoại test. Thay bốn trường hợp trùng dữ kiện giữa hai split bằng các mục dev khác. Chỉnh các câu test lặp cùng điều kiện để đo những điều kiện riêng biệt. Bổ sung các lượt multi-turn cần kết hợp chứng cứ đã dùng với nguồn mới.
- Gắn vị trí khớp với các chunk đã dựng cho đủ 299 đoạn evidence. Bốn đoạn có nhiều vị trí khớp. Locator được chọn từ một vị trí chứa đúng đoạn trích và các ánh xạ gold vẫn lưu các chunk khớp. Người duyệt nên xác nhận các vị trí đó.

## Kết quả kiểm tra

| Kiểm tra | Kết quả |
| --- | --- |
| Corpus sau render và ingest | 42/42 tài liệu có hiệu lực được parse, 747 chunks, không có lỗi parse |
| Embeddings | BGE-M3 revision `5617a9f61b028005a4858fdac845db406aefb181`, ma trận 747 × 1024, các vector hữu hạn và chuẩn hóa |
| Gold mapping | 36/36 câu dev có đáp án và 110/110 câu test có đáp án ánh xạ được. Đã kiểm bản đang hiệu lực, ACL và vị trí của evidence cả trong hội thoại |
| Composition | 50 dev, 150 test, 60 câu generation, 5 hội thoại dev, 15 hội thoại test. Các quota kiểm định đều qua |
| Split | Không có `fact_family`, câu hỏi chuẩn hóa giống hệt hoặc đoạn evidence giống hệt dùng chung giữa dev và test trong dữ liệu đã kiểm |
| Chạy thử dev | R0 chạy đủ 50 câu với BGE-M3 thật và LLM giả lập. Hit@5 cấp chunk là 86,11% trên 36 câu có đáp án, độ bao phủ bằng chứng top 5 là 83,56%, ghi nhận 0 hit ngoài quyền |
| Human Review | 0 mục trong `review_log.jsonl` |

Corpus hash mới là `2422a1c23dc3de30732b093f5e0997873aeea11b4d13a7dc747dcaa636ce317e`. Benchmark lock SHA-256 mới là `fe6d19e7d83ea3f421b1f99ea1f45867acf2c50b69fcb78a9e3909377cd1b289`. Đã xác minh lock, manifest, SHA-256 từng file đã xuất, alignment của embeddings và toàn bộ gold mapping. Kết quả R0–R5 trước đây thuộc snapshot `cb35d6866fdf`.

## Sau khi xác nhận dữ liệu

`A01-17` và `A02-9` vẫn chờ Human Review. Lượt sửa này chỉ rà dữ liệu và chạy baseline trên dev. Sau khi các mục được xác nhận, mới chạy grid tuning trên dev, chọn cấu hình và giữ bộ test cho lần đánh giá đã định trong Phase 7. Kiểm tra tĩnh không thay thế việc đánh giá xem mỗi gold có bao phủ đầy đủ điều khoản và ngoại lệ hay không.
