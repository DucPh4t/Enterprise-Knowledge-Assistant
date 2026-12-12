# Toàn bộ67gate checks

PASS/FAIL là trạng thái điều kiện trong audit; không phải human calibration acceptance. Context cohort rows được báo riêng, còn top-level helper hiện chỉ truyền cohort gates của C/F; xem implementation audit. Các ngưỡng giữ nguyên.

| Metric | Gate | Scope | Actual | Required | Status |
|---|---|---|---|---|---|
| correctness | completed eligible | DEV | 48/48 | all eligible | PASS |
| correctness | invalid rate after at most1retry | DEV | 0.000000000 | <=0.10 | PASS |
| correctness | human comparable label coverage | natural_generation | 24/24 | all valid | PASS |
| correctness | normalized MAE | natural_generation | 0.000000000 | <=0.25 | PASS |
| correctness | human comparable label coverage | synthetic_control | 24/24 | all valid | PASS |
| correctness | normalized MAE | synthetic_control | 0.062500000 | <=0.25 | PASS |
| correctness | class coverage | synthetic_control | [0, 1, 2] | [0,1,2] | PASS |
| correctness | macro-F1 | synthetic_control | 0.867724868 | >=0.70 | PASS |
| faithfulness | completed eligible | DEV | 41/41 | all eligible | PASS |
| faithfulness | invalid rate after at most1retry | DEV | 0.000000000 | <=0.10 | PASS |
| faithfulness | human comparable label coverage | natural_generation | 17/17 | all valid | PASS |
| faithfulness | normalized MAE | natural_generation | 0.008403361 | <=0.25 | PASS |
| faithfulness | agreement within0.25 | natural_generation | 1.000000000 | >=0.80 | PASS |
| faithfulness | human comparable label coverage | synthetic_control | 24/24 | all valid | PASS |
| faithfulness | normalized MAE | synthetic_control | 0.109325397 | <=0.25 | PASS |
| faithfulness | agreement within0.25 | synthetic_control | 0.833333333 | >=0.80 | PASS |
| faithfulness | supported/unsupported class coverage | synthetic_control | [0, 1, 2] | contains0and2 | PASS |
| context_precision | completed eligible | DEV | 22/22 | all eligible | PASS |
| context_precision | invalid rate after at most1retry | DEV | 0.000000000 | <=0.10 | PASS |
| context_precision | human verdict coverage | natural_generation | 90/90 | all occurrences | PASS |
| context_precision | both human classes | natural_generation | [[56, 0], [5, 19]] | both0and1 | PASS |
| context_precision | agreement | natural_generation | 0.937500000 | >=0.8 | PASS |
| context_precision | f1 | natural_generation | 0.883720930 | >=0.8 | PASS |
| context_precision | macro_f1 | natural_generation | 0.920492944 | >=0.8 | PASS |
| context_precision | duplicate verdict consistency | natural_generation | 0 | 0conflicts | PASS |
| context_precision | human verdict coverage | synthetic_control | 20/20 | all occurrences | PASS |
| context_precision | both human classes | synthetic_control | [[15, 0], [2, 3]] | both0and1 | PASS |
| context_precision | agreement | synthetic_control | 0.900000000 | >=0.8 | PASS |
| context_precision | f1 | synthetic_control | 0.750000000 | >=0.8 | FAIL |
| context_precision | macro_f1 | synthetic_control | 0.843750000 | >=0.8 | PASS |
| context_precision | duplicate verdict consistency | synthetic_control | 0 | 0conflicts | PASS |
| context_precision | pooled unique-key conflicts | pooled frozen-key | 1 | 0conflicts | FAIL |
| context_precision | agreement | pooled frozen-key | 0.943820225 | >=0.80 | PASS |
| context_precision | f1 | pooled frozen-key | 0.878048780 | >=0.80 | PASS |
| context_precision | macro_f1 | pooled frozen-key | 0.920776215 | >=0.80 | PASS |
| context_recall | completed eligible | DEV | 22/22 | all eligible | PASS |
| context_recall | invalid rate after at most1retry | DEV | 0.000000000 | <=0.10 | PASS |
| context_recall | human verdict coverage | natural_generation | 40/40 | all occurrences | PASS |
| context_recall | both human classes | natural_generation | [[2, 0], [0, 38]] | both0and1 | PASS |
| context_recall | agreement | natural_generation | 1.000000000 | >=0.8 | PASS |
| context_recall | f1 | natural_generation | 1.000000000 | >=0.8 | PASS |
| context_recall | macro_f1 | natural_generation | 1.000000000 | >=0.8 | PASS |
| context_recall | duplicate verdict consistency | natural_generation | 0 | 0conflicts | PASS |
| context_recall | human verdict coverage | synthetic_control | 9/9 | all occurrences | PASS |
| context_recall | both human classes | synthetic_control | [[5, 0], [0, 4]] | both0and1 | PASS |
| context_recall | agreement | synthetic_control | 1.000000000 | >=0.8 | PASS |
| context_recall | f1 | synthetic_control | 1.000000000 | >=0.8 | PASS |
| context_recall | macro_f1 | synthetic_control | 1.000000000 | >=0.8 | PASS |
| context_recall | duplicate verdict consistency | synthetic_control | 0 | 0conflicts | PASS |
| context_recall | pooled unique-key conflicts | pooled frozen-key | 0 | 0conflicts | PASS |
| context_recall | agreement | pooled frozen-key | 1.000000000 | >=0.80 | PASS |
| context_recall | f1 | pooled frozen-key | 1.000000000 | >=0.80 | PASS |
| context_recall | macro_f1 | pooled frozen-key | 1.000000000 | >=0.80 | PASS |
| answer_relevancy | completed eligible | DEV | 41/41 | all eligible | PASS |
| answer_relevancy | invalid rate after at most1retry | DEV | 0.000000000 | <=0.10 | PASS |
| answer_relevancy | human relevance calibration | DEV | 0 | separate humanRlabels needed before officialcalibration | NOT_APPLICABLE |
| correctness | strict paired drop partial_omission | human-confirmed control pairs | 6/6 | >=5strictdrops | PASS |
| correctness | strict paired drop wrong_numeric | human-confirmed control pairs | 5/6 | >=5strictdrops | PASS |
| correctness | off-topic direction | additional disclosed check | 2 | 2/2strictdrops | PASS |
| faithfulness | strict paired drop hallucinated_addition | human-confirmed control pairs | 6/6 | >=5strictdrops | PASS |
| faithfulness | strict paired drop context_support_removed | human-confirmed control pairs | 2/2 | >=2strictdrops | PASS |
| faithfulness | off-topic direction | additional disclosed check | 2 | 2/2strictdrops | PASS |
| context_recall | native reference claim coverage | DEV | 22 | 22/22complete=true | PASS |
| all | rubric human approvals | DEV | 4 | 4/4 | PASS |
| all | reference human confirmations | DEV | 22 | 22/22 | PASS |
| all | original protocol complete acceptance | DEV | PENDING_HUMAN_CALIBRATION | READY_FOR_HUMAN_CALIBRATION_REVIEW | FAIL |
| all | formal calibration acceptance | DEV | False | explicit human calibration decision | FAIL |
