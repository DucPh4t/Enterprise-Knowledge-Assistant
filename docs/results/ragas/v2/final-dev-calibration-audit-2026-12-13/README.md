# Final DEV Calibration Audit — 13/12/2026

- [Báo cáo chính: số liệu, PASS/FAIL và đề xuất quyết định](final-dev-calibration-audit.md).
- [Tất cả67gate checks](calibration-gates.md), [CSV](gates.csv).
- [Toàn bộ7CP disagreements, question/reference/context/reasoning đầy đủ](cp-disagreements.md).
- [B2-CP-036: exact payload, config, rank và hai verdict](cp-036-exact-payload.md).
- [Native Ragas, adapter, duplicate/weighting và acceptance-gate audit](implementation-audit.md).
- [Annotation audit theo90CP IDs](annotation-audit.md).
- [22nativeDEVAPreplays](native-replay.md).
- [TEST execution plan, chưa được duyệt chạy](test-execution-plan.md).
- [Decision draft approved=false](calibration-decision.proposed.json), [TEST quota proposal](test-quota.proposed.json).
- [Audit checks](audit-checks.json), [protected input hashes](protected-inputs.json), [archive manifest](artifacts-manifest.json).

Không API, TEST scoring, thay threshold/annotations, merge hoặc cleanup. C/F/CR PASS numerical không phải human acceptance. CP exclusion và subset gate/addendum còn cần user quyết định; Relevancy vẫn diagnostic. Các scripts kèm theo chỉ tái tạo audit/quote offline từ các artifacts có sẵn, không phải TEST runner.

[Verification log: offline replay, source hashes, quote, proposed gates và lint](verification.log).
