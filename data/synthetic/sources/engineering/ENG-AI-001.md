---
fixture_id: ENG-AI-001
title: "Quy định sử dụng mô hình AI và bảo vệ dữ liệu trong phát triển phần mềm"
language: vi
group_slugs: ["engineering"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# ENG-AI-001: Quy định sử dụng mô hình AI và bảo vệ dữ liệu trong phát triển phần mềm

**Mã tài liệu:** ENG-AI-001  
**Đơn vị sở hữu:** Hội đồng Quản trị AI (AI Governance) & Đội Bảo mật Ứng dụng AppSec (EKA Tech)  
**Phạm vi áp dụng:** Toàn bộ kỹ sư phần mềm, kỹ sư dữ liệu, kỹ sư ML/AI, quản lý kỹ thuật và cộng tác viên kỹ thuật sử dụng công cụ AI hỗ trợ lập trình hoặc xây dựng, tinh chỉnh, tích hợp mô hình AI/LLM vào sản phẩm của EKA Tech.  
**Tài liệu liên quan:** ENG-SEC-001 (Quy trình xử lý lỗ hổng và sự cố bảo mật kỹ thuật), ENG-DEP-002 (Quy trình triển khai Production), ENG-OBS-001 (Chuẩn giám sát hệ thống, Logging và Alerting nội bộ).

## 1. Mục đích và Nguyên tắc cốt lõi

Trí tuệ nhân tạo tạo sinh (Generative AI) và các mô hình ngôn ngữ lớn (LLM) là thành phần lõi của nền tảng Enterprise Knowledge Assistant và hỗ trợ mạnh mẽ kỹ sư phần mềm. Tuy nhiên, việc sử dụng AI thiếu kiểm soát tiềm ẩn nguy cơ rò rỉ mã nguồn mật, lộ thông tin định danh cá nhân (PII), tấn công tiêm lệnh (prompt injection) và sai lệch hành vi khi nhà cung cấp âm thầm cập nhật trọng số.

Quy định `ENG-AI-001` thiết lập ba nguyên tắc bắt buộc trên toàn khối Kỹ thuật EKA Tech:

1. **Bảo vệ dữ liệu trước công cụ công cộng:** Nghiêm cấm dán mã nguồn mật, khóa truy cập hoặc PII vào dịch vụ AI công cộng chưa ký thỏa thuận Zero Data Retention (ZDR).
2. **Duyệt bảo mật trước Production:** Mọi mô hình LLM, embedding hoặc luồng RAG mới bắt buộc vượt qua đánh giá bảo mật trước khi đưa lên production.
3. **Truy vết phiên bản cố định:** Mọi bản phát hành AI bắt buộc ghi nhận cố định `model_revision` và mã băm prompt vào sổ đăng ký phát hành.

## 2. Quy định nghiêm cấm đối với công cụ AI công cộng (`AI-DLP-101`)

Các công cụ AI công cộng — bao gồm tài khoản miễn phí hoặc tài khoản cá nhân của ChatGPT, Claude, Gemini, DeepSeek, diễn đàn sandbox trực tuyến và tiện ích mở rộng IDE chưa nằm trong danh sách phê duyệt doanh nghiệp — thường lưu giữ lịch sử hội thoại và có thể sử dụng dữ liệu đầu vào để huấn luyện lại mô hình.

### 2.1 Dữ liệu bị nghiêm cấm dán vào công cụ AI công cộng

Kỹ sư **tuyệt đối không được dán (paste), đính kèm tệp hoặc gửi qua API** bốn nhóm dữ liệu sau vào công cụ AI công cộng (`AI-DLP-101`):

- **Mã nguồn mật (`Confidential Source Code`):** Toàn bộ mã nguồn thuộc `github.com/eka-tech-internal/*`, bao gồm logic ACL, thuật toán tìm kiếm lai, cấu hình Terraform production và thiết kế kiến trúc nội bộ.
- **Dữ liệu khách hàng và PII:** Họ tên, email thật, số điện thoại, số CCCD, dữ liệu lương thưởng, hợp đồng, nhật ký truy vấn thật và nội dung tài liệu doanh nghiệp.
- **Khóa bí mật và xác thực:** Khóa API, token JWT, mật khẩu DB, chứng chỉ TLS riêng tư (vi phạm đồng thời kích hoạt `SEC-LEAK-001` theo `ENG-SEC-001` với SLA thu hồi 1 giờ).
- **Lỗ hổng chưa vá:** Exploit payload, báo cáo pentest hoặc stack trace chứa đường dẫn hạ tầng production.

### 2.2 Cổng AI doanh nghiệp được phê duyệt

Kỹ sư chỉ sử dụng trợ lý AI qua **Cổng AI Doanh nghiệp Nội bộ (`ai-gateway.internal.eka.tech`)** đã ký phụ lục DPA và cam kết **Zero Data Retention (ZDR)**. Khi gỡ lỗi, vẫn phải dùng dữ liệu giả lập (synthetic fixtures), không dùng dữ liệu khách hàng thực. Hành vi dán mã nguồn mật hoặc PII ra công cụ công cộng bị DLP trình duyệt chặn (`AI-DLP-101`) và phải báo cáo AppSec trong vòng 15 phút.

## 3. Quy trình duyệt đánh giá bảo mật trước khi đưa mô hình lên Production (`AI-SEC-201`)

Không một mô hình nền tảng (LLM), mô hình embedding, mô hình reranker tự lưu trữ (self-hosted), hay tác nhân AI (AI agent) có quyền gọi công cụ nào được phép bật trên môi trường production nếu **chưa có văn bản phê duyệt Đánh giá Bảo mật AI (AI Security Review Approval)** hợp lệ (`AI-SEC-201`).

### 3.1 Hồ sơ yêu cầu trước khi xét duyệt

Tối thiểu **5 ngày làm việc** trước ngày dự kiến phát hành production, chủ sở hữu dịch vụ (Service Owner) phải mở phiếu `AI-REVIEW` trên Jira kèm đầy đủ tài liệu:

1. **Thẻ mô hình (Model Card) & Nguồn gốc trọng số:** Tên nhà cung cấp hoặc kho Hugging Face, giấy phép thương mại (kiểm tra loại trừ giấy phép hạn chế mục đích thương mại), chữ ký SHA-256 của tệp trọng số (ưu tiên định dạng `safetensors`, cấm tải tệp `pickle`/`.bin` không tin cậy để phòng thực thi mã tùy ý).
2. **Sơ đồ luồng dữ liệu & Biên giới ACL:** Chứng minh dữ liệu tài liệu mật của nhóm quyền này không bao giờ lọt vào ngữ cảnh prompt của người dùng thuộc nhóm quyền khác, không rò rỉ qua bộ nhớ đệm ngữ nghĩa (semantic cache) dùng chung và được lọc quyền trước bước tìm kiếm vector.
3. **Báo cáo kiểm thử phòng thủ Prompt Injection & Data Exfiltration:** Kết quả chạy bộ kiểm thử đỏ tự động (`eka-ai redteam --suite owasp-llm-2026`) trên môi trường staging đạt tỷ lệ chặn tối thiểu **98%** với các kịch bản tiêm lệnh gián tiếp từ tài liệu PDF/DOCX và **100%** với kịch bản vượt biên ACL.
4. **Đánh giá hiệu năng suy luận & Chi phí:** Độ trễ p95, giới hạn token đầu vào/đầu ra (`max_tokens`), cơ chế ngắt mạch (circuit breaker) và ngưỡng giới hạn chi phí theo ngày để tránh tấn công cạn kiệt ví API (Denial of Wallet).

### 3.2 Thẩm quyền phê duyệt và hiệu lực

Hồ sơ `AI-REVIEW` bắt buộc phải có chữ ký phê duyệt đồng thời của **02 bên**:

- **Đại diện AppSec (`@eka-tech/appsec-reviewers`):** Xác nhận an toàn biên giới dữ liệu, kiểm soát tiêm lệnh, ẩn danh log và điều khoản ZDR của nhà cung cấp.
- **Đại diện AI Governance / Principal ML Engineer:** Xác nhận chất lượng đánh giá thực nghiệm, độ trung thực trích dẫn (faithfulness) và kế hoạch dự phòng khi mô hình thoái hóa.

Giấy phép phê duyệt `AI-SEC-201` chỉ có hiệu lực cho đúng kiến trúc và phiên bản đã kiểm định. Việc thay đổi nhà cung cấp mô hình, nâng cấp sang họ mô hình mới hoặc bổ sung quyền gọi công cụ (tool calling) ghi dữ liệu đều bắt buộc phải tái thẩm định bảo mật trước khi phát hành.

## 4. Quy định ghi nhận cố định phiên bản mô hình (`model_revision`)

Các bí danh mô hình động (floating aliases) như `latest`, `gpt-4o`, hoặc `gemini-pro` có thể bị nhà cung cấp cập nhật âm thầm ở tầng hạ tầng, dẫn đến thay đổi hành vi sinh câu trả lời, phá vỡ định dạng JSON trích dẫn hoặc làm suy giảm đột ngột độ chính xác tìm kiếm mà không có bất kỳ thay đổi mã nguồn nào trong Git.

### 4.1 Bắt buộc ghim và ghi nhận `model_revision` (`AI-REV-301`)

Mọi cấu hình gọi mô hình ở cả môi trường staging và production **bắt buộc sử dụng định danh phiên bản bất biến (`model_revision`)** kèm mã băm cấu hình prompt (`prompt_sha256`):

- **Đối với API mô hình thương mại:** Bắt buộc chỉ định chính xác snapshot theo ngày hoặc mã phiên bản cố định (ví dụ `model_revision: "gemini-2.5-pro-2026-01-15"` hoặc `"claude-sonnet-4-20250514"`). Lệnh CI `eka-ai lint-config` tự động từ chối cấu hình chứa hậu tố `-latest` hoặc thiếu khóa `model_revision` (`AI-REV-301`).
- **Đối với mô hình tự triển khai (Self-Hosted Embedding / Reranker):** Bắt buộc ghim chính xác 40 ký tự commit hash của kho trọng số (`model_revision: "bge-m3@7c4e91a2..."`) cùng mã băm SHA-256 của tệp trọng số trong `model_registry.yaml`.
- **Ghi vết trong nhật ký phát hành và phản hồi hệ thống:** Mỗi lần triển khai production phải ghi nhận `model_revision`, `embedding_model_revision`, `reranker_revision` và `prompt_template_version` vào sổ đăng ký phát hành (`release_ledger.json`) và gắn vào siêu dữ liệu bản ghi kiểm toán của từng lượt truy vấn RAG (không chứa nội dung nhạy cảm) để phục vụ truy vết và tái lập sự cố.

```bash
eka-ai register-revision \
  --service rag-api \
  --model-revision "gemini-2.5-flash-2026-01-15" \
  --embedding-revision "bge-m3@7c4e91a2d8f0" \
  --security-ticket "AI-REVIEW-2026-014" \
  --prompt-manifest backend/prompts/manifest.lock
```

## 5. Kiểm duyệt mã do AI sinh ra

Mã nguồn do trợ lý AI gợi ý trên cổng nội bộ chịu chung tiêu chuẩn đánh giá `ENG-GIT-001`. Tác giả PR chịu trách nhiệm cuối cùng về mọi dòng mã:

- Xác minh không tồn tại gói thư viện ảo giác (package hallucination) ngoài kho nội bộ.
- Không sao chép mã mang giấy phép copyleft mạnh (GPL/AGPL) vào dịch vụ đóng.
- Đảm bảo độ phủ kiểm thử đơn vị đạt `80%` trên mô-đun lõi và giữ nguyên bộ lọc ACL.

## 6. Mã lỗi kiểm soát và Chế tài

- `AI-DLP-101`: Phát hiện dán mã nguồn mật, khóa bí mật hoặc PII vào công cụ AI công cộng; chặn tức thời và cảnh báo AppSec.
- `AI-SEC-201`: Thiếu phê duyệt đánh giá bảo mật `AI-REVIEW-*` trước khi đưa mô hình lên production; chặn triển khai trong `ENG-DEP-002`.
- `AI-REV-301`: Sử dụng bí danh động (`latest`) hoặc chưa ghi nhận `model_revision` vào sổ đăng ký phát hành; thất bại bước CI.
- `AI-EVAL-305`: Chất lượng đánh giá hồi quy giảm quá `2%` so với `model_revision` hiện hành; tự động chặn canary.

Cố ý lách DLP hoặc đưa mô hình chưa duyệt bảo mật lên production là vi phạm an toàn thông tin mức nghiêm trọng theo quy chế kỷ luật EKA Tech.
