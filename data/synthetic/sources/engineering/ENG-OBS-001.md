---
fixture_id: ENG-OBS-001
title: "Chuẩn giám sát hệ thống, Logging và Alerting nội bộ"
language: vi
group_slugs: ["engineering"]
version: 1
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# ENG-OBS-001: Chuẩn giám sát hệ thống, Logging và Alerting nội bộ

**Mã tài liệu:** ENG-OBS-001  
**Đơn vị sở hữu:** Site Reliability Engineering & Observability Platform (EKA Tech)  
**Phạm vi áp dụng:** Toàn bộ microservice backend, worker xử lý tài liệu, cổng API Envoy, cụm PostgreSQL/Redis và các dịch vụ suy luận AI chạy trên môi trường `staging` và `production` của EKA Tech.  
**Tài liệu liên quan:** ENG-INC-004 (Quy trình ứng cứu sự cố và trực On-Call), ENG-DEP-002 (Quy trình triển khai Production), ENG-SEC-001 (Quy trình xử lý lỗ hổng và sự cố bảo mật kỹ thuật).

## 1. Mục tiêu và kiến trúc Observability

Tài liệu này quy định chuẩn mực bắt buộc về ghi nhật ký có cấu trúc (structured JSON logging), che giấu dữ liệu nhạy cảm (redaction), quy tắc gắn nhãn Prometheus, thời hạn lưu trữ và chiến lược cảnh báo theo ngân sách lỗi SLO (SLO error budget). Mọi dịch vụ mới chỉ được triển khai lên production khi vượt qua kiểm tra `eka-obs verify --strict` trong CI.

Hệ thống giám sát nội bộ EKA Tech vận hành theo ba trụ cột liên kết bằng mã `trace_id` chuẩn W3C Trace Context:

- **Logs:** Thu thập từ `stdout`/`stderr` container qua Fluent Bit và lưu tập trung trên Grafana Loki.
- **Metrics:** Thu thập từ endpoint `/metrics` (OpenMetrics) vào cụm Prometheus/Mimir.
- **Traces:** Thu thập qua OpenTelemetry Collector về Grafana Tempo (lấy mẫu 100% lỗi `5xx`, 10% yêu cầu thành công).

## 2. Chuẩn Structured JSON Logging và Redaction bắt buộc

Toàn bộ dịch vụ backend (Python/FastAPI, Go, Node.js) **bắt buộc xuất log ra `stdout` dưới định dạng JSON một dòng (NDJSON)**, mã hóa UTF-8. Nghiêm cấm ghi log dạng chuỗi văn bản tự do (plaintext `print()`) hoặc ghi trực tiếp ra tệp cục bộ trên đĩa container.

### 2.1 Các trường bắt buộc trong bản ghi JSON Log

Mỗi bản ghi log phát sinh trong hệ thống phải chứa đầy đủ các trường chuẩn sau:

- `timestamp`: Mốc thời gian ISO-8601 theo múi giờ UTC chính xác đến mili giây (ví dụ `2026-01-20T09:14:22.418Z`).
- `level`: Mức độ log chuẩn hóa (`DEBUG`, `INFO`, `WARN`, `ERROR`, `CRITICAL`). Môi trường production chạy mặc định ở mức `INFO`; bật `DEBUG` tạm thời chỉ được phép trong tối đa 30 phút qua cờ động.
- `service` và `env`: Tên dịch vụ định danh theo `catalog-info.yaml` và môi trường (`staging` hoặc `production`).
- `trace_id` và `span_id`: Mã truy vết phân tán để liên kết tức thì giữa log, metric exemplar và trace.
- `event`: Tên sự kiện dạng `snake_case` bất biến (ví dụ `retrieval_rerank_completed`, `acl_filter_denied`).
- `error_code`: Mã lỗi nghiệp vụ hoặc hạ tầng khi `level` từ `WARN` trở lên.

### 2.2 Quy tắc Redaction dữ liệu nhạy cảm và PII (`OBS-LOG-401`)

Trước khi dòng log rời khỏi tiến trình ứng dụng, middleware `eka_logging.RedactingFilter` **bắt buộc ẩn danh hoặc thay thế bằng `[REDACTED]`** toàn bộ dữ liệu mật và thông tin định danh cá nhân (PII):

1. **Thông tin xác thực và khóa mật:** Mọi giá trị trong header `Authorization`, `Cookie`, `X-API-Key`, chuỗi `Bearer ...`, khóa bí mật JWT, mật khẩu kết nối cơ sở dữ liệu và khóa API của nhà cung cấp LLM.
2. **Dữ liệu định danh cá nhân (PII):** Địa chỉ email người dùng (chỉ cho phép ghi mã băm SHA-256 rút gọn 12 ký tự `email_hash`), số điện thoại, số căn cước công dân (CCCD/CMND), số tài khoản ngân hàng và nội dung văn bản đầy đủ của tài liệu mật (`confidential` ACL).
3. **Kiểm tra tự động:** Fluent Bit chạy bộ lọc phòng vệ tầng hai; bất kỳ dịch vụ nào phát sinh mẫu khóa mật hoặc email chưa che giấu trong staging sẽ làm thất bại bài kiểm tra smoke với mã lỗi `OBS-LOG-401` và bị chặn phát hành. Nếu phát hiện rò rỉ khóa mật vào log production, đội ngũ phải kích hoạt quy trình thu hồi trong 1 giờ theo `ENG-SEC-001`.

## 3. Quy tắc Prometheus và Kiểm soát Cardinality nhãn (`Low-Cardinality Labels`)

Prometheus và Mimir lưu trữ mỗi tổ hợp giá trị nhãn (label set) thành một chuỗi thời gian (time series) độc lập trong bộ nhớ RAM. Việc đưa các trường có độ phân tán cao (high-cardinality) vào nhãn metric có thể gây bùng nổ bộ nhớ (`OOMKilled`) và làm tê liệt hệ thống cảnh báo toàn công ty.

### 3.1 Quy định bắt buộc về nhãn Prometheus (`OBS-MET-302`)

- **Nhãn được phép dùng:** Chỉ sử dụng tập giá trị hữu hạn, đã biết trước và nhỏ hơn `50` giá trị trên mỗi chiều, bao gồm `service`, `env`, `method`, `route_template` (ví dụ `/api/v1/documents/{id}`), `status_class` (`2xx`, `4xx`, `5xx`), `error_code` và `acl_group`.
- **Nhãn bị nghiêm cấm tuyệt đối:** Cấm đưa `user_id`, `principal_id`, `request_id`, `trace_id`, `document_id`, `email`, địa chỉ IP khách hàng, đường dẫn URL thô chứa UUID hoặc câu hỏi người dùng vào bất kỳ nhãn Prometheus nào (`OBS-MET-302`).
- **Giới hạn kỹ thuật:** Mỗi microservice không được phát sinh quá `15.000` active time series trên mỗi cụm production. Công cụ `eka-obs lint-metrics` kiểm tra tự động danh sách nhãn tại bước CI; vi phạm vượt ngưỡng bị chặn tự động bởi `relabel_configs` của Prometheus với nhãn cảnh báo `series_dropped_total`.

```bash
eka-obs verify \
  --service rag-api \
  --check-json-schema \
  --check-redaction \
  --max-cardinality 15000
```

## 4. Chính sách lưu trữ dữ liệu giám sát (Retention Policy)

Nhằm cân bằng giữa chi phí hạ tầng lưu trữ đối tượng và yêu cầu điều tra sự cố hậu kiểm (postmortem, kiểm toán SOC 2), EKA Tech áp dụng thời hạn lưu trữ phân tầng rõ ràng trên môi trường production:

| Loại dữ liệu giám sát | Hệ thống lưu trữ | Thời hạn lưu trữ Production | Thời hạn Staging | Quy tắc nén / Xóa tự động | Mã kiểm soát |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Application & Access Logs** | Grafana Loki (S3 chunks) | **30 ngày** | 7 ngày | Compactor tự động xóa sau ngày thứ 30 | `OBS-RET-030` |
| **Prometheus Metrics** | Prometheus + Grafana Mimir | **90 ngày** (raw 15s: 14 ngày; downsample 5m: 90 ngày) | 14 ngày | Retention block compactor sau ngày thứ 90 | `OBS-RET-090` |
| **Distributed Traces** | Grafana Tempo | **14 ngày** | 3 ngày | Tự động cắt block sau 14 ngày | `OBS-RET-014` |
| **Security & Deploy Audit Logs** | S3 Immutable Audit Bucket | **365 ngày** (Object Lock) | 90 ngày | Khóa bất biến, tách biệt hoàn toàn khỏi Loki | `OBS-RET-365` |

Lưu ý: Thời hạn **30 ngày cho logs** và **90 ngày cho metrics** là mốc mặc định trên toàn bộ dịch vụ production. Các yêu cầu xuất dữ liệu log dài hơn phục vụ điều tra sự cố `SEV-1` phải sao lưu có chủ đích sang kho lưu trữ sự cố trước khi mốc 30 ngày kết thúc.

## 5. Chiến lược cảnh báo theo SLO và Ngân sách lỗi (Error Budget Alerting)

EKA Tech áp dụng phương pháp cảnh báo theo triệu chứng người dùng (symptom-based alerting) gắn trực tiếp với **SLO (Service Level Objective)** và tốc độ tiêu hao **ngân sách lỗi (error budget burn rate)** thay vì cấu hình các ngưỡng CPU/RAM tĩnh gây nhiễu giấc ngủ kỹ sư trực on-call.

### 5.1 Định nghĩa SLO chuẩn cho dịch vụ lõi

- **Availability SLO (`rag-api`, `auth-gateway`):** Tỷ lệ yêu cầu hợp lệ không gặp lỗi `5xx` đạt tối thiểu **99,9%** trong cửa sổ trượt **30 ngày** (tương đương tổng ngân sách lỗi `0,1%`, hay khoảng `43,2 phút` gián đoạn toàn phần mỗi tháng).
- **Latency SLO (`POST /api/v1/queries`):** Tối thiểu **95%** yêu cầu truy vấn hoàn thành dưới **800ms** (không tính thời gian stream token LLM bên ngoài) và **99%** yêu cầu đọc metadata dưới **250ms**.
- **Ingestion Freshness SLO:** **99%** tài liệu hợp lệ được phân tích, tạo vector và xuất bản hoàn tất trong vòng **5 phút** kể từ khi tải lên.

### 5.2 Quy tắc cảnh báo Multi-Window Error Budget Burn Rate

| Mức độ cảnh báo | Tốc độ đốt Error Budget (Burn Rate) | Cửa sổ đánh giá (Short / Long) | Tỷ lệ tiêu hao ngân sách 30 ngày | Kênh điều phối | Mã cảnh báo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Page khẩn cấp (`SEV-1`)** | **14,4x** | `5 phút` và `1 giờ` | Tiêu hao **2%** ngân sách trong 1 giờ | PagerDuty trực tiếp (SLA 5 phút) | `OBS-SLO-501` |
| **Page mức cao (`SEV-2`)** | **6,0x** | `30 phút` và `6 giờ` | Tiêu hao **5%** ngân sách trong 6 giờ | PagerDuty trực tiếp (SLA 15 phút) | `OBS-SLO-502` |
| **Cảnh báo Ticket (`SEV-3`)** | **3,0x** | `2 giờ` và `24 giờ` | Tiêu hao **10%** ngân sách trong 1 ngày | Tự động tạo Jira + Slack đội sở hữu | `OBS-SLO-503` |
| **Cảnh báo chậm (`Info`)** | **1,0x** | `6 giờ` và `72 giờ` | Có nguy cơ cạn ngân sách cuối chu kỳ 30 ngày | Báo cáo tổng hợp Slack hàng ngày | `OBS-SLO-504` |

### 5.3 Đóng băng tính năng khi cạn Error Budget

Khi dịch vụ Tier-1 tiêu hao vượt **100% ngân sách lỗi 30 ngày** (khả dụng dưới `99,9%`), đội sở hữu phải chuyển ưu tiên sprint sang hạng mục ổn định hệ thống (sửa lỗi gốc postmortem, tối ưu truy vấn, bổ sung kiểm thử) và tạm dừng triển khai tính năng rủi ro cao cho đến khi tốc độ đốt lỗi dưới `1,0x` trong 7 ngày liên tiếp.

## 6. Yêu cầu Runbook và Vệ sinh cảnh báo

Mọi quy tắc PrometheusRule phát cảnh báo PagerDuty (`OBS-SLO-501`, `OBS-SLO-502`) bắt buộc khai báo `annotations.runbook_url` trỏ tới tài liệu xử lý trong `runbooks/`. Cảnh báo thiếu runbook hoặc phát sinh trên 2 cảnh báo giả (false positive) trong một ca trực 7 ngày sẽ bị đánh dấu vi phạm (`INC-NOISE-210`) và phải hiệu chỉnh trong phiên Reliability Review hàng tuần.
