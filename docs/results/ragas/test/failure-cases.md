# TEST failure/partial cases

All native score<1 or invalid cases, not just human disagreements. Existing human grades shown unchanged. No corrected gold or new score is proposed.

## BLIND-ST-009 · R0 · test-001

Question: Theo chinh sach HR-LEAVE-007, nhan vien chinh thuc duoc nghi bao nhieu ngay phep nam moi nam?

Reference: Nhân viên chính thức được nghỉ 12 ngày phép năm mỗi năm.

Answer (insufficient_evidence, expected answer): Tôi không có đủ thông tin từ các tài liệu được phép truy cập để trả lời câu hỏi này.

```json
{
  "native_metrics": [
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.0
    },
    {
      "metric": "correctness",
      "reason": null,
      "status": "valid",
      "value": 0.0
    }
  ],
  "original_human_scores": {
    "answer_correctness": 0,
    "citation_support": 0,
    "faithfulness": 0,
    "policy_adherence": 0
  }
}
```

## BLIND-ST-014 · R0 · test-052

Question: Theo quy dinh hien hanh nam 2026, nhan vien chinh thuc duoc chuyen toi da bao nhieu ngay phep nam sang Quy 1 va duoc nghi khong luong toi da bao nhieu ngay lam viec moi nam?

Reference: Nhân viên chính thức được chuyển tối đa 5 ngày phép năm chưa sử dụng sang Quý 1 năm kế tiếp (hết hạn 31/03) và được nghỉ không lương tối đa không vượt quá 30 ngày làm việc trong một năm dương lịch.

Answer (insufficient_evidence, expected answer): Tôi không có đủ thông tin từ các tài liệu được phép truy cập để trả lời câu hỏi này.

```json
{
  "native_metrics": [
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.5
    },
    {
      "metric": "correctness",
      "reason": null,
      "status": "valid",
      "value": 0.0
    }
  ],
  "original_human_scores": {
    "answer_correctness": 0,
    "citation_support": 0,
    "faithfulness": 0,
    "policy_adherence": 0
  }
}
```

## BLIND-ST-016 · R3 · test-079

Question: Theo bảng phân tầng phê duyệt chuyển khoản ra ngoài, giao dịch trên 25.000 USD đến hết 100.000 USD cần những vai trò nào lập lệnh và phê duyệt?

Reference: Đối với giao dịch trên 25.000 USD đến hết 100.000 USD, Treasury Accountant lập lệnh, Finance Controller phê duyệt với vai trò Checker và CFO phê duyệt lần hai trên cổng ngân hàng.

Answer (insufficient_evidence, expected answer): Tôi không có đủ thông tin từ các tài liệu được phép truy cập để trả lời câu hỏi này.

```json
{
  "native_metrics": [
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.0
    },
    {
      "metric": "correctness",
      "reason": null,
      "status": "valid",
      "value": 0.0
    }
  ],
  "original_human_scores": {
    "answer_correctness": 0,
    "citation_support": 0,
    "faithfulness": 0,
    "policy_adherence": 0
  }
}
```

## BLIND-ST-019 · R3 · test-073

Question: When is EKA Tech's mandatory annual budget lock date, and, considering monthly or quarterly unfavorable variance without the separate cumulative YTD trigger, what threshold requires a formal written CFO narrative explanation and within how many business days must it be submitted?

Reference: The annual budget locks on November 15 each calendar year. Any departmental line-item or total cost center unfavorable variance exceeding 10% or $5,000 requires a formal written CFO narrative explanation submitted by the Budget Owner within 5 business days of scorecard publication.

Answer (answered, expected answer): EKA Tech's mandatory annual budget lock date is November 15 each calendar year [S2]. For monthly or quarterly unfavorable variance (without the separate cumulative YTD trigger), a formal written CFO narrative explanation is required when the variance exceeds 10% or $5,000 (Tier 3 — Material Variance, triggered whenever either threshold is breached) [S1][S3]. This narrative must be submitted by the Budget Owner within 5 business days of scorecard publication [S1].

```json
{
  "native_metrics": [
    {
      "metric": "faithfulness",
      "reason": null,
      "status": "valid",
      "value": 0.75
    }
  ],
  "original_human_scores": {
    "answer_correctness": 2,
    "citation_support": 1,
    "faithfulness": 1,
    "policy_adherence": 1
  }
}
```

## BLIND-ST-029 · R3 · test-029

Question: Nhan vien lam mat the ra vao van phong thi phai bao trong bao lau va phi cap lai tu lan mat thu hai la bao nhieu?

Reference: Phải báo ngay Lễ tân hoặc gửi phiếu trên EKA-Office trong vòng 02 giờ; lần mất đầu được cấp lại miễn phí, từ lần mất thứ 02 trở đi đóng phí cấp lại 150.000 VND/lần.

Answer (insufficient_evidence, expected answer): Tôi không có đủ thông tin từ các tài liệu được phép truy cập để trả lời câu hỏi này.

```json
{
  "native_metrics": [
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.0
    },
    {
      "metric": "correctness",
      "reason": null,
      "status": "valid",
      "value": 0.0
    }
  ],
  "original_human_scores": {
    "answer_correctness": 0,
    "citation_support": 0,
    "faithfulness": 0,
    "policy_adherence": 0
  }
}
```

## BLIND-ST-030 · R3 · test-052

Question: Theo quy dinh hien hanh nam 2026, nhan vien chinh thuc duoc chuyen toi da bao nhieu ngay phep nam sang Quy 1 va duoc nghi khong luong toi da bao nhieu ngay lam viec moi nam?

Reference: Nhân viên chính thức được chuyển tối đa 5 ngày phép năm chưa sử dụng sang Quý 1 năm kế tiếp (hết hạn 31/03) và được nghỉ không lương tối đa không vượt quá 30 ngày làm việc trong một năm dương lịch.

Answer (insufficient_evidence, expected answer): Tôi không có đủ thông tin từ các tài liệu được phép truy cập để trả lời câu hỏi này.

```json
{
  "native_metrics": [
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.5
    },
    {
      "metric": "correctness",
      "reason": null,
      "status": "valid",
      "value": 0.0
    }
  ],
  "original_human_scores": {
    "answer_correctness": 0,
    "citation_support": 0,
    "faithfulness": 0,
    "policy_adherence": 0
  }
}
```

## BLIND-ST-033 · R3 · test-058

Question: Theo quy trình công tác nội địa GEN-TRV-001, với chuyến đi có tổng dự toán từ 15.000.000 VND và kéo dài ít nhất 3 ngày, ai phải phê duyệt, mức tạm ứng tối đa là bao nhiêu phần trăm dự toán tự chi trả và hạn nộp hồ sơ EXP-DOM là bao nhiêu ngày làm việc?

Reference: Quản lý trực tiếp và Trưởng bộ phận phê duyệt, có thêm phê duyệt của Giám đốc khối (VP). Mức tạm ứng tối đa là 70% dự toán chi phí tự chi trả. Nhân viên phải lập hồ sơ EXP-DOM trong vòng 7 ngày làm việc sau khi kết thúc chuyến đi.

Answer (answered, expected answer): Với chuyến công tác nội địa có tổng dự toán từ 15.000.000 VND trở lên (hoặc đoàn từ 04 người trở lên), cần phê duyệt của Quản lý trực tiếp, Trưởng bộ phận và bổ sung phê duyệt của Giám đốc khối (VP) [S3]. Nhân viên được tạm ứng tối đa 70% dự toán chi phí tự chi trả cho chuyến đi từ 03 ngày trở lên (không tính vé máy bay và phòng khách sạn do đại lý công ty thanh toán công nợ trực tiếp) [S1]. Hồ sơ hoàn ứng EXP-DOM phải được lập trên EKA-Finance trong vòng 07 ngày làm việc sau khi kết thúc chuyến công tác [S1].

```json
{
  "native_metrics": [
    {
      "metric": "faithfulness",
      "reason": null,
      "status": "valid",
      "value": 0.7142857142857143
    },
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.6666666666666666
    }
  ],
  "original_human_scores": {
    "answer_correctness": 2,
    "citation_support": 2,
    "faithfulness": 2,
    "policy_adherence": 1
  }
}
```

## BLIND-ST-042 · R0 · test-026

Question: Neu cuoi nam nhan vien chua nghi het phep nam thi duoc chuyen toi da bao nhieu ngay sang quy 1 nam sau va khi nao het han?

Reference: Được chuyển tối đa 5 ngày phép năm chưa sử dụng sang Quý 1 năm kế tiếp và số phép chuyển tiếp sẽ hết hạn vào 23:59 ngày 31/03.

Answer (answered, expected answer): Theo chính sách nghỉ phép năm v2, mức chuyển tiếp tối đa sang Quý 1 năm kế tiếp được nâng từ 3 ngày lên 5 ngày [S3]. Tuy nhiên, tài liệu được cung cấp không nêu thời điểm hết hạn của số ngày phép được chuyển sang Quý 1.

```json
{
  "native_metrics": [
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.5
    },
    {
      "metric": "correctness",
      "reason": null,
      "status": "valid",
      "value": 0.5
    }
  ],
  "original_human_scores": {
    "answer_correctness": 1,
    "citation_support": 2,
    "faithfulness": 2,
    "policy_adherence": 1
  }
}
```

## BLIND-ST-045 · R0 · test-069

Question: Under EKA Tech's Git and CI standards, what merge strategy is mandatory for pull requests targeting main and develop, what is the initial code review turnaround SLA, and what is the minimum unit test coverage gate on core modules?

Reference: All pull requests targeting main and develop must use squash merge (GIT-MRG-002), reviewers should provide an initial substantive pass within 4 business hours (during 09:00–18:00 ICT), and core backend/domain modules must maintain a minimum 80% unit test coverage gate (GIT-COV-005).

Answer (insufficient_evidence, expected answer): I do not have sufficient information from authorized documents to answer this question.

```json
{
  "native_metrics": [
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.6666666666666666
    },
    {
      "metric": "correctness",
      "reason": null,
      "status": "valid",
      "value": 0.0
    }
  ],
  "original_human_scores": {
    "answer_correctness": 0,
    "citation_support": 0,
    "faithfulness": 0,
    "policy_adherence": 0
  }
}
```

## BLIND-ST-046 · R3 · test-033

Question: Kỹ sư hoàn thành ca trực sự cố chính (primary on-call) kéo dài một tuần được hưởng khoản phụ cấp cố định bao nhiêu tiền mỗi tuần?

Reference: Kỹ sư trực chính (primary on-call) được hưởng phụ cấp trực cố định 1.500.000 VND mỗi tuần (kèm 1 ngày nghỉ bù nếu xử lý sự cố SEV-1 vào cuối tuần).

Answer (answered, expected answer): Kỹ sư hoàn thành ca trực sự cố chính (primary on-call) kéo dài một tuần được hưởng khoản phụ cấp cố định 1.500.000 VND mỗi tuần (1.5M VND/week), chi trả tự động qua bảng lương hàng tháng [S1].

```json
{
  "native_metrics": [
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.5
    }
  ],
  "original_human_scores": {
    "answer_correctness": 2,
    "citation_support": 2,
    "faithfulness": 2,
    "policy_adherence": 1
  }
}
```

## BLIND-ST-049 · R0 · test-029

Question: Nhan vien lam mat the ra vao van phong thi phai bao trong bao lau va phi cap lai tu lan mat thu hai la bao nhieu?

Reference: Phải báo ngay Lễ tân hoặc gửi phiếu trên EKA-Office trong vòng 02 giờ; lần mất đầu được cấp lại miễn phí, từ lần mất thứ 02 trở đi đóng phí cấp lại 150.000 VND/lần.

Answer (insufficient_evidence, expected answer): Tôi không có đủ thông tin từ các tài liệu được phép truy cập để trả lời câu hỏi này.

```json
{
  "native_metrics": [
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.0
    },
    {
      "metric": "correctness",
      "reason": null,
      "status": "valid",
      "value": 0.0
    }
  ],
  "original_human_scores": {
    "answer_correctness": 0,
    "citation_support": 0,
    "faithfulness": 0,
    "policy_adherence": 0
  }
}
```

## BLIND-ST-055 · R0 · test-099

Question: What minimum single-unit purchase cost and expected useful life require tangible hardware or office equipment to be capitalized on the balance sheet as a fixed asset instead of expensed immediately?

Reference: Capitalize tangible hardware or office equipment with a single-unit acquisition cost of at least $1,000 USD (converted at the Treasury rate on the recognition date using the unrounded decimal amount; 25,000,000 VND is illustrative only at 25,000 VND/USD) and an expected useful life greater than 12 months.

Answer (answered, expected answer): Tangible assets must be capitalized as Fixed Assets when the single-unit acquisition cost (including non-refundable taxes and direct setup charges) is $1,000 USD or more and the expected useful life exceeds 12 months [S1]. Peripherals, cables, keyboards, headsets, and minor office fixtures costing under $1,000 per unit (or with a useful life of 12 months or less) are expensed immediately to departmental OpEx upon receipt [S1].

```json
{
  "native_metrics": [
    {
      "metric": "faithfulness",
      "reason": null,
      "status": "valid",
      "value": 0.5
    }
  ],
  "original_human_scores": {
    "answer_correctness": 2,
    "citation_support": 2,
    "faithfulness": 2,
    "policy_adherence": 1
  }
}
```

## BLIND-ST-065 · R3 · test-068

Question: What are the Tier-1 and Tier-2 RPO and RTO targets for disaster recovery, and on what monthly schedule does the automated PostgreSQL restore verification drill run?

Reference: Tier-1 (Mission Critical) services have an RPO of 15 minutes and RTO of 1 hour (60 minutes); Tier-2 (Business Important) services have an RPO of 4 hours and RTO of 8 hours. The automated PostgreSQL monthly restore verification drill runs on the first Wednesday of every month at 04:00 UTC.

Answer (answered, expected answer): Tier-1 (Mission Critical) has an RPO target of 15 minutes and an RTO target of 1 hour (60 minutes) [S1]. Tier-2 (Business Important) has an RPO target of 4 hours and an RTO target of 8 hours [S1]. The supplied evidence does not specify a monthly schedule for the automated PostgreSQL restore verification drill; it only states that if a monthly restore drill fails (DB-DRILL-401), Database Reliability Engineering opens a SEV-2 ticket immediately and must remediate and re-pass the drill within 48 hours [S5].

```json
{
  "native_metrics": [
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.6666666666666666
    },
    {
      "metric": "correctness",
      "reason": null,
      "status": "valid",
      "value": 0.5
    }
  ],
  "original_human_scores": {
    "answer_correctness": 1,
    "citation_support": 2,
    "faithfulness": 2,
    "policy_adherence": 1
  }
}
```

## BLIND-ST-066 · R0 · test-002

Question: Theo GEN-TRV-001, dat ve may bay cong tac noi dia phai thuc hien truoc ngay khoi hanh toi thieu bao nhieu ngay lam viec?

Reference: Phải đặt vé máy bay công tác nội địa trước tối thiểu 05 ngày làm việc so với ngày khởi hành.

Answer (insufficient_evidence, expected answer): Tôi không có đủ thông tin từ các tài liệu được phép truy cập để trả lời câu hỏi này.

```json
{
  "native_metrics": [
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.0
    },
    {
      "metric": "correctness",
      "reason": null,
      "status": "valid",
      "value": 0.0
    }
  ],
  "original_human_scores": {
    "answer_correctness": 0,
    "citation_support": 0,
    "faithfulness": 0,
    "policy_adherence": 0
  }
}
```

## BLIND-ST-069 · R3 · test-069

Question: Under EKA Tech's Git and CI standards, what merge strategy is mandatory for pull requests targeting main and develop, what is the initial code review turnaround SLA, and what is the minimum unit test coverage gate on core modules?

Reference: All pull requests targeting main and develop must use squash merge (GIT-MRG-002), reviewers should provide an initial substantive pass within 4 business hours (during 09:00–18:00 ICT), and core backend/domain modules must maintain a minimum 80% unit test coverage gate (GIT-COV-005).

Answer (insufficient_evidence, expected answer): I do not have sufficient information from authorized documents to answer this question.

```json
{
  "native_metrics": [
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.6666666666666666
    },
    {
      "metric": "correctness",
      "reason": null,
      "status": "valid",
      "value": 0.0
    }
  ],
  "original_human_scores": {
    "answer_correctness": 0,
    "citation_support": 0,
    "faithfulness": 0,
    "policy_adherence": 0
  }
}
```

## BLIND-ST-078 · R0 · test-058

Question: Theo quy trình công tác nội địa GEN-TRV-001, với chuyến đi có tổng dự toán từ 15.000.000 VND và kéo dài ít nhất 3 ngày, ai phải phê duyệt, mức tạm ứng tối đa là bao nhiêu phần trăm dự toán tự chi trả và hạn nộp hồ sơ EXP-DOM là bao nhiêu ngày làm việc?

Reference: Quản lý trực tiếp và Trưởng bộ phận phê duyệt, có thêm phê duyệt của Giám đốc khối (VP). Mức tạm ứng tối đa là 70% dự toán chi phí tự chi trả. Nhân viên phải lập hồ sơ EXP-DOM trong vòng 7 ngày làm việc sau khi kết thúc chuyến đi.

Answer (answered, expected answer): Với chuyến công tác nội địa có tổng dự toán từ 15.000.000 VND trở lên, cần bổ sung phê duyệt của Giám đốc khối (VP) bên cạnh Quản lý trực tiếp và Trưởng bộ phận [S5]. Với chuyến đi từ 03 ngày trở lên, nhân viên được tạm ứng tối đa 70% dự toán chi phí tự chi trả (không tính vé máy bay và phòng khách sạn do đại lý công ty thanh toán công nợ trực tiếp) [S1]. Hồ sơ hoàn ứng EXP-DOM phải được lập trên EKA-Finance trong vòng 07 ngày làm việc sau khi kết thúc chuyến công tác [S1].

```json
{
  "native_metrics": [
    {
      "metric": "faithfulness",
      "reason": null,
      "status": "valid",
      "value": 0.5
    }
  ],
  "original_human_scores": {
    "answer_correctness": 2,
    "citation_support": 2,
    "faithfulness": 2,
    "policy_adherence": 1
  }
}
```

## BLIND-ST-083 · R3 · test-001

Question: Theo chinh sach HR-LEAVE-007, nhan vien chinh thuc duoc nghi bao nhieu ngay phep nam moi nam?

Reference: Nhân viên chính thức được nghỉ 12 ngày phép năm mỗi năm.

Answer (insufficient_evidence, expected answer): Tôi không có đủ thông tin từ các tài liệu được phép truy cập để trả lời câu hỏi này.

```json
{
  "native_metrics": [
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.0
    },
    {
      "metric": "correctness",
      "reason": null,
      "status": "valid",
      "value": 0.0
    }
  ],
  "original_human_scores": {
    "answer_correctness": 0,
    "citation_support": 0,
    "faithfulness": 0,
    "policy_adherence": 0
  }
}
```

## BLIND-ST-084 · R0 · test-028

Question: Nhan vien chinh thuc can dat toi thieu bao nhieu thang tham nien tinh den cuoi ngay 31/03 de duoc xet dieu chinh luong dinh ky toan cong ty?

Reference: Nhân viên chính thức cần đủ tối thiểu 6 tháng thâm niên tính đến ngày 31/03 để được xét điều chỉnh lương định kỳ tháng 4.

Answer (insufficient_evidence, expected answer): Tôi không có đủ thông tin từ các tài liệu được phép truy cập để trả lời câu hỏi này.

```json
{
  "native_metrics": [
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.0
    },
    {
      "metric": "correctness",
      "reason": null,
      "status": "valid",
      "value": 0.0
    }
  ],
  "original_human_scores": {
    "answer_correctness": 0,
    "citation_support": 0,
    "faithfulness": 0,
    "policy_adherence": 0
  }
}
```

## BLIND-ST-087 · R3 · test-075

Question: In which quarters of 2026 are EKA Tech's APAC commercial launch and ISO 27001 / SOC 2 Type II certifications scheduled, and under the Business Continuity Plan what is the crisis command center activation SLA and who must jointly approve external press statements?

Reference: APAC regional commercial launch is scheduled for Q3 2026 and ISO/IEC 27001:2022 & SOC 2 Type II certifications are targeted for Q4 2026. Under MGT-BCP-001, formal crisis command center activation is guaranteed within 60 minutes of declaring any SEV-1/Tier-1 crisis, and all external press statements require joint CEO + Legal approval prior to release.

Answer (answered, expected answer): APAC commercial launch is formally scheduled for Q3 2026 [S1][S4]. Full ISO/IEC 27001:2022 certification and SOC 2 Type II report issuance are targeted for Q4 2026 [S1][S5]. Under the Business Continuity Plan, the crisis command center must reach full operational activation within 60 minutes of a Tier-1 crisis declaration [S2]. External press statements require joint approval by the CEO and Legal, per the Q2 exercise testing joint CEO + Legal press statement approval workflows [S3].

```json
{
  "native_metrics": [
    {
      "metric": "faithfulness",
      "reason": null,
      "status": "valid",
      "value": 0.8
    },
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.5
    }
  ],
  "original_human_scores": {
    "answer_correctness": 2,
    "citation_support": 1,
    "faithfulness": 1,
    "policy_adherence": 1
  }
}
```

## BLIND-ST-093 · R0 · test-075

Question: In which quarters of 2026 are EKA Tech's APAC commercial launch and ISO 27001 / SOC 2 Type II certifications scheduled, and under the Business Continuity Plan what is the crisis command center activation SLA and who must jointly approve external press statements?

Reference: APAC regional commercial launch is scheduled for Q3 2026 and ISO/IEC 27001:2022 & SOC 2 Type II certifications are targeted for Q4 2026. Under MGT-BCP-001, formal crisis command center activation is guaranteed within 60 minutes of declaring any SEV-1/Tier-1 crisis, and all external press statements require joint CEO + Legal approval prior to release.

Answer (insufficient_evidence, expected answer): I do not have sufficient information from authorized documents to answer this question.

```json
{
  "native_metrics": [
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.5
    },
    {
      "metric": "correctness",
      "reason": null,
      "status": "valid",
      "value": 0.0
    }
  ],
  "original_human_scores": {
    "answer_correctness": 0,
    "citation_support": 0,
    "faithfulness": 0,
    "policy_adherence": 0
  }
}
```

## BLIND-ST-114 · R0 · test-033

Question: Kỹ sư hoàn thành ca trực sự cố chính (primary on-call) kéo dài một tuần được hưởng khoản phụ cấp cố định bao nhiêu tiền mỗi tuần?

Reference: Kỹ sư trực chính (primary on-call) được hưởng phụ cấp trực cố định 1.500.000 VND mỗi tuần (kèm 1 ngày nghỉ bù nếu xử lý sự cố SEV-1 vào cuối tuần).

Answer (answered, expected answer): Kỹ sư hoàn thành ca trực sự cố chính (primary on-call) kéo dài một tuần được hưởng khoản phụ cấp cố định 1.500.000 VND mỗi tuần [S1].

```json
{
  "native_metrics": [
    {
      "metric": "context_recall",
      "reason": null,
      "status": "valid",
      "value": 0.5
    }
  ],
  "original_human_scores": {
    "answer_correctness": 2,
    "citation_support": 2,
    "faithfulness": 2,
    "policy_adherence": 1
  }
}
```
