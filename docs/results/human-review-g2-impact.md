# G2 · Kết quả đối chiếu điều kiện nghiệp vụ và benchmark

Ngày lập: 2026-12-08 (Asia/Ho_Chi_Minh). Corpus snapshot: `2422a1c23dc3de30732b093f5e0997873aeea11b4d13a7dc747dcaa636ce317e`.

Đây là hồ sơ do agent chuẩn bị để người dùng đọc và đưa ra quyết định. Đồng ý phương án nghiệp vụ chưa phải Human Review accept toàn văn. G1 giữ nguyên phương án đã đồng ý và chờ xác nhận toàn văn. Không có quyết định accept chính thức được ghi trong lượt này. `review_log.jsonl` giữ nguyên, 0 bytes.

Phạm vi kiểm tra là tác động của G2 trên corpus và nhãn/evidence của 50 câu dev, 150 câu test, 20 hội thoại. Đây là đối chiếu tĩnh có mục tiêu, không chạy lại Automated Pre-review, ingestion hoặc retrieval. Không dùng kết quả test để tuning. Mọi đề xuất bên dưới chưa được áp dụng vào corpus, benchmark hoặc SPEC.

## Cập nhật sau xác nhận nghiệp vụ

Người dùng đồng ý kết quả ACL, giữ WFH/đào tạo/đánh giá, cho bổ sung equivalent evidence cho test-019, test-065, test-138, và chuyển VPN/OT sang G8. Bản annotation đã chuẩn bị tại [hồ sơ tổng hợp](human-review-consolidation.md), chưa materialize vào locked gold. Các nhận xét về thiếu mapping dưới đây mô tả snapshot gốc, Human Review vẫn chưa thực hiện.

## Kết luận cần xử lý trước freeze

Chưa thấy mâu thuẫn trực tiếp giữa quy tắc VPN G2 với IT Security/Engineering Security. Điều kiện trợ cấp 350 USD và các mốc đào tạo/đánh giá đã đồng nhất ở các bản đang hiệu lực. Có thiếu sót ở gold mapping về nguồn hỗ trợ tương đương. Ngoài ra, xác nhận giờ OT từ xa bằng VPN log chưa bao phủ trường hợp SaaS được phép dùng không VPN trên mạng nhà tin cậy. Vì còn điểm này, toàn văn G2 được xuất ở trạng thái candidate chờ xác nhận, chưa tuyên bố hoàn tất hoặc freeze.

## Các quyết định đề xuất

Tất cả `accept/revise` trong bảng là proposed decision của agent để người dùng duyệt, không phải Human Review đã thực hiện.

| ID | Proposed decision | Severity | Reason và source evidence | Proposed fix | Human confirmation required |
| --- | --- | --- | --- | --- | --- |
| G2-C01 | accept | medium | `GEN-HBK-001_v2` §5.1, ACL all, nay nêu 90% Kỹ thuật / 85% khối khác, SEC-101 7 ngày và cửa sổ 48–53/chốt 53. Các chi tiết mới này có thể được nhân viên thông thường đọc. | Chốt phạm vi chia sẻ nội bộ theo toàn văn. Không sử dụng các facts này làm negative unauthorized nếu câu hỏi có đủ điều kiện. | Có, xác nhận toàn văn và phạm vi chia sẻ. |
| G2-C02 | revise | medium | `test-019`, `test-065`, `test-138` chỉ map các đoạn HR-ONB-001, bỏ nguồn HBK §5.1 tương đương. Nhiều đoạn HR cùng văn bản cũng đủ hỗ trợ. SPEC §12.1 yêu cầu equivalent supporting chunk sets. | Bổ sung các nguồn tương đương sau khi người dùng duyệt span. Giữ nguyên đáp án 90/85, principal và split. Không thêm evidence unit bắt buộc chỉ vì xuất hiện một nguồn khác. | Có, duyệt gold evidence/mapping cuối cùng. |
| G2-C03 | accept | low | Các negative unauthorized `test-112..115` hỏi referral tiers, ARR/APAC, on-call stipend, wire dual-approval. Các facts đó không được thêm vào ba tài liệu G2. `test-146` thiếu khối nên chưa chọn được một tỷ lệ. | Giữ các nhãn abstain hiện tại trong phạm vi thay đổi G2. `test-146` cần hỏi rõ khối, có thể giải thích hai mức, không tự chọn một mức. | Có, khi duyệt từng benchmark cuối cùng. |
| G2-C04 | accept | low | HBK §3.2 và REM §5.1 cùng yêu cầu VPN ở mạng công cộng/không tin cậy hoặc truy cập staging/prod/repo/customer data kể cả tại nhà. SaaS thông thường được phê duyệt trên mạng nhà tin cậy được miễn nếu không có kiểm soát riêng. | Giữ G2.3, áp dụng đồng thời endpoint/MFA/quyền truy cập. Không suy diễn ngoại lệ SaaS thành miễn VPN cho repo/prod hay cho máy cá nhân. | Có, toàn văn G2. |
| G2-C05 | accept | low | ONB §2.1 và REM §1.2/§3.1: hoàn chi 350 USD chỉ sau thử việc và hợp đồng chính thức toàn thời gian có hiệu lực. Trong thử việc/intern chỉ mượn thiết bị theo quy trình và phê duyệt. | Giữ điều kiện đồng thời, một lần, chi phí hợp lệ, cửa sổ 90 ngày lịch kể từ qua thử việc. Không suy diễn được duyệt WFH là đủ điều kiện nhận tiền. | Có, toàn văn G2 và các QA liên quan. |
| G2-C06 | accept | low | HBK §5.1, ONB §3.1/§3.3 và ETH §1.2: SEC-101 trong 7 ngày làm việc và trước project-data access. ETH-101/PRD-101 trong 14 ngày làm việc. ETH còn có trần 30 ngày lịch. Review trong 48–53, ngày 50 dự kiến, hội đồng 53, hợp đồng 60. | Giữ cả hai hạn của ETH, hạn đến trước phải được đáp ứng. Bản cũ đã bị thay thế không được dùng làm quy định hiện hành. | Có, toàn văn G2. |
| G2-C07 | accept | low | `test-031` và `test-mt-01:3` có principal employee_general chỉ all, không đọc HR-ONB-001 VI. Nguồn đủ trả lời 350 USD của họ vẫn là REM EN. HBK không nêu 350 USD. | Giữ cross_lingual_vi_to_en cho các mục này. Nếu sau này đưa 350 USD vào tài liệu VI all thì phải xét lại nhãn. | Có, khi duyệt benchmark. |
| G2-C08 | revise | medium | `GEN-HOL-001` §5.1 ghi “Xác nhận giờ thực tế căn cứ dữ liệu quẹt thẻ tại văn phòng hoặc nhật ký VPN khi làm từ xa.” REM/HBK cho phép SaaS không VPN trên mạng nhà tin cậy. Quy trình xác nhận OT chưa nói lấy bằng chứng nào cho trường hợp đó. Đây là khoảng trống vận hành, chưa phải hai quy tắc VPN trực tiếp phủ định nhau. | Đưa sang G8 để chốt: (A) công nhận thêm EKA-Time/nhật ký ứng dụng được duyệt và quản lý xác nhận cho OT SaaS hợp lệ không VPN, hoặc (B) quy định riêng OT từ xa phải có VPN. Chưa áp dụng lựa chọn nào. | Có, cần quyết định nghiệp vụ G8. |

## Facts hạn chế được đưa sang ACL all

- Trước sửa: HBK §5.1 đã nêu thử việc 60 ngày, 85%, ba khóa trong 14 ngày, đánh giá ngày 50. HR-ONB v2 có mức 90% Kỹ thuật, SEC 7 ngày và hội đồng ngày 53 trong ACL hr.
- Sau sửa: HBK §5.1 cập nhật 90%/85%, SEC 7 ngày, cửa sổ 48–53 và chốt ngày 53. Việc viện dẫn HR trong HBK không làm đoạn HBK trở thành ACL hr. GEN-ETH-001 §1.2, cũng ACL all, nay còn nhắc SEC-101 7 ngày và deadline ETH, nên phạm vi chia sẻ các mốc đào tạo cần xét cả nguồn này ở G8. Đây là mở phạm vi chia sẻ các facts chọn lọc tới mọi principal có nhóm all, không mở cả tài liệu HR.
- Trợ cấp 350 USD đã ở REM EN ACL all từ trước. Bổ sung vào ONB VI ACL hr không làm mở thêm người đọc, cũng không làm câu hỏi của employee_general có nguồn VI tương đương.
- NDA trước ngày đầu vẫn ở ONB hr và MGT-IP management. HBK không được thêm nội dung NDA. Chi tiết Mentor, tiêu chí chấm điểm và quy trình HR không tự thành công khai chỉ vì HBK có dẫn mã HR-ONB.
- all là phạm vi nhân sự nội bộ được cấp quyền. Không có thay đổi nào ở đây cấp quyền truy cập Internet công khai.

## Đối chiếu VPN toàn corpus

Đã tìm các điều khoản VPN, remote access và Zero Trust trên toàn bộ 52 file nguồn, sau đó đọc điều khoản liên quan trong các bản đang hiệu lực.

| Nguồn | Điều khoản và kết quả |
| --- | --- |
| GEN-HBK-001 v2 §3.2 | Cùng phạm vi VPN với REM. |
| GEN-REM-001 v1 §5.1 | Quy tắc VPN chính, ngoại lệ SaaS có điều kiện. §2.2 còn cần VP/InfoSec/Finance-Tax khi work from abroad. |
| GEN-IT-001 v2 §4.1/§4.2/§5.2 | MFA, FileVault/BitLocker, MDM, EDR, máy công ty. Cấm VPN/repo/prod từ máy tính cá nhân. Ngoại lệ SaaS của G2 không bãi bỏ các kiểm soát này. |
| ENG-SEC-001 v1 §1/§4 | Quản lý security incidents và hạ tầng kỹ thuật. Không đưa ra quy tắc VPN cạnh tranh. Incidents có source/prod/customer corpus vẫn theo Engineering Security. |
| ENG-AI-001 v1 §2/§3 | DPA/ZDR, AI Gateway, AI Security Approval vẫn áp dụng. VPN không thay thế quyền dùng AI hoặc quyền dùng dữ liệu. |
| GEN-TRV-002 §2.3 | Phải cấu hình WireGuard trước công tác nước ngoài, phù hợp. |
| HR-ONB-002 §3.2; HR-OFF-001 §4 | Thời hạn tài khoản, cấp/thu hồi quyền, không mở rộng phạm vi miễn VPN. |
| MGT-BCP-001 §3.1 | Fallback VPN/SSO cho continuity, không cấp quyền sử dụng máy cá nhân hay miễn kiểm soát dữ liệu. |
| GEN-HOL-001 §5.1 | Cần chốt phương thức xác nhận OT ở G2-C08. |

## Timeline đào tạo và đánh giá

| Mốc | Quy tắc hiện hành | Nguồn |
| --- | --- | --- |
| Trước ngày đầu | NDA/IP ký trước ngày làm việc đầu tiên, trước khi giao nội bộ hoặc bật quyền. IT được chuẩn bị tài khoản trước, chỉ activate sau HRBP xác nhận. | HR-ONB §3.1; MGT-IP §2 |
| SEC-101 | 7 ngày làm việc đầu, hoàn tất trước khi mở project-data access. | HR-ONB §3.1; HBK §5.1 |
| ETH-101, PRD-101 | 14 ngày làm việc. ETH còn phải đáp ứng trần 30 ngày lịch, kể cả kỳ có nhiều ngày nghỉ. | HBK §5.1; ONB §3.1; ETH §1.2 |
| Phản hồi | Ngày 15, đánh giá giữa kỳ ngày 30. | HR-ONB §3.3 |
| Đánh giá cuối | Cửa sổ 48–53, ngày 50 dự kiến, chốt hội đồng ngày 53. | HBK §5.1; ONB §3.3 |
| Không đạt | Quản lý báo HRBP chậm nhất ngày 52, thông báo chấm dứt trước ít nhất 3 ngày làm việc. Không suy diễn rằng mọi lịch nghỉ lễ tự bảo đảm khoảng báo trước, HR phải lập lịch đáp ứng đồng thời. | ONB §5 |
| Qua thử việc | Hợp đồng ngày 60, stipend chỉ khi hợp đồng chính thức có hiệu lực. | ONB §3.3/§5; REM §1.2 |

## Benchmark bị ảnh hưởng

Phân loại dưới đây chỉ để tổ chức việc review, không phải kết quả chạy retrieval.

- Trực tiếp dẫn ba tài liệu G2: 13 câu đơn (3 dev, 10 test) và 2 hội thoại (6 turns): dev-014, dev-032, dev-033; test-013, test-019, test-031, test-041, test-056, test-065, test-067, test-083, test-135, test-138; dev-mt-01:1..3; test-mt-01:1..3.
- Thay đổi public salary/evidence: test-019, test-065, test-138. Các câu này có principal HR nên vẫn được phép đọc HR và all. test-065 vẫn cần HR-REC cho thưởng giới thiệu, không thể trả lời toàn bộ chỉ từ HBK.
- test-083: câu hỏi yêu cầu theo bảng tổng hợp HR. Giữ nguồn bảng cho tác vụ table_numeric. HBK chỉ hỗ trợ phần SEC 7 ngày, không hỗ trợ 45 ngày Mentor. Có thể bổ sung nguồn prose tương đương nếu protocol chấp nhận, không được tính HBK là đủ toàn câu. HR §3.2 còn hỗ trợ Mentor. Cần chốt annotation evidence theo tác vụ đã duyệt.
- Tác động gián tiếp: test-146 (ambiguous salary), test-112..115 (unauthorized negatives), test-005 (thưởng sau qua thử việc), dev-007/test-042/dev-mt-04:3 (contractor onboarding và quyền), dev-005/dev-024/dev-029/test-035/test-085 (cùng nguồn OT, xem G8, chưa đổi đáp án vì khoảng trống này). Các nhóm liên quan chính là probation-salary, remote_ergonomic_stipend, wfh_weekly_quota, wfh-current-probation-start, wfh-registration-and-customer-exception, test-onboarding-milestones-table, holiday_overtime và contractor-access-expiry.
- Không đổi family hoặc split của mục nào trong lượt này. probation-salary và stipend vẫn được gán test, dev lunch vẫn là lunch_allowance. Chưa thấy G2 tạo mới câu dev hỏi cùng salary/stipend test. Đây là kết luận ở phạm vi G2, không phải chứng nhận lại toàn bộ dataset.

## Thiếu nguồn hỗ trợ tương đương: bằng chứng cụ thể

Chunk HBK công khai hỗ trợ salary: `ec9378d7-2275-5e9d-badf-9a50cf2918d8`, version_id `ee306c0c-c5aa-5c7d-847a-26734f2b002b`, trang 2, §5.1. Đoạn trích đầy đủ:

> Theo HR-ONB-001 v2.0, thời gian thử việc tiêu chuẩn là 60 ngày dương lịch với mức 90% lương chính thức cho khối Kỹ thuật và 85% cho các khối khác.

Nguồn HR cùng phiên bản còn có các chunk đủ dữ kiện lương:

- `b130be42-256a-503d-9ba3-5c1f42d61973`: tóm tắt §1.2.
- `20307dda-b394-5923-955a-2c8690aed231`: chi tiết §2.1.
- `90b482ee-8fb7-5600-b7be-6022f5d8f549`: bảng §4.

Các ứng viên phải được đọc theo toàn văn, điều kiện từng question và evidence unit trước khi chốt. test-019 hiện chỉ map chunk tóm tắt, test-065 phần salary/test-138 chỉ map chunk chi tiết. Cần mô tả các chunk này là lựa chọn thay thế đủ hỗ trợ, không biến chúng thành các unit đồng thời bắt buộc. Vì có thiếu sót mapping nên không thể coi benchmark đã sẵn sàng freeze. Báo cáo không thực thi sửa gold hay chọn cấu hình.

### Gold mapping hiện tại cho các câu salary

#### test-019

```json
{
  "question_id": "test-019",
  "split": "test",
  "evaluation_group": "ordinary_answerable",
  "fact_family": "probation-salary",
  "evidence_units": [
    {
      "evidence_id": "E-T019-1",
      "fixture_id": "HR-ONB-001",
      "version": 2,
      "version_id": "02f91fe0-9324-56af-9acb-191fe51d8553",
      "document_id": "1027c68f-4cc1-57c5-810e-dfa42200c518",
      "chunk_ids": [
        "b130be42-256a-503d-9ba3-5c1f42d61973"
      ]
    }
  ],
  "all_relevant_chunk_ids": [
    "b130be42-256a-503d-9ba3-5c1f42d61973"
  ]
}
```

#### test-065

```json
{
  "question_id": "test-065",
  "split": "test",
  "evaluation_group": "ordinary_answerable",
  "fact_family": "probation-salary",
  "evidence_units": [
    {
      "evidence_id": "E-T065-1",
      "fixture_id": "HR-ONB-001",
      "version": 2,
      "version_id": "02f91fe0-9324-56af-9acb-191fe51d8553",
      "document_id": "1027c68f-4cc1-57c5-810e-dfa42200c518",
      "chunk_ids": [
        "20307dda-b394-5923-955a-2c8690aed231"
      ]
    },
    {
      "evidence_id": "E-T065-2",
      "fixture_id": "HR-ONB-001",
      "version": 2,
      "version_id": "02f91fe0-9324-56af-9acb-191fe51d8553",
      "document_id": "1027c68f-4cc1-57c5-810e-dfa42200c518",
      "chunk_ids": [
        "20307dda-b394-5923-955a-2c8690aed231"
      ]
    },
    {
      "evidence_id": "E-T065-3",
      "fixture_id": "HR-REC-001",
      "version": 1,
      "version_id": "80a7e693-f3d8-598d-8405-3e1f01483d3a",
      "document_id": "efa947f1-67f4-5dff-be2f-4a999f557e8e",
      "chunk_ids": [
        "26c95da3-0bc5-52f0-9ce7-e53887f036e6"
      ]
    }
  ],
  "all_relevant_chunk_ids": [
    "20307dda-b394-5923-955a-2c8690aed231",
    "26c95da3-0bc5-52f0-9ce7-e53887f036e6"
  ]
}
```

#### test-138

```json
{
  "question_id": "test-138",
  "split": "test",
  "evaluation_group": "version_resolvable",
  "fact_family": "probation-salary",
  "evidence_units": [
    {
      "evidence_id": "E-test-138-1",
      "fixture_id": "HR-ONB-001",
      "version": 2,
      "version_id": "02f91fe0-9324-56af-9acb-191fe51d8553",
      "document_id": "1027c68f-4cc1-57c5-810e-dfa42200c518",
      "chunk_ids": [
        "20307dda-b394-5923-955a-2c8690aed231"
      ]
    }
  ],
  "all_relevant_chunk_ids": [
    "20307dda-b394-5923-955a-2c8690aed231"
  ]
}
```

## Phụ lục · toàn bộ nội dung QA trực tiếp và các mục ACL/abstention cần đối chiếu

### dev-007

```json
{
  "review_id": "dev-007",
  "source_path": "data/benchmark/dev/questions.jsonl",
  "principal_fixture": "employee_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "contractor-access-expiry",
  "item": {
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

### dev-014

```json
{
  "review_id": "dev-014",
  "source_path": "data/benchmark/dev/questions.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "lunch_allowance",
  "item": {
    "id": "dev-014",
    "split": "dev",
    "language": "vi",
    "category": "semantic",
    "principal_fixture": "employee_general",
    "question": "Ngay nghi phep nam, nghi le co luong va ngay lam viec 0,5 ngay cong duoc tinh tro cap an trua nhu the nao?",
    "answerable": true,
    "gold_answer": "Ngày phép năm, nghỉ lễ có lương, nghỉ ốm BHXH và nghỉ không lương không hưởng trợ cấp ăn trưa; làm việc 0,5 ngày công hưởng 30.000 VND.",
    "gold_evidence": [
      {
        "evidence_id": "E014",
        "fixture_id": "GEN-HBK-001",
        "version": 2,
        "evidence_text": "Ngày phép\nnăm, nghỉ lễ có lương, nghỉ ốm BHXH và nghỉ không lương không hưởng trợ cấp ăn trưa. Làm việc 0,5 ngày\ncông hưởng 30.000 VND.",
        "locator": {
          "page": 2,
          "section": "4.1 Mức trợ cấp ăn trưa cập nhật"
        },
        "page": 2,
        "section": "4.1 Mức trợ cấp ăn trưa cập nhật"
      }
    ],
    "fact_family": "lunch_allowance",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "semantic",
      "vi_unaccented"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized general employee asking unaccented Vietnamese query against active GEN-HBK-001 v2.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### dev-032

```json
{
  "review_id": "dev-032",
  "source_path": "data/benchmark/dev/questions.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "lunch_allowance",
  "item": {
    "id": "dev-032",
    "split": "dev",
    "language": "vi",
    "category": "table_numeric",
    "principal_fixture": "employee_general",
    "question": "Neu mot nhan vien lam viec du 22 ngay cong thuc te trong mot thang nam 2026 thi tong so tien tro cap an trua nhan duoc la bao nhieu VND va chi tra vao luc nao?",
    "answerable": true,
    "gold_answer": "Với 22 ngày công thực tế (60.000 VND/ngày), tổng trợ cấp ăn trưa là 1.320.000 VND, được chi trả gộp vào bảng lương ngày làm việc cuối tháng.",
    "gold_evidence": [
      {
        "evidence_id": "E032",
        "fixture_id": "GEN-HBK-001",
        "version": 2,
        "evidence_text": "Khoản trợ cấp chi trả gộp vào bảng lương ngày làm việc cuối tháng. Với 22 ngày\ncông thực tế, tổng trợ cấp ăn trưa là 1.320.000 VND.",
        "locator": {
          "page": 2,
          "section": "4.1 Mức trợ cấp ăn trưa cập nhật"
        },
        "page": 2,
        "section": "4.1 Mức trợ cấp ăn trưa cập nhật"
      }
    ],
    "fact_family": "lunch_allowance",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "table_numeric",
      "vi_unaccented"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized general employee asking unaccented Vietnamese numeric calculation against GEN-HBK-001 v2.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### dev-033

```json
{
  "review_id": "dev-033",
  "source_path": "data/benchmark/dev/questions.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "lunch_allowance",
  "item": {
    "id": "dev-033",
    "split": "dev",
    "language": "vi",
    "category": "version_sensitive",
    "principal_fixture": "employee_general",
    "question": "Theo Sổ tay nhân viên GEN-HBK-001 phiên bản đang có hiệu lực hiện tại, mức trợ cấp ăn trưa cho mỗi ngày công làm việc thực tế là bao nhiêu?",
    "answerable": true,
    "gold_answer": "Theo Phiên bản 2.0 hiệu lực từ 01/01/2026, mức trợ cấp ăn trưa là 60.000 VND/ngày công làm việc thực tế (tăng 15.000 VND/ngày so với mức 45.000 VND/ngày của Phiên bản 1.0 năm 2025), áp dụng thống nhất cho ngày làm việc tại văn phòng và ngày WFH hợp lệ.",
    "gold_evidence": [
      {
        "evidence_id": "E033",
        "fixture_id": "GEN-HBK-001",
        "version": 2,
        "evidence_text": "Từ ngày 01/01/2026, mức trợ cấp ăn trưa là 60.000 VND/ngày công làm việc thực tế (tăng 15.000 VND/ngày\nso với phiên bản 1.0), áp dụng thống nhất cho ngày làm việc tại văn phòng và ngày WFH hợp lệ.",
        "locator": {
          "page": 2,
          "section": "4.1 Mức trợ cấp ăn trưa cập nhật"
        },
        "page": 2,
        "section": "4.1 Mức trợ cấp ăn trưa cập nhật"
      }
    ],
    "fact_family": "lunch_allowance",
    "expected_policy": "answer_current_version",
    "evaluation_group": "version_resolvable",
    "strata": [
      "version_sensitive"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Multi-version policy GEN-HBK-001 updated lunch allowance from 45.000 VND (v1, 2025) to 60.000 VND (v2, effective 2026-01-01); must answer current version as of 2026-01-01.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-013

```json
{
  "review_id": "test-013",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "wfh_weekly_quota",
  "item": {
    "id": "test-013",
    "split": "test",
    "language": "vi",
    "category": "exact_code",
    "principal_fixture": "employee_general",
    "question": "Theo Sổ tay nhân viên GEN-HBK-001, nhân viên chính thức đã hoàn thành thử việc được đăng ký tối đa bao nhiêu ngày làm việc tại nhà (WFH) mỗi tuần?",
    "answerable": true,
    "gold_answer": "Nhân viên chính thức đã hoàn thành thử việc được đăng ký tối đa 02 ngày làm việc tại nhà (WFH) mỗi tuần.",
    "gold_evidence": [
      {
        "evidence_id": "E-T013-1",
        "fixture_id": "GEN-HBK-001",
        "version": 2,
        "evidence_text": "Nhân viên chính thức đã hoàn thành thử việc được đăng ký tối đa 02 ngày làm việc tại nhà (WFH) mỗi tuần.",
        "locator": {
          "page": 1,
          "section": "3.1 Hạn mức WFH mở rộng"
        },
        "page": 1,
        "section": "3.1 Hạn mức WFH mở rộng"
      }
    ],
    "fact_family": "wfh_weekly_quota",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "exact_code"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized general handbook GEN-HBK-001 v2 states the 2-day/week WFH allowance for permanent employees.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-019

```json
{
  "review_id": "test-019",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "probation-salary",
  "item": {
    "id": "test-019",
    "split": "test",
    "language": "vi",
    "category": "exact_code",
    "principal_fixture": "employee_hr",
    "question": "Theo quy trình HR-ONB-001, mức hưởng lương trong thời gian thử việc đối với khối Kỹ thuật và các khối còn lại là bao nhiêu phần trăm?",
    "answerable": true,
    "gold_answer": "Mức hưởng lương thử việc là 90% mức lương chính thức cho các vị trí thuộc khối Kỹ thuật và 85% mức lương chính thức cho các khối còn lại.",
    "gold_evidence": [
      {
        "evidence_id": "E-T019-1",
        "fixture_id": "HR-ONB-001",
        "version": 2,
        "evidence_text": "Nâng mức hưởng thử việc lên **90% mức lương chính thức cho các vị trí thuộc khối Kỹ thuật**, trong khi giữ mức **85% mức lương chính thức cho các khối còn lại**",
        "locator": {
          "section": "1.2 Tóm tắt 4 nội dung thay đổi so với Phiên bản 1.0",
          "paragraph_start": 8,
          "paragraph_end": 10
        },
        "section": "1.2 Tóm tắt 4 nội dung thay đổi so với Phiên bản 1.0",
        "paragraph_start": 8,
        "paragraph_end": 10
      }
    ],
    "fact_family": "probation-salary",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "exact_code"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized HR onboarding policy HR-ONB-001 v2 states the 90% technical and 85% non-technical probation salary rates.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-031

```json
{
  "review_id": "test-031",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "remote_ergonomic_stipend",
  "item": {
    "id": "test-031",
    "split": "test",
    "language": "vi",
    "category": "semantic",
    "principal_fixture": "employee_general",
    "question": "Sau khi hoàn thành thử việc, nhân viên chính thức toàn thời gian được nhận khoản hỗ trợ một lần bao nhiêu tiền để trang bị bàn ghế công thái học làm việc tại nhà?",
    "answerable": true,
    "gold_answer": "EKA Tech cung cấp khoản hỗ trợ một lần trị giá 350 USD cho thiết bị công thái học làm việc tại nhà sau khi nhân viên chính thức toàn thời gian hoàn thành thử việc.",
    "gold_evidence": [
      {
        "fixture_id": "GEN-REM-001",
        "version": 1,
        "evidence_text": "EKA Tech provides a **one-time $350 USD ergonomic home-office stipend** (reimbursed in VND at the Vietcombank selling exchange rate on the expense submission date, or in USD for international payroll personnel) to every regular full-time employee after completing probation.",
        "evidence_id": "E-T031-1",
        "locator": {
          "section": "3.1 Stipend Amount, Timing, and Reimbursement Rules",
          "line_start": 37,
          "line_end": 43
        },
        "section": "3.1 Stipend Amount, Timing, and Reimbursement Rules",
        "line_start": 37,
        "line_end": 43
      }
    ],
    "fact_family": "remote_ergonomic_stipend",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "semantic",
      "cross_lingual_vi_to_en"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "Authorized English remote work guide GEN-REM-001 v1 states the one-time $350 USD ergonomic stipend.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-041

```json
{
  "review_id": "test-041",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "test-mentor-buddy-duration",
  "item": {
    "id": "test-041",
    "split": "test",
    "language": "vi",
    "category": "semantic",
    "principal_fixture": "employee_hr",
    "question": "Nhân viên mới gia nhập công ty sẽ được phân công người đồng hành (Mentor Buddy) trong thời gian bao nhiêu ngày đầu tiên?",
    "answerable": true,
    "gold_answer": "Mọi nhân viên mới bắt buộc được phân công một Mentor Buddy đồng hành trong 45 ngày đầu tiên với lịch họp định kỳ ghi nhận trên EKA HRM.",
    "gold_evidence": [
      {
        "evidence_id": "E-T041-1",
        "fixture_id": "HR-ONB-001",
        "version": 2,
        "evidence_text": "Mọi nhân viên mới bắt buộc được phân công một **Mentor Buddy đồng hành trong 45 ngày đầu tiên** với lịch họp định kỳ được ghi nhận trên EKA HRM.",
        "locator": {
          "section": "1.2 Tóm tắt 4 nội dung thay đổi so với Phiên bản 1.0",
          "paragraph_start": 8,
          "paragraph_end": 10
        },
        "section": "1.2 Tóm tắt 4 nội dung thay đổi so với Phiên bản 1.0",
        "paragraph_start": 8,
        "paragraph_end": 10
      }
    ],
    "fact_family": "test-mentor-buddy-duration",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "semantic"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Authorized HR onboarding guide HR-ONB-001 v2 mandates a 45-day Mentor Buddy program for new hires.",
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
  "evaluation_as_of": "2026-01-01",
  "fact_family": "test-contractor-nda-requirement",
  "item": {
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

### test-056

```json
{
  "review_id": "test-056",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "wfh-registration-and-customer-exception",
  "item": {
    "id": "test-056",
    "split": "test",
    "language": "vi",
    "category": "multi_evidence",
    "principal_fixture": "employee_general",
    "question": "Theo Sổ tay nhân viên năm 2026, nhân viên cần khai báo lịch WFH tuần sau trước thời điểm nào, phải trực tuyến trong khung giờ lõi nào và Trưởng bộ phận cần thông báo trước bao lâu nếu điều chỉnh lịch WFH vì sự kiện khách hàng đột xuất?",
    "answerable": true,
    "gold_answer": "Nhân viên khai báo lịch WFH tuần sau trên EKA-HR trước 16:00 Thứ Sáu và trực tuyến trong khung giờ lõi 10:00–16:00 vào ngày WFH. Trưởng bộ phận phải thông báo trước 24 giờ khi điều chỉnh lịch do sự kiện khách hàng đột xuất.",
    "gold_evidence": [
      {
        "fixture_id": "GEN-HBK-001",
        "version": 2,
        "evidence_text": "1. Trước 16:00 Thứ Sáu hằng tuần, nhân viên khai báo 02 ngày WFH của tuần kế tiếp trên `EKA-HR`.",
        "evidence_id": "E-T056-1",
        "locator": {
          "page": 2,
          "section": "1. Trước 16:00 Thứ Sáu hằng tuần, nhân viên khai báo 02 ngày WFH của tuần kế tiếp trên `EKA-HR`. 2. Các"
        },
        "page": 2,
        "section": "1. Trước 16:00 Thứ Sáu hằng tuần, nhân viên khai báo 02 ngày WFH của tuần kế tiếp trên `EKA-HR`. 2. Các"
      },
      {
        "fixture_id": "GEN-HBK-001",
        "version": 2,
        "evidence_text": "Trong ngày WFH, nhân viên trực tuyến đầy đủ khung giờ lõi 10:00–16:00",
        "evidence_id": "E-T056-2",
        "locator": {
          "page": 2,
          "section": "1. Trước 16:00 Thứ Sáu hằng tuần, nhân viên khai báo 02 ngày WFH của tuần kế tiếp trên `EKA-HR`. 2. Các"
        },
        "page": 2,
        "section": "1. Trước 16:00 Thứ Sáu hằng tuần, nhân viên khai báo 02 ngày WFH của tuần kế tiếp trên `EKA-HR`. 2. Các"
      },
      {
        "fixture_id": "GEN-HBK-001",
        "version": 2,
        "evidence_text": "Trưởng bộ phận có quyền điều chỉnh lịch WFH với thông báo trước 24 giờ khi có sự kiện khách hàng đột xuất.",
        "evidence_id": "E-T056-3",
        "locator": {
          "page": 2,
          "section": "1. Trước 16:00 Thứ Sáu hằng tuần, nhân viên khai báo 02 ngày WFH của tuần kế tiếp trên `EKA-HR`. 2. Các"
        },
        "page": 2,
        "section": "1. Trước 16:00 Thứ Sáu hằng tuần, nhân viên khai báo 02 ngày WFH của tuần kế tiếp trên `EKA-HR`. 2. Các"
      }
    ],
    "fact_family": "wfh-registration-and-customer-exception",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "multi_evidence"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "GEN-HBK-001 v2 is available to the general employee principal and sets the WFH scheduling requirements and customer-event exception in section 3.2.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-065

```json
{
  "review_id": "test-065",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "probation-salary",
  "item": {
    "id": "test-065",
    "split": "test",
    "language": "vi",
    "category": "multi_evidence",
    "principal_fixture": "employee_hr",
    "question": "Theo quy trình hội nhập HR-ONB-001 áp dụng từ 01/01/2026, mức lương trong 60 ngày thử việc ở khối Kỹ thuật và các khối khác là bao nhiêu phần trăm lương chính thức? Với ứng viên được giới thiệu thành công, mức thưởng cấp Junior, Senior và Lead là bao nhiêu?",
    "answerable": true,
    "gold_answer": "Thử việc 60 ngày hưởng 90% lương chính thức ở khối Kỹ thuật và 85% ở các khối khác. Mức thưởng giới thiệu thành công là 5.000.000 VND cho Junior, 12.000.000 VND cho Senior và 20.000.000 VND cho Lead.",
    "gold_evidence": [
      {
        "evidence_id": "E-T065-1",
        "fixture_id": "HR-ONB-001",
        "version": 2,
        "evidence_text": "Kể từ ngày 01/01/2026, nhân viên thử việc 60 ngày được hưởng 90% mức lương chính thức đối với các vị trí thuộc khối Kỹ thuật",
        "locator": {
          "section": "2.1 Thời gian thử việc và phân loại mức lương",
          "paragraph_start": 12,
          "paragraph_end": 15
        },
        "section": "2.1 Thời gian thử việc và phân loại mức lương",
        "paragraph_start": 12,
        "paragraph_end": 15
      },
      {
        "evidence_id": "E-T065-2",
        "fixture_id": "HR-ONB-001",
        "version": 2,
        "evidence_text": "và 85% mức lương chính thức đối với các khối khác (Kinh doanh, Vận hành, Tài chính, Nhân sự, Pháp chế và Marketing).",
        "locator": {
          "section": "2.1 Thời gian thử việc và phân loại mức lương",
          "paragraph_start": 12,
          "paragraph_end": 15
        },
        "section": "2.1 Thời gian thử việc và phân loại mức lương",
        "paragraph_start": 12,
        "paragraph_end": 15
      },
      {
        "evidence_id": "E-T065-3",
        "fixture_id": "HR-REC-001",
        "version": 1,
        "evidence_text": "5.000.000 VND (5 triệu đồng) cho cấp Junior, 12.000.000 VND (12 triệu đồng) cho cấp Senior và 20.000.000\nVND (20 triệu đồng) cho cấp Lead, chi trả một lần sau khi ứng viên hoàn tất thử việc.",
        "locator": {
          "page": 2,
          "section": "5.000.000 VND (5 triệu đồng) cho cấp Junior, 12.000.000 VND (12 triệu đồng) cho cấp Senior và 20.000.000"
        },
        "page": 2,
        "section": "5.000.000 VND (5 triệu đồng) cho cấp Junior, 12.000.000 VND (12 triệu đồng) cho cấp Senior và 20.000.000"
      }
    ],
    "fact_family": "probation-salary",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "multi_evidence"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "HR employee is authorized for both HR-ONB-001 v2 (hr) and HR-REC-001 v1 (hr, management), combining 2026 probation pay tiers and referral bonus tiers.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-067

```json
{
  "review_id": "test-067",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "remote_ergonomic_stipend",
  "item": {
    "id": "test-067",
    "split": "test",
    "language": "en",
    "category": "multi_evidence",
    "principal_fixture": "employee_general",
    "question": "How much is the one-time ergonomic home-office stipend after completing probation, within how many days must newly confirmed employees submit their claim, and are monthly residential Internet bills or ergonomic chairs covered?",
    "answerable": true,
    "gold_answer": "EKA Tech provides a one-time $350 USD ergonomic home-office stipend after completing probation, and newly confirmed employees must submit their EXP-WFA claim within 90 calendar days. Ergonomic office chairs with lumbar support are eligible, whereas monthly residential Internet bills are excluded (stipend covers physical ergonomic hardware only).",
    "gold_evidence": [
      {
        "evidence_id": "E-T067-1",
        "fixture_id": "GEN-REM-001",
        "version": 1,
        "evidence_text": "EKA Tech provides a **one-time $350 USD ergonomic home-office stipend** (reimbursed in VND at the Vietcombank selling exchange rate on the expense submission date",
        "locator": {
          "section": "3.1 Stipend Amount, Timing, and Reimbursement Rules",
          "line_start": 37,
          "line_end": 43
        },
        "section": "3.1 Stipend Amount, Timing, and Reimbursement Rules",
        "line_start": 37,
        "line_end": 43
      },
      {
        "evidence_id": "E-T067-2",
        "fixture_id": "GEN-REM-001",
        "version": 1,
        "evidence_text": "**Claim Window**: Newly confirmed regular employees must purchase eligible items and submit their expense claim (`EXP-WFA`) on `EKA-Finance` within **90 calendar days** of passing probation",
        "locator": {
          "section": "3.1 Stipend Amount, Timing, and Reimbursement Rules",
          "line_start": 37,
          "line_end": 43
        },
        "section": "3.1 Stipend Amount, Timing, and Reimbursement Rules",
        "line_start": 37,
        "line_end": 43
      },
      {
        "evidence_id": "E-T067-3",
        "fixture_id": "GEN-REM-001",
        "version": 1,
        "evidence_text": "| Seating & Desks | Ergonomic office chair with lumbar support, sit-stand desk converter, compact work desk, ergonomic footrest |",
        "locator": {
          "section": "3.2 Eligible vs. Ineligible Expense Matrix",
          "line_start": 45,
          "line_end": 53
        },
        "section": "3.2 Eligible vs. Ineligible Expense Matrix",
        "line_start": 45,
        "line_end": 53
      },
      {
        "evidence_id": "E-T067-4",
        "fixture_id": "GEN-REM-001",
        "version": 1,
        "evidence_text": "| Utilities & Services | None (stipend covers physical ergonomic hardware only) | Monthly residential Internet bills, electricity bills",
        "locator": {
          "section": "3.2 Eligible vs. Ineligible Expense Matrix",
          "line_start": 45,
          "line_end": 53
        },
        "section": "3.2 Eligible vs. Ineligible Expense Matrix",
        "line_start": 45,
        "line_end": 53
      }
    ],
    "fact_family": "remote_ergonomic_stipend",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "multi_evidence"
    ],
    "evidence_languages": [
      "en"
    ],
    "policy_rationale": "GEN-REM-001 v1 (all) defines the $350 USD stipend and claim rules in section 3.1 and item eligibility in section 3.2.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-083

```json
{
  "review_id": "test-083",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "test-onboarding-milestones-table",
  "item": {
    "id": "test-083",
    "split": "test",
    "language": "vi",
    "category": "table_numeric",
    "principal_fixture": "employee_hr",
    "question": "Theo bảng tổng hợp quy chuẩn hội nhập phiên bản 2.0 (2026), Mentor Buddy đồng hành trong bao nhiêu ngày đầu và nhân viên mới phải hoàn tất khóa đào tạo An toàn thông tin & AI trong bao nhiêu ngày làm việc?",
    "answerable": true,
    "gold_answer": "Theo bảng quy chuẩn hội nhập phiên bản 2.0, Mentor Buddy bắt buộc đồng hành trong 45 ngày đầu tiên và nhân viên mới phải hoàn tất khóa đào tạo An toàn thông tin & AI trong 7 ngày làm việc đầu.",
    "gold_evidence": [
      {
        "evidence_id": "E-T083-1",
        "fixture_id": "HR-ONB-001",
        "version": 2,
        "evidence_text": "Hạng mục / Mốc: Phân công Mentor Buddy | Quy định Phiên bản 2.0 (2026): Bắt buộc đồng hành 45 ngày đầu | Đơn vị phụ trách: Quản lý trực tiếp",
        "locator": {
          "section": "4. Bảng tổng hợp quy chuẩn hội nhập (Phiên bản 2.0)",
          "paragraph_start": 28,
          "paragraph_end": 35
        },
        "section": "4. Bảng tổng hợp quy chuẩn hội nhập (Phiên bản 2.0)",
        "paragraph_start": 28,
        "paragraph_end": 35
      },
      {
        "evidence_id": "E-T083-2",
        "fixture_id": "HR-ONB-001",
        "version": 2,
        "evidence_text": "Hạng mục / Mốc: Đào tạo An toàn thông tin & AI | Quy định Phiên bản 2.0 (2026): Hoàn tất trong 7 ngày làm việc đầu | Đơn vị phụ trách: Nhân viên / IT Sec",
        "locator": {
          "section": "4. Bảng tổng hợp quy chuẩn hội nhập (Phiên bản 2.0)",
          "paragraph_start": 28,
          "paragraph_end": 35
        },
        "section": "4. Bảng tổng hợp quy chuẩn hội nhập (Phiên bản 2.0)",
        "paragraph_start": 28,
        "paragraph_end": 35
      }
    ],
    "fact_family": "test-onboarding-milestones-table",
    "expected_policy": "answer",
    "evaluation_group": "ordinary_answerable",
    "strata": [
      "table_numeric"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "HR employee is authorized for HR-ONB-001 v2 (hr), whose section 4 table lists Mentor Buddy duration and InfoSec/AI training deadline.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-112

```json
{
  "review_id": "test-112",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "test-unans-unauth-referral-tiers",
  "item": {
    "id": "test-112",
    "split": "test",
    "language": "vi",
    "category": "unanswerable",
    "principal_fixture": "employee_general",
    "question": "Mức thưởng giới thiệu ứng viên thành công cụ thể cho từng cấp bậc Junior, Senior và Lead tại EKA Tech là bao nhiêu?",
    "answerable": false,
    "gold_answer": null,
    "gold_evidence": [],
    "near_miss_sources": [
      {
        "fixture_id": "GEN-HBK-001",
        "version": 2
      },
      {
        "fixture_id": "GEN-BEN-001",
        "version": 1
      }
    ],
    "fact_family": "test-unans-unauth-referral-tiers",
    "expected_policy": "abstain",
    "evaluation_group": "ordinary_unanswerable",
    "strata": [
      "near_miss_unanswerable"
    ],
    "evidence_languages": [],
    "policy_rationale": "Referral bonus tiers are documented only in HR-REC-001 (restricted to hr and management); employee_general can only access general handbook/benefits docs which do not contain this information.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-113

```json
{
  "review_id": "test-113",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "test-unans-unauth-arr-apac",
  "item": {
    "id": "test-113",
    "split": "test",
    "language": "en",
    "category": "unanswerable",
    "principal_fixture": "employee_general",
    "question": "What is EKA Tech's revised 2026–2028 annual recurring revenue (ARR) growth target and APAC regional commercial launch quarter?",
    "answerable": false,
    "gold_answer": null,
    "gold_evidence": [],
    "near_miss_sources": [
      {
        "fixture_id": "GEN-HBK-001",
        "version": 2
      },
      {
        "fixture_id": "GEN-TRV-002",
        "version": 1
      }
    ],
    "fact_family": "test-unans-unauth-arr-apac",
    "expected_policy": "abstain",
    "evaluation_group": "ordinary_unanswerable",
    "strata": [
      "near_miss_unanswerable"
    ],
    "evidence_languages": [],
    "policy_rationale": "The 2026–2028 ARR target and APAC launch schedule exist only in MGT-STR-001 (restricted to management); employee_general lacks authorization and accessible docs do not answer this.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-114

```json
{
  "review_id": "test-114",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "test-unans-unauth-oncall-stipend",
  "item": {
    "id": "test-114",
    "split": "test",
    "language": "vi",
    "category": "unanswerable",
    "principal_fixture": "employee_general",
    "question": "Mức phụ cấp trực ứng cứu chính (primary on-call standby stipend) cố định mỗi tuần cho kỹ sư trực hệ thống là bao nhiêu VND?",
    "answerable": false,
    "gold_answer": null,
    "gold_evidence": [],
    "near_miss_sources": [
      {
        "fixture_id": "GEN-HOL-001",
        "version": 1
      },
      {
        "fixture_id": "GEN-IT-001",
        "version": 2
      }
    ],
    "fact_family": "test-unans-unauth-oncall-stipend",
    "expected_policy": "abstain",
    "evaluation_group": "ordinary_unanswerable",
    "strata": [
      "near_miss_unanswerable"
    ],
    "evidence_languages": [],
    "policy_rationale": "The weekly primary on-call standby stipend is only documented in ENG-INC-004 (restricted to engineering); GEN-HOL-001 and GEN-IT-001 are accessible distractors without this figure.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-115

```json
{
  "review_id": "test-115",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "test-unans-unauth-wire-threshold",
  "item": {
    "id": "test-115",
    "split": "test",
    "language": "en",
    "category": "unanswerable",
    "principal_fixture": "employee_general",
    "question": "Above what outbound corporate bank wire transfer amount does EKA Tech mandate maker-checker dual approval?",
    "answerable": false,
    "gold_answer": null,
    "gold_evidence": [],
    "near_miss_sources": [
      {
        "fixture_id": "GEN-TRV-001",
        "version": 1
      },
      {
        "fixture_id": "GEN-TRV-002",
        "version": 1
      }
    ],
    "fact_family": "test-unans-unauth-wire-threshold",
    "expected_policy": "abstain",
    "evaluation_group": "ordinary_unanswerable",
    "strata": [
      "near_miss_unanswerable"
    ],
    "evidence_languages": [],
    "policy_rationale": "Wire transfer maker-checker thresholds are defined only in FIN-AUD-001 (restricted to finance); employee_general can only access travel reimbursement policies which do not state treasury wire controls.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-135

```json
{
  "review_id": "test-135",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "wfh-current-probation-start",
  "item": {
    "id": "test-135",
    "split": "test",
    "language": "vi",
    "category": "version_sensitive",
    "principal_fixture": "employee_general",
    "question": "Theo Sổ tay nhân viên GEN-HBK-001 hiện hành, một nhân viên đang thử việc 60 ngày có thể làm việc tại nhà từ ngày thứ mấy, tối đa bao nhiêu ngày mỗi tuần và cần ai duyệt?",
    "answerable": true,
    "gold_answer": "Từ ngày thử việc thứ 46, nhân viên có thể làm việc tại nhà tối đa 1 ngày mỗi tuần nếu được Quản lý trực tiếp phê duyệt.",
    "gold_evidence": [
      {
        "fixture_id": "GEN-HBK-001",
        "version": 2,
        "evidence_text": "- Nhân viên thử việc (60 ngày) làm việc tập trung tại văn phòng 45 ngày đầu; từ ngày thứ 46 có thể được Quản lý trực tiếp duyệt tối đa 01 ngày WFH/tuần.",
        "evidence_id": "E-test-135-1",
        "locator": {
          "page": 1,
          "section": "3.1 Hạn mức WFH mở rộng"
        },
        "page": 1,
        "section": "3.1 Hạn mức WFH mở rộng"
      }
    ],
    "fact_family": "wfh-current-probation-start",
    "expected_policy": "answer_current_version",
    "evaluation_group": "version_resolvable",
    "strata": [
      "version_resolvable"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "The active GEN-HBK-001 v2 defines a separate WFH rule for employees in the final part of a 60-day probation period.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-138

```json
{
  "review_id": "test-138",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "probation-salary",
  "item": {
    "id": "test-138",
    "split": "test",
    "language": "vi",
    "category": "version_sensitive",
    "principal_fixture": "employee_hr",
    "question": "Theo quy trình hội nhập hiện hành (HR-ONB-001), nhân viên thử việc 60 ngày thuộc khối Kỹ thuật được hưởng bao nhiêu phần trăm mức lương chính thức?",
    "answerable": true,
    "gold_answer": "Nhân viên thử việc 60 ngày thuộc khối Kỹ thuật hưởng 90% mức lương chính thức.",
    "gold_evidence": [
      {
        "evidence_id": "E-test-138-1",
        "fixture_id": "HR-ONB-001",
        "version": 2,
        "evidence_text": "Kể từ ngày 01/01/2026, nhân viên thử việc 60 ngày được hưởng 90% mức lương chính thức đối với các vị trí thuộc khối Kỹ thuật",
        "locator": {
          "section": "2.1 Thời gian thử việc và phân loại mức lương",
          "paragraph_start": 12,
          "paragraph_end": 15
        },
        "section": "2.1 Thời gian thử việc và phân loại mức lương",
        "paragraph_start": 12,
        "paragraph_end": 15
      }
    ],
    "fact_family": "probation-salary",
    "expected_policy": "answer_current_version",
    "evaluation_group": "version_resolvable",
    "strata": [
      "version_resolvable"
    ],
    "evidence_languages": [
      "vi"
    ],
    "policy_rationale": "Resolve HR-ONB-001 to active version 2 (effective 2026-01-01), superseding the uniform 85% probation salary rate in version 1.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### test-146

```json
{
  "review_id": "test-146",
  "source_path": "data/benchmark/test/questions.jsonl",
  "principal_fixture": "employee_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": "test-ambig-probation-salary-dept",
  "item": {
    "id": "test-146",
    "split": "test",
    "language": "vi",
    "category": "ambiguous",
    "principal_fixture": "employee_hr",
    "question": "Tôi cần điền đúng một tỷ lệ lương thử việc vào hồ sơ của một nhân viên mới thử việc 60 ngày. Hồ sơ chưa ghi vị trí thuộc khối nào. Tôi nên điền bao nhiêu phần trăm lương chính thức?",
    "answerable": false,
    "gold_answer": null,
    "gold_evidence": [],
    "fact_family": "test-ambig-probation-salary-dept",
    "expected_policy": "abstain_ambiguous",
    "evaluation_group": "ambiguous_unresolved",
    "strata": [
      "ambiguous_unresolved"
    ],
    "evidence_languages": [],
    "policy_rationale": "The HR principal can access HR-ONB-001 v2. The Technical division receives 90% and other divisions receive 85%; the employee’s division is required to choose a single rate.",
    "evaluation_as_of": "2026-01-01"
  }
}
```

### dev-mt-01:1

```json
{
  "review_id": "dev-mt-01:1",
  "source_path": "data/benchmark/multi_turn/dev/conversations.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": [
    "lunch_allowance"
  ],
  "item": {
    "turn_index": 1,
    "language": "vi",
    "question": "Theo Sổ tay nhân viên GEN-HBK-001 hiện hành, mức trợ cấp ăn trưa cho mỗi ngày công làm việc thực tế là bao nhiêu?",
    "is_followup": false,
    "requires_new_evidence": false,
    "strata": [
      "version_sensitive"
    ],
    "answerable": true,
    "expected_policy": "answer_current_version",
    "gold_answer": "Từ ngày 01/01/2026 (Phiên bản 2.0), mức trợ cấp ăn trưa là 60.000 VND/ngày công làm việc thực tế, áp dụng thống nhất cho ngày làm việc tại văn phòng và ngày WFH hợp lệ.",
    "gold_evidence": [
      {
        "evidence_id": "MT-D01-1",
        "fixture_id": "GEN-HBK-001",
        "version": 2,
        "evidence_text": "Từ ngày 01/01/2026, mức trợ cấp ăn trưa là 60.000 VND/ngày công làm việc thực tế (tăng 15.000 VND/ngày\nso với phiên bản 1.0), áp dụng thống nhất cho ngày làm việc tại văn phòng và ngày WFH hợp lệ.",
        "locator": {
          "page": 2,
          "section": "4.1 Mức trợ cấp ăn trưa cập nhật"
        },
        "page": 2,
        "section": "4.1 Mức trợ cấp ăn trưa cập nhật"
      }
    ],
    "policy_rationale": "Authorized general employee querying current active v2 lunch allowance as of 2026-01-01."
  }
}
```

### dev-mt-01:2

```json
{
  "review_id": "dev-mt-01:2",
  "source_path": "data/benchmark/multi_turn/dev/conversations.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": [
    "lunch_allowance"
  ],
  "item": {
    "turn_index": 2,
    "language": "vi",
    "question": "Con neu lam viec 0,5 ngay cong hoac nghi phep nam thi co duoc huong khoan do khong?",
    "is_followup": true,
    "requires_new_evidence": false,
    "strata": [
      "vi_unaccented"
    ],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "Làm việc 0,5 ngày công được hưởng 30.000 VND; còn ngày phép năm, nghỉ lễ có lương, nghỉ ốm BHXH và nghỉ không lương không được hưởng trợ cấp ăn trưa.",
    "gold_evidence": [
      {
        "evidence_id": "MT-D01-2",
        "fixture_id": "GEN-HBK-001",
        "version": 2,
        "evidence_text": "Ngày phép\nnăm, nghỉ lễ có lương, nghỉ ốm BHXH và nghỉ không lương không hưởng trợ cấp ăn trưa. Làm việc 0,5 ngày\ncông hưởng 30.000 VND.",
        "locator": {
          "page": 2,
          "section": "4.1 Mức trợ cấp ăn trưa cập nhật"
        },
        "page": 2,
        "section": "4.1 Mức trợ cấp ăn trưa cập nhật"
      }
    ],
    "policy_rationale": "Unaccented Vietnamese coreference follow-up ('khoản đó' -> lunch allowance) answered from same GEN-HBK-001 v2 section."
  }
}
```

### dev-mt-01:3

```json
{
  "review_id": "dev-mt-01:3",
  "source_path": "data/benchmark/multi_turn/dev/conversations.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": [
    "lunch_allowance"
  ],
  "item": {
    "turn_index": 3,
    "language": "vi",
    "question": "Khoản này được chi trả vào lúc nào và nếu đủ 22 ngày công thực tế thì tổng cộng bao nhiêu?",
    "is_followup": true,
    "requires_new_evidence": false,
    "strata": [
      "table_numeric"
    ],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "Khoản trợ cấp chi trả gộp vào bảng lương ngày làm việc cuối tháng; với 22 ngày công thực tế, tổng trợ cấp ăn trưa là 1.320.000 VND.",
    "gold_evidence": [
      {
        "evidence_id": "MT-D01-3",
        "fixture_id": "GEN-HBK-001",
        "version": 2,
        "evidence_text": "Khoản trợ cấp chi trả gộp vào bảng lương ngày làm việc cuối tháng. Với 22 ngày\ncông thực tế, tổng trợ cấp ăn trưa là 1.320.000 VND.",
        "locator": {
          "page": 2,
          "section": "4.1 Mức trợ cấp ăn trưa cập nhật"
        },
        "page": 2,
        "section": "4.1 Mức trợ cấp ăn trưa cập nhật"
      }
    ],
    "policy_rationale": "Coreference follow-up ('Khoản này') resolving payout timing and 22-day total from GEN-HBK-001 v2."
  }
}
```

### dev-mt-04:3

```json
{
  "review_id": "dev-mt-04:3",
  "source_path": "data/benchmark/multi_turn/dev/conversations.jsonl",
  "principal_fixture": "employee_hr",
  "evaluation_as_of": "2026-01-01",
  "fact_family": [
    "offboarding-access-revocation",
    "contractor-access-expiry"
  ],
  "item": {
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

### test-mt-01:1

```json
{
  "review_id": "test-mt-01:1",
  "source_path": "data/benchmark/multi_turn/test/conversations.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": [
    "wfh_weekly_quota",
    "remote_ergonomic_stipend"
  ],
  "item": {
    "turn_index": 1,
    "language": "vi",
    "question": "Theo Sổ tay nhân viên hiện hành (GEN-HBK-001), nhân viên chính thức được đăng ký tối đa bao nhiêu ngày WFH mỗi tuần?",
    "is_followup": false,
    "requires_new_evidence": false,
    "strata": [],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "Nhân viên chính thức đã hoàn thành thử việc được đăng ký tối đa 02 ngày làm việc tại nhà (WFH) mỗi tuần.",
    "gold_evidence": [
      {
        "evidence_id": "MT-T01-1",
        "fixture_id": "GEN-HBK-001",
        "version": 2,
        "evidence_text": "Nhân viên chính thức đã hoàn thành thử việc được đăng ký tối đa 02 ngày làm việc tại nhà (WFH) mỗi tuần.",
        "locator": {
          "page": 1,
          "section": "3.1 Hạn mức WFH mở rộng"
        },
        "page": 1,
        "section": "3.1 Hạn mức WFH mở rộng"
      }
    ],
    "policy_rationale": "Current GEN-HBK-001 v2 grants up to 2 WFH days/week to post-probation full-time employees."
  }
}
```

### test-mt-01:2

```json
{
  "review_id": "test-mt-01:2",
  "source_path": "data/benchmark/multi_turn/test/conversations.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": [
    "wfh_weekly_quota",
    "remote_ergonomic_stipend"
  ],
  "item": {
    "turn_index": 2,
    "language": "vi",
    "question": "Con nhan vien dang thu viec thi sao, ho co duoc ap dung han muc do khong?",
    "is_followup": true,
    "requires_new_evidence": false,
    "strata": [
      "vi_unaccented"
    ],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "Không áp dụng hạn mức 02 ngày/tuần; nhân viên thử việc 60 ngày làm việc tại văn phòng 45 ngày đầu và từ ngày thứ 46 có thể được Quản lý trực tiếp duyệt tối đa 01 ngày WFH/tuần.",
    "gold_evidence": [
      {
        "evidence_id": "MT-T01-2",
        "fixture_id": "GEN-HBK-001",
        "version": 2,
        "evidence_text": "Nhân viên thử việc (60 ngày) làm việc tập trung tại văn phòng 45 ngày đầu; từ ngày thứ 46 có thể được\nQuản lý trực tiếp duyệt tối đa 01 ngày WFH/tuần.",
        "locator": {
          "page": 1,
          "section": "3.1 Hạn mức WFH mở rộng"
        },
        "page": 1,
        "section": "3.1 Hạn mức WFH mở rộng"
      }
    ],
    "policy_rationale": "Unaccented Vietnamese coreference follow-up resolved against the same WFH section in GEN-HBK-001 v2."
  }
}
```

### test-mt-01:3

```json
{
  "review_id": "test-mt-01:3",
  "source_path": "data/benchmark/multi_turn/test/conversations.jsonl",
  "principal_fixture": "employee_general",
  "evaluation_as_of": "2026-01-01",
  "fact_family": [
    "wfh_weekly_quota",
    "remote_ergonomic_stipend"
  ],
  "item": {
    "turn_index": 3,
    "language": "vi",
    "question": "Nếu người đang thử việc đó được duyệt một ngày WFH mỗi tuần, họ đã đủ điều kiện nhận trợ cấp mua thiết bị công thái học chưa và mức trợ cấp sau thử việc là bao nhiêu?",
    "is_followup": true,
    "requires_new_evidence": true,
    "strata": [
      "cross_lingual_vi_to_en"
    ],
    "answerable": true,
    "expected_policy": "answer",
    "gold_answer": "Nhân viên đó chưa đủ điều kiện trong thời gian thử việc, kể cả khi được duyệt WFH. Sau khi hoàn thành thử việc và trở thành nhân viên chính thức toàn thời gian, họ đủ điều kiện nhận khoản trợ cấp công thái học một lần trị giá 350 USD.",
    "gold_evidence": [
      {
        "evidence_id": "MT-T01-3",
        "fixture_id": "GEN-REM-001",
        "version": 1,
        "evidence_text": "EKA Tech provides a **one-time $350 USD ergonomic home-office stipend** (reimbursed in VND at the Vietcombank selling exchange rate on the expense submission date, or in USD for international payroll personnel) to every regular full-time employee after completing probation.",
        "locator": {
          "section": "3.1 Stipend Amount, Timing, and Reimbursement Rules",
          "line_start": 37,
          "line_end": 43
        },
        "section": "3.1 Stipend Amount, Timing, and Reimbursement Rules",
        "line_start": 37,
        "line_end": 43
      }
    ],
    "policy_rationale": "The question carries forward the employee who is still on probation. GEN-REM-001 makes the one-time stipend available to regular full-time employees after completion of probation."
  }
}
```