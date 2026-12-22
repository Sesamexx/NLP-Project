# Baseline Evaluation Live Summary

Last updated: `2026-12-22 04:20:13` | Completed runs: **426**

| Wave | Model | Benchmark | Task | Method | Budget | Score | Turn1 -> Turn5 (Drop) | GPU KV (MiB) | Prefill (ms) | N |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_qa_eng` | **FullKV** | 100% | **11.27** | 7.8 -> 11.6 (-3.8) | 2003.1 | 2636 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_qa_eng` | **StreamingLLM** | 12.5% | **6.82** | 6.7 -> 4.2 (+2.5) | 250.4 | 2623 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_qa_eng` | **SnapKV** | 12.5% | **11.17** | 10.3 -> 8.0 (+2.2) | 250.4 | 3020 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_qa_eng` | **PyramidKV** | 12.5% | **9.61** | 8.7 -> 9.2 (-0.5) | 250.4 | 3020 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_qa_eng` | **Quest** | 12.5% | **8.86** | 7.9 -> 6.0 (+1.9) | 2003.1 | 2618 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_kv` | **FullKV** | 100% | **3.20** | 4.0 -> 0.0 (+4.0) | 962.7 | 709 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_kv` | **StreamingLLM** | 12.5% | **0.00** | 0.0 -> 0.0 (+0.0) | 120.3 | 709 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_kv` | **SnapKV** | 12.5% | **1.60** | 4.0 -> 0.0 (+4.0) | 120.3 | 869 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_kv` | **PyramidKV** | 12.5% | **1.60** | 0.0 -> 0.0 (+0.0) | 120.3 | 879 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_kv` | **Quest** | 12.5% | **0.80** | 0.0 -> 0.0 (+0.0) | 962.7 | 691 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_mf` | **FullKV** | 100% | **2.40** | 0.0 -> 0.0 (+0.0) | 963.9 | 697 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_mf` | **StreamingLLM** | 12.5% | **0.80** | 0.0 -> 4.0 (-4.0) | 120.5 | 708 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_mf` | **SnapKV** | 12.5% | **4.80** | 0.0 -> 8.0 (-8.0) | 120.5 | 871 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_mf` | **PyramidKV** | 12.5% | **4.80** | 0.0 -> 4.0 (-4.0) | 120.5 | 883 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_mf` | **Quest** | 12.5% | **2.40** | 0.0 -> 0.0 (+0.0) | 963.9 | 699 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_vt` | **FullKV** | 100% | **11.68** | 8.8 -> 12.0 (-3.2) | 963.1 | 696 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_vt` | **StreamingLLM** | 12.5% | **1.92** | 0.0 -> 0.8 (-0.8) | 120.4 | 709 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_vt` | **SnapKV** | 12.5% | **10.88** | 10.4 -> 8.8 (+1.6) | 120.4 | 866 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_vt` | **PyramidKV** | 12.5% | **10.40** | 10.4 -> 10.4 (+0.0) | 120.4 | 880 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | SCBench | `scbench_vt` | **Quest** | 12.5% | **10.24** | 8.8 -> 10.4 (-1.6) | 963.1 | 693 | 25 |
| wave1_core | `Llama-3.2-1B-Instruct` | LongBench | `hotpotqa` | **FullKV** | 100% | **30.69** | — | 417.1 | 141 | 50 |
| wave1_core | `Llama-3.2-1B-Instruct` | LongBench | `hotpotqa` | **StreamingLLM** | 12.5% | **28.89** | — | 52.1 | 144 | 50 |
| wave1_core | `Llama-3.2-1B-Instruct` | LongBench | `hotpotqa` | **SnapKV** | 12.5% | **30.80** | — | 52.1 | 249 | 50 |
| wave1_core | `Llama-3.2-1B-Instruct` | LongBench | `hotpotqa` | **PyramidKV** | 12.5% | **29.96** | — | 52.1 | 249 | 50 |
| wave1_core | `Llama-3.2-1B-Instruct` | LongBench | `hotpotqa` | **Quest** | 12.5% | **29.38** | — | 417.1 | 141 | 50 |
| wave1_core | `Llama-3.2-1B-Instruct` | LongBench | `2wikimqa` | **FullKV** | 100% | **27.93** | — | 220.6 | 48 | 50 |
| wave1_core | `Llama-3.2-1B-Instruct` | LongBench | `2wikimqa` | **StreamingLLM** | 12.5% | **25.39** | — | 27.7 | 49 | 50 |
| wave1_core | `Llama-3.2-1B-Instruct` | LongBench | `2wikimqa` | **SnapKV** | 12.5% | **28.53** | — | 27.7 | 106 | 50 |
| wave1_core | `Llama-3.2-1B-Instruct` | LongBench | `2wikimqa` | **PyramidKV** | 12.5% | **31.59** | — | 27.7 | 106 | 50 |
| wave1_core | `Llama-3.2-1B-Instruct` | LongBench | `2wikimqa` | **Quest** | 12.5% | **27.77** | — | 220.6 | 47 | 50 |
| wave1_core | `Llama-3.2-1B-Instruct` | LongBench | `qasper` | **FullKV** | 100% | **30.21** | — | 169.9 | 32 | 50 |
| wave1_core | `Llama-3.2-1B-Instruct` | LongBench | `qasper` | **StreamingLLM** | 12.5% | **17.50** | — | 21.2 | 33 | 50 |
| wave1_core | `Llama-3.2-1B-Instruct` | LongBench | `qasper` | **SnapKV** | 12.5% | **22.59** | — | 21.2 | 77 | 50 |
| wave1_core | `Llama-3.2-1B-Instruct` | LongBench | `qasper` | **PyramidKV** | 12.5% | **21.39** | — | 21.2 | 76 | 50 |
| wave1_core | `Llama-3.2-1B-Instruct` | LongBench | `qasper` | **Quest** | 12.5% | **24.76** | — | 169.9 | 32 | 50 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@4096` | **FullKV** | 100% | **100.00** | — | 114.9 | 7 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@4096` | **StreamingLLM** | 12.5% | **17.50** | — | 14.3 | 7 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@4096` | **SnapKV** | 12.5% | **100.00** | — | 14.3 | 42 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@4096` | **PyramidKV** | 12.5% | **100.00** | — | 14.3 | 42 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@4096` | **Quest** | 12.5% | **100.00** | — | 114.9 | 7 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@16384` | **FullKV** | 100% | **100.00** | — | 471.2 | 171 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@16384` | **StreamingLLM** | 12.5% | **20.00** | — | 58.9 | 173 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@16384` | **SnapKV** | 12.5% | **100.00** | — | 58.9 | 284 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@16384` | **PyramidKV** | 12.5% | **100.00** | — | 58.9 | 284 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@16384` | **Quest** | 12.5% | **100.00** | — | 471.2 | 171 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@32768` | **FullKV** | 100% | **100.00** | — | 977.4 | 690 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@32768` | **StreamingLLM** | 12.5% | **5.00** | — | 122.2 | 693 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@32768` | **SnapKV** | 12.5% | **100.00** | — | 122.2 | 888 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@32768` | **PyramidKV** | 12.5% | **100.00** | — | 122.2 | 900 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@32768` | **Quest** | 12.5% | **100.00** | — | 977.4 | 690 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_multikey_1@16384` | **FullKV** | 100% | **95.00** | — | 437.3 | 177 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_multikey_1@16384` | **StreamingLLM** | 12.5% | **12.50** | — | 54.6 | 181 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_multikey_1@16384` | **SnapKV** | 12.5% | **90.00** | — | 54.6 | 262 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_multikey_1@16384` | **PyramidKV** | 12.5% | **97.50** | — | 54.6 | 262 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_multikey_1@16384` | **Quest** | 12.5% | **72.50** | — | 437.3 | 176 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_multiquery@16384` | **FullKV** | 100% | **95.62** | — | 438.2 | 177 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_multiquery@16384` | **StreamingLLM** | 12.5% | **13.12** | — | 54.8 | 181 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_multiquery@16384` | **SnapKV** | 12.5% | **63.12** | — | 54.8 | 262 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_multiquery@16384` | **PyramidKV** | 12.5% | **68.12** | — | 54.8 | 262 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `niah_multiquery@16384` | **Quest** | 12.5% | **51.88** | — | 438.2 | 177 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `vt@16384` | **FullKV** | 100% | **61.50** | — | 476.2 | 172 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `vt@16384` | **StreamingLLM** | 12.5% | **2.50** | — | 59.5 | 177 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `vt@16384` | **SnapKV** | 12.5% | **67.00** | — | 59.5 | 289 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `vt@16384` | **PyramidKV** | 12.5% | **65.50** | — | 59.5 | 289 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `vt@16384` | **Quest** | 12.5% | **63.00** | — | 476.2 | 172 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `qa_2@16384` | **FullKV** | 100% | **45.00** | — | 399.0 | 155 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `qa_2@16384` | **StreamingLLM** | 12.5% | **30.00** | — | 49.9 | 159 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `qa_2@16384` | **SnapKV** | 12.5% | **40.00** | — | 49.9 | 231 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `qa_2@16384` | **PyramidKV** | 12.5% | **40.00** | — | 49.9 | 230 | 40 |
| wave1_core | `Llama-3.2-1B-Instruct` | RULER | `qa_2@16384` | **Quest** | 12.5% | **47.50** | — | 399.0 | 155 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_qa_eng` | **FullKV** | 100% | **19.40** | 12.6 -> 13.1 (-0.5) | 843.0 | 1369 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_qa_eng` | **StreamingLLM** | 12.5% | **10.75** | 9.0 -> 7.6 (+1.4) | 105.4 | 1377 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_qa_eng` | **SnapKV** | 12.5% | **16.23** | 15.7 -> 8.9 (+6.8) | 105.4 | 1567 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_qa_eng` | **PyramidKV** | 12.5% | **16.21** | 15.3 -> 9.8 (+5.6) | 105.4 | 1571 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_qa_eng` | **Quest** | 12.5% | **14.36** | 11.5 -> 10.1 (+1.4) | 843.0 | 1368 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_kv` | **FullKV** | 100% | **16.00** | 20.0 -> 20.0 (+0.0) | 842.6 | 1368 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_kv` | **StreamingLLM** | 12.5% | **0.00** | 0.0 -> 0.0 (+0.0) | 105.3 | 1375 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_kv` | **SnapKV** | 12.5% | **3.20** | 4.0 -> 4.0 (+0.0) | 105.3 | 1573 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_kv` | **PyramidKV** | 12.5% | **3.20** | 4.0 -> 4.0 (+0.0) | 105.3 | 1576 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_kv` | **Quest** | 12.5% | **0.00** | 0.0 -> 0.0 (+0.0) | 842.6 | 1368 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_mf` | **FullKV** | 100% | **16.00** | 16.0 -> 28.0 (-12.0) | 843.3 | 1366 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_mf` | **StreamingLLM** | 12.5% | **9.60** | 8.0 -> 20.0 (-12.0) | 105.4 | 1373 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_mf` | **SnapKV** | 12.5% | **14.40** | 12.0 -> 20.0 (-8.0) | 105.4 | 1566 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_mf` | **PyramidKV** | 12.5% | **15.20** | 12.0 -> 16.0 (-4.0) | 105.4 | 1569 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_mf` | **Quest** | 12.5% | **7.20** | 12.0 -> 12.0 (+0.0) | 843.3 | 1367 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_vt` | **FullKV** | 100% | **18.24** | 18.4 -> 14.4 (+4.0) | 842.9 | 1369 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_vt` | **StreamingLLM** | 12.5% | **2.40** | 3.2 -> 3.2 (+0.0) | 105.4 | 1376 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_vt` | **SnapKV** | 12.5% | **15.84** | 12.8 -> 12.0 (+0.8) | 105.4 | 1567 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_vt` | **PyramidKV** | 12.5% | **17.44** | 15.2 -> 16.0 (-0.8) | 105.4 | 1571 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_vt` | **Quest** | 12.5% | **13.28** | 11.2 -> 9.6 (+1.6) | 842.9 | 1370 | 25 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | LongBench | `hotpotqa` | **FullKV** | 100% | **26.37** | — | 381.4 | 367 | 50 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | LongBench | `hotpotqa` | **StreamingLLM** | 12.5% | **16.99** | — | 47.7 | 371 | 50 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | LongBench | `hotpotqa` | **SnapKV** | 12.5% | **23.39** | — | 47.7 | 451 | 50 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | LongBench | `hotpotqa` | **PyramidKV** | 12.5% | **23.77** | — | 47.7 | 451 | 50 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | LongBench | `hotpotqa` | **Quest** | 12.5% | **24.31** | — | 381.4 | 367 | 50 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | LongBench | `2wikimqa` | **FullKV** | 100% | **24.91** | — | 203.4 | 123 | 50 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | LongBench | `2wikimqa` | **StreamingLLM** | 12.5% | **20.71** | — | 25.5 | 125 | 50 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | LongBench | `2wikimqa` | **SnapKV** | 12.5% | **23.47** | — | 25.5 | 184 | 50 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | LongBench | `2wikimqa` | **PyramidKV** | 12.5% | **23.71** | — | 25.5 | 184 | 50 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | LongBench | `2wikimqa` | **Quest** | 12.5% | **23.56** | — | 203.4 | 122 | 50 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | LongBench | `qasper` | **FullKV** | 100% | **34.51** | — | 151.4 | 75 | 50 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | LongBench | `qasper` | **StreamingLLM** | 12.5% | **18.71** | — | 18.9 | 76 | 50 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | LongBench | `qasper` | **SnapKV** | 12.5% | **26.08** | — | 18.9 | 124 | 50 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | LongBench | `qasper` | **PyramidKV** | 12.5% | **25.86** | — | 18.9 | 123 | 50 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | LongBench | `qasper` | **Quest** | 12.5% | **27.22** | — | 151.4 | 74 | 50 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@4096` | **FullKV** | 100% | **100.00** | — | 100.6 | 12 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@4096` | **StreamingLLM** | 12.5% | **17.50** | — | 12.6 | 13 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@4096` | **SnapKV** | 12.5% | **100.00** | — | 12.6 | 62 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@4096` | **PyramidKV** | 12.5% | **100.00** | — | 12.6 | 62 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@4096` | **Quest** | 12.5% | **100.00** | — | 100.6 | 13 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@16384` | **FullKV** | 100% | **100.00** | — | 412.4 | 363 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@16384` | **StreamingLLM** | 12.5% | **20.00** | — | 51.5 | 368 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@16384` | **SnapKV** | 12.5% | **100.00** | — | 51.5 | 480 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@16384` | **PyramidKV** | 12.5% | **100.00** | — | 51.5 | 480 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@16384` | **Quest** | 12.5% | **100.00** | — | 412.4 | 364 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@32768` | **FullKV** | 100% | **100.00** | — | 855.3 | 1365 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@32768` | **StreamingLLM** | 12.5% | **5.00** | — | 106.9 | 1373 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@32768` | **SnapKV** | 12.5% | **100.00** | — | 106.9 | 1583 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@32768` | **PyramidKV** | 12.5% | **100.00** | — | 106.9 | 1587 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@32768` | **Quest** | 12.5% | **100.00** | — | 855.3 | 1366 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multikey_1@16384` | **FullKV** | 100% | **97.50** | — | 384.1 | 354 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multikey_1@16384` | **StreamingLLM** | 12.5% | **12.50** | — | 48.0 | 357 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multikey_1@16384` | **SnapKV** | 12.5% | **27.50** | — | 48.0 | 433 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multikey_1@16384` | **PyramidKV** | 12.5% | **25.00** | — | 48.0 | 433 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multikey_1@16384` | **Quest** | 12.5% | **95.00** | — | 384.1 | 354 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multiquery@16384` | **FullKV** | 100% | **81.25** | — | 384.9 | 354 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multiquery@16384` | **StreamingLLM** | 12.5% | **12.50** | — | 48.1 | 357 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multiquery@16384` | **SnapKV** | 12.5% | **11.25** | — | 48.1 | 432 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multiquery@16384` | **PyramidKV** | 12.5% | **5.00** | — | 48.1 | 433 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multiquery@16384` | **Quest** | 12.5% | **71.25** | — | 384.9 | 355 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `vt@16384` | **FullKV** | 100% | **89.50** | — | 416.9 | 363 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `vt@16384` | **StreamingLLM** | 12.5% | **16.50** | — | 52.1 | 367 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `vt@16384` | **SnapKV** | 12.5% | **89.00** | — | 52.1 | 481 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `vt@16384` | **PyramidKV** | 12.5% | **89.50** | — | 52.1 | 481 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `vt@16384` | **Quest** | 12.5% | **88.50** | — | 416.9 | 363 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `qa_2@16384` | **FullKV** | 100% | **47.50** | — | 367.8 | 343 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `qa_2@16384` | **StreamingLLM** | 12.5% | **25.00** | — | 46.0 | 346 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `qa_2@16384` | **SnapKV** | 12.5% | **40.00** | — | 46.0 | 414 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `qa_2@16384` | **PyramidKV** | 12.5% | **42.50** | — | 46.0 | 414 | 40 |
| wave1_core | `Qwen2.5-1.5B-Instruct` | RULER | `qa_2@16384` | **Quest** | 12.5% | **40.00** | — | 367.8 | 343 | 40 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_qa_eng` | **FullKV** | 100% | **11.94** | 8.2 -> 8.5 (-0.4) | 3370.0 | 1696 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_qa_eng` | **StreamingLLM** | 12.5% | **8.48** | 6.6 -> 5.1 (+1.5) | 421.2 | 1703 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_qa_eng` | **SnapKV** | 12.5% | **10.54** | 8.0 -> 9.7 (-1.7) | 421.2 | 1894 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_qa_eng` | **PyramidKV** | 12.5% | **11.56** | 8.3 -> 9.6 (-1.3) | 421.2 | 1898 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_qa_eng` | **Quest** | 12.5% | **9.03** | 7.8 -> 3.3 (+4.5) | 3370.0 | 1695 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_kv` | **FullKV** | 100% | **10.40** | 8.0 -> 12.0 (-4.0) | 3370.2 | 1697 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_kv` | **StreamingLLM** | 12.5% | **0.00** | 0.0 -> 0.0 (+0.0) | 421.2 | 1703 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_kv` | **SnapKV** | 12.5% | **3.20** | 0.0 -> 4.0 (-4.0) | 421.2 | 1895 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_kv` | **PyramidKV** | 12.5% | **2.40** | 0.0 -> 4.0 (-4.0) | 421.2 | 1899 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_kv` | **Quest** | 12.5% | **0.80** | 0.0 -> 0.0 (+0.0) | 3370.2 | 1697 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_mf` | **FullKV** | 100% | **8.80** | 12.0 -> 8.0 (+4.0) | 3371.2 | 1694 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_mf` | **StreamingLLM** | 12.5% | **7.20** | 4.0 -> 8.0 (-4.0) | 421.4 | 1701 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_mf` | **SnapKV** | 12.5% | **8.80** | 12.0 -> 8.0 (+4.0) | 421.4 | 1890 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_mf` | **PyramidKV** | 12.5% | **9.60** | 12.0 -> 12.0 (+0.0) | 421.4 | 1894 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_mf` | **Quest** | 12.5% | **8.00** | 12.0 -> 8.0 (+4.0) | 3371.2 | 1694 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_vt` | **FullKV** | 100% | **13.28** | 10.4 -> 13.6 (-3.2) | 3371.5 | 1699 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_vt` | **StreamingLLM** | 12.5% | **3.04** | 0.8 -> 1.6 (-0.8) | 421.4 | 1705 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_vt` | **SnapKV** | 12.5% | **15.52** | 10.4 -> 16.0 (-5.6) | 421.4 | 1894 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_vt` | **PyramidKV** | 12.5% | **15.52** | 11.2 -> 14.4 (-3.2) | 421.4 | 1898 | 25 |
| wave1_core | `Qwen3-1.7B` | SCBench | `scbench_vt` | **Quest** | 12.5% | **13.44** | 8.8 -> 12.0 (-3.2) | 3371.5 | 1698 | 25 |
| wave1_core | `Qwen3-1.7B` | LongBench | `hotpotqa` | **FullKV** | 100% | **35.97** | — | 1523.9 | 468 | 50 |
| wave1_core | `Qwen3-1.7B` | LongBench | `hotpotqa` | **StreamingLLM** | 12.5% | **24.44** | — | 190.4 | 471 | 50 |
| wave1_core | `Qwen3-1.7B` | LongBench | `hotpotqa` | **SnapKV** | 12.5% | **31.76** | — | 190.4 | 558 | 50 |
| wave1_core | `Qwen3-1.7B` | LongBench | `hotpotqa` | **PyramidKV** | 12.5% | **33.76** | — | 190.4 | 558 | 50 |
| wave1_core | `Qwen3-1.7B` | LongBench | `hotpotqa` | **Quest** | 12.5% | **33.71** | — | 1523.9 | 468 | 50 |
| wave1_core | `Qwen3-1.7B` | LongBench | `2wikimqa` | **FullKV** | 100% | **27.60** | — | 811.6 | 162 | 50 |
| wave1_core | `Qwen3-1.7B` | LongBench | `2wikimqa` | **StreamingLLM** | 12.5% | **24.17** | — | 101.8 | 165 | 50 |
| wave1_core | `Qwen3-1.7B` | LongBench | `2wikimqa` | **SnapKV** | 12.5% | **23.03** | — | 101.8 | 229 | 50 |
| wave1_core | `Qwen3-1.7B` | LongBench | `2wikimqa` | **PyramidKV** | 12.5% | **20.88** | — | 101.8 | 229 | 50 |
| wave1_core | `Qwen3-1.7B` | LongBench | `2wikimqa` | **Quest** | 12.5% | **26.55** | — | 811.6 | 162 | 50 |
| wave1_core | `Qwen3-1.7B` | LongBench | `qasper` | **FullKV** | 100% | **40.73** | — | 603.6 | 99 | 50 |
| wave1_core | `Qwen3-1.7B` | LongBench | `qasper` | **StreamingLLM** | 12.5% | **27.95** | — | 75.4 | 101 | 50 |
| wave1_core | `Qwen3-1.7B` | LongBench | `qasper` | **SnapKV** | 12.5% | **32.94** | — | 75.4 | 153 | 50 |
| wave1_core | `Qwen3-1.7B` | LongBench | `qasper` | **PyramidKV** | 12.5% | **29.75** | — | 75.4 | 153 | 50 |
| wave1_core | `Qwen3-1.7B` | LongBench | `qasper` | **Quest** | 12.5% | **41.45** | — | 603.6 | 99 | 50 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_single_1@4096` | **FullKV** | 100% | **100.00** | — | 402.5 | 21 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_single_1@4096` | **StreamingLLM** | 12.5% | **17.50** | — | 50.2 | 23 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_single_1@4096` | **SnapKV** | 12.5% | **100.00** | — | 50.2 | 81 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_single_1@4096` | **PyramidKV** | 12.5% | **95.00** | — | 50.2 | 81 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_single_1@4096` | **Quest** | 12.5% | **100.00** | — | 402.5 | 21 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_single_1@16384` | **FullKV** | 100% | **100.00** | — | 1649.4 | 470 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_single_1@16384` | **StreamingLLM** | 12.5% | **20.00** | — | 206.1 | 475 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_single_1@16384` | **SnapKV** | 12.5% | **100.00** | — | 206.1 | 592 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_single_1@16384` | **PyramidKV** | 12.5% | **100.00** | — | 206.1 | 592 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_single_1@16384` | **Quest** | 12.5% | **100.00** | — | 1649.4 | 470 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_single_1@32768` | **FullKV** | 100% | **100.00** | — | 3421.3 | 1724 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_single_1@32768` | **StreamingLLM** | 12.5% | **5.00** | — | 427.6 | 1733 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_single_1@32768` | **SnapKV** | 12.5% | **100.00** | — | 427.6 | 1953 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_single_1@32768` | **PyramidKV** | 12.5% | **100.00** | — | 427.6 | 1957 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_single_1@32768` | **Quest** | 12.5% | **100.00** | — | 3421.3 | 1724 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_multikey_1@16384` | **FullKV** | 100% | **97.50** | — | 1536.2 | 452 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_multikey_1@16384` | **StreamingLLM** | 12.5% | **12.50** | — | 192.0 | 456 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_multikey_1@16384` | **SnapKV** | 12.5% | **80.00** | — | 192.0 | 547 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_multikey_1@16384` | **PyramidKV** | 12.5% | **80.00** | — | 192.0 | 547 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_multikey_1@16384` | **Quest** | 12.5% | **97.50** | — | 1536.2 | 452 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_multiquery@16384` | **FullKV** | 100% | **64.38** | — | 1539.7 | 453 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_multiquery@16384` | **StreamingLLM** | 12.5% | **11.88** | — | 192.4 | 456 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_multiquery@16384` | **SnapKV** | 12.5% | **58.75** | — | 192.4 | 546 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_multiquery@16384` | **PyramidKV** | 12.5% | **54.38** | — | 192.4 | 546 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `niah_multiquery@16384` | **Quest** | 12.5% | **61.25** | — | 1539.7 | 453 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `vt@16384` | **FullKV** | 100% | **94.00** | — | 1667.7 | 473 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `vt@16384` | **StreamingLLM** | 12.5% | **16.00** | — | 208.4 | 478 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `vt@16384` | **SnapKV** | 12.5% | **93.00** | — | 208.4 | 596 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `vt@16384` | **PyramidKV** | 12.5% | **93.00** | — | 208.4 | 595 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `vt@16384` | **Quest** | 12.5% | **93.50** | — | 1667.7 | 473 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `qa_2@16384` | **FullKV** | 100% | **55.00** | — | 1471.0 | 434 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `qa_2@16384` | **StreamingLLM** | 12.5% | **32.50** | — | 183.8 | 437 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `qa_2@16384` | **SnapKV** | 12.5% | **42.50** | — | 183.8 | 513 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `qa_2@16384` | **PyramidKV** | 12.5% | **47.50** | — | 183.8 | 513 | 40 |
| wave1_core | `Qwen3-1.7B` | RULER | `qa_2@16384` | **Quest** | 12.5% | **45.00** | — | 1471.0 | 434 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_qa_eng` | **StreamingLLM** | 10.0% | **7.94** | 10.5 -> 3.1 (+7.3) | 96.3 | 709 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_qa_eng` | **SnapKV** | 10.0% | **11.06** | 6.9 -> 13.3 (-6.4) | 96.3 | 867 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_qa_eng` | **PyramidKV** | 10.0% | **9.83** | 6.8 -> 8.4 (-1.6) | 96.3 | 882 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_qa_eng` | **Quest** | 10.0% | **10.84** | 9.2 -> 8.0 (+1.1) | 963.6 | 702 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_qa_eng` | **StreamingLLM** | 25.0% | **9.09** | 9.9 -> 6.8 (+3.1) | 240.9 | 707 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_qa_eng` | **SnapKV** | 25.0% | **13.84** | 8.2 -> 12.3 (-4.1) | 240.9 | 888 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_qa_eng` | **PyramidKV** | 25.0% | **13.14** | 9.1 -> 13.3 (-4.2) | 240.9 | 886 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_qa_eng` | **Quest** | 25.0% | **12.76** | 7.9 -> 13.3 (-5.4) | 963.6 | 699 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_kv` | **StreamingLLM** | 10.0% | **0.00** | 0.0 -> 0.0 (+0.0) | 96.2 | 703 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_kv` | **SnapKV** | 10.0% | **0.50** | 0.0 -> 0.0 (+0.0) | 96.2 | 869 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_kv` | **PyramidKV** | 10.0% | **0.50** | 2.5 -> 0.0 (+2.5) | 96.2 | 883 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_kv` | **Quest** | 10.0% | **0.50** | 0.0 -> 0.0 (+0.0) | 962.6 | 697 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_kv` | **StreamingLLM** | 25.0% | **0.00** | 0.0 -> 0.0 (+0.0) | 240.7 | 703 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_kv` | **SnapKV** | 25.0% | **1.00** | 2.5 -> 0.0 (+2.5) | 240.7 | 889 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_kv` | **PyramidKV** | 25.0% | **1.00** | 2.5 -> 0.0 (+2.5) | 240.7 | 889 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_kv` | **Quest** | 25.0% | **0.50** | 0.0 -> 0.0 (+0.0) | 962.6 | 696 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_vt` | **StreamingLLM** | 10.0% | **1.50** | 0.0 -> 1.0 (-1.0) | 96.3 | 706 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_vt` | **SnapKV** | 10.0% | **10.10** | 11.5 -> 9.0 (+2.5) | 96.3 | 869 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_vt` | **PyramidKV** | 10.0% | **10.60** | 11.5 -> 11.0 (+0.5) | 96.3 | 873 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_vt` | **Quest** | 10.0% | **10.70** | 11.0 -> 9.5 (+1.5) | 963.1 | 696 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_vt` | **StreamingLLM** | 25.0% | **5.90** | 4.5 -> 6.0 (-1.5) | 240.8 | 706 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_vt` | **SnapKV** | 25.0% | **10.40** | 10.0 -> 9.5 (+0.5) | 240.8 | 886 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_vt` | **PyramidKV** | 25.0% | **12.20** | 11.0 -> 11.0 (+0.0) | 240.8 | 886 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | SCBench | `scbench_vt` | **Quest** | 25.0% | **11.00** | 10.0 -> 12.5 (-2.5) | 963.1 | 698 | 40 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `hotpotqa` | **StreamingLLM** | 10.0% | **24.12** | — | 40.9 | 142 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `hotpotqa` | **SnapKV** | 10.0% | **30.55** | — | 40.9 | 242 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `hotpotqa` | **PyramidKV** | 10.0% | **28.88** | — | 40.9 | 242 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `hotpotqa` | **Quest** | 10.0% | **28.96** | — | 408.8 | 139 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `hotpotqa` | **StreamingLLM** | 25.0% | **28.15** | — | 102.2 | 142 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `hotpotqa` | **SnapKV** | 25.0% | **30.31** | — | 102.2 | 242 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `hotpotqa` | **PyramidKV** | 25.0% | **31.07** | — | 102.2 | 247 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `hotpotqa` | **Quest** | 25.0% | **29.56** | — | 408.8 | 139 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `2wikimqa` | **StreamingLLM** | 10.0% | **23.08** | — | 22.4 | 50 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `2wikimqa` | **SnapKV** | 10.0% | **28.76** | — | 22.4 | 112 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `2wikimqa` | **PyramidKV** | 10.0% | **28.57** | — | 22.4 | 112 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `2wikimqa` | **Quest** | 10.0% | **25.49** | — | 222.6 | 48 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `2wikimqa` | **StreamingLLM** | 25.0% | **23.57** | — | 55.6 | 50 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `2wikimqa` | **SnapKV** | 25.0% | **27.73** | — | 55.6 | 108 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `2wikimqa` | **PyramidKV** | 25.0% | **28.55** | — | 55.6 | 109 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `2wikimqa` | **Quest** | 25.0% | **26.70** | — | 222.6 | 48 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `qasper` | **StreamingLLM** | 10.0% | **12.84** | — | 16.5 | 34 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `qasper` | **SnapKV** | 10.0% | **19.90** | — | 16.5 | 75 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `qasper` | **PyramidKV** | 10.0% | **17.80** | — | 16.5 | 75 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `qasper` | **Quest** | 10.0% | **19.41** | — | 164.0 | 32 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `qasper` | **StreamingLLM** | 25.0% | **18.16** | — | 41.0 | 36 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `qasper` | **SnapKV** | 25.0% | **24.38** | — | 41.0 | 76 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `qasper` | **PyramidKV** | 25.0% | **23.62** | — | 41.0 | 75 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | LongBench | `qasper` | **Quest** | 25.0% | **22.76** | — | 164.0 | 33 | 100 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@32768` | **StreamingLLM** | 10.0% | **6.00** | — | 97.7 | 694 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@32768` | **SnapKV** | 10.0% | **100.00** | — | 97.7 | 889 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@32768` | **PyramidKV** | 10.0% | **100.00** | — | 97.7 | 898 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@32768` | **Quest** | 10.0% | **100.00** | — | 977.4 | 690 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@32768` | **StreamingLLM** | 25.0% | **14.00** | — | 244.3 | 692 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@32768` | **SnapKV** | 25.0% | **100.00** | — | 244.3 | 907 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@32768` | **PyramidKV** | 25.0% | **100.00** | — | 244.3 | 907 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `niah_single_1@32768` | **Quest** | 25.0% | **100.00** | — | 977.4 | 690 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `niah_multikey_1@32768` | **StreamingLLM** | 10.0% | **6.00** | — | 89.4 | 535 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `niah_multikey_1@32768` | **SnapKV** | 10.0% | **72.00** | — | 89.4 | 774 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `niah_multikey_1@32768` | **PyramidKV** | 10.0% | **82.00** | — | 89.4 | 780 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `niah_multikey_1@32768` | **Quest** | 10.0% | **46.00** | — | 894.4 | 531 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `niah_multikey_1@32768` | **StreamingLLM** | 25.0% | **24.00** | — | 223.6 | 535 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `niah_multikey_1@32768` | **SnapKV** | 25.0% | **78.00** | — | 223.6 | 793 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `niah_multikey_1@32768` | **PyramidKV** | 25.0% | **84.00** | — | 223.6 | 791 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `niah_multikey_1@32768` | **Quest** | 25.0% | **68.00** | — | 894.4 | 532 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `qa_2@32768` | **StreamingLLM** | 10.0% | **26.00** | — | 81.1 | 538 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `qa_2@32768` | **SnapKV** | 10.0% | **34.00** | — | 81.1 | 668 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `qa_2@32768` | **PyramidKV** | 10.0% | **34.00** | — | 81.1 | 671 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `qa_2@32768` | **Quest** | 10.0% | **34.00** | — | 810.9 | 530 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `qa_2@32768` | **StreamingLLM** | 25.0% | **26.00** | — | 202.7 | 538 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `qa_2@32768` | **SnapKV** | 25.0% | **34.00** | — | 202.7 | 685 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `qa_2@32768` | **PyramidKV** | 25.0% | **34.00** | — | 202.7 | 682 | 50 |
| wave2_pareto | `Llama-3.2-1B-Instruct` | RULER | `qa_2@32768` | **Quest** | 25.0% | **32.00** | — | 810.9 | 528 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_qa_eng` | **StreamingLLM** | 10.0% | **9.37** | 12.0 -> 7.0 (+5.0) | 84.3 | 1374 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_qa_eng` | **SnapKV** | 10.0% | **18.53** | 21.7 -> 16.0 (+5.7) | 84.3 | 1566 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_qa_eng` | **PyramidKV** | 10.0% | **14.63** | 21.2 -> 9.7 (+11.5) | 84.3 | 1568 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_qa_eng` | **Quest** | 10.0% | **15.70** | 17.4 -> 20.0 (-2.6) | 843.0 | 1367 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_qa_eng` | **StreamingLLM** | 25.0% | **11.33** | 11.7 -> 8.7 (+3.0) | 210.7 | 1374 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_qa_eng` | **SnapKV** | 25.0% | **20.31** | 19.8 -> 16.5 (+3.4) | 210.7 | 1573 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_qa_eng` | **PyramidKV** | 25.0% | **19.83** | 20.5 -> 16.5 (+4.0) | 210.7 | 1572 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_qa_eng` | **Quest** | 25.0% | **19.63** | 16.2 -> 18.8 (-2.6) | 843.0 | 1367 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_kv` | **StreamingLLM** | 10.0% | **0.00** | 0.0 -> 0.0 (+0.0) | 84.2 | 1374 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_kv` | **SnapKV** | 10.0% | **2.00** | 2.5 -> 2.5 (+0.0) | 84.2 | 1573 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_kv` | **PyramidKV** | 10.0% | **1.50** | 2.5 -> 2.5 (+0.0) | 84.2 | 1575 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_kv` | **Quest** | 10.0% | **0.00** | 0.0 -> 0.0 (+0.0) | 842.6 | 1368 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_kv` | **StreamingLLM** | 25.0% | **0.00** | 0.0 -> 0.0 (+0.0) | 210.6 | 1375 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_kv` | **SnapKV** | 25.0% | **3.50** | 7.5 -> 2.5 (+5.0) | 210.6 | 1581 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_kv` | **PyramidKV** | 25.0% | **3.50** | 7.5 -> 2.5 (+5.0) | 210.6 | 1580 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_kv` | **Quest** | 25.0% | **0.00** | 0.0 -> 0.0 (+0.0) | 842.6 | 1368 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_vt` | **StreamingLLM** | 10.0% | **1.40** | 0.5 -> 1.5 (-1.0) | 84.3 | 1376 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_vt` | **SnapKV** | 10.0% | **15.10** | 13.5 -> 16.5 (-3.0) | 84.3 | 1569 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_vt` | **PyramidKV** | 10.0% | **16.70** | 15.5 -> 17.0 (-1.5) | 84.3 | 1571 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_vt` | **Quest** | 10.0% | **11.50** | 13.0 -> 9.5 (+3.5) | 842.9 | 1369 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_vt` | **StreamingLLM** | 25.0% | **7.80** | 7.5 -> 4.0 (+3.5) | 210.7 | 1376 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_vt` | **SnapKV** | 25.0% | **17.20** | 17.5 -> 22.0 (-4.5) | 210.7 | 1575 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_vt` | **PyramidKV** | 25.0% | **18.40** | 19.0 -> 21.5 (-2.5) | 210.7 | 1574 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | SCBench | `scbench_vt` | **Quest** | 25.0% | **15.20** | 14.0 -> 14.5 (-0.5) | 842.9 | 1370 | 40 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `hotpotqa` | **StreamingLLM** | 10.0% | **18.01** | — | 37.5 | 358 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `hotpotqa` | **SnapKV** | 10.0% | **27.77** | — | 37.5 | 439 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `hotpotqa` | **PyramidKV** | 10.0% | **27.78** | — | 37.5 | 439 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `hotpotqa` | **Quest** | 10.0% | **25.30** | — | 374.6 | 355 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `hotpotqa` | **StreamingLLM** | 25.0% | **23.50** | — | 93.7 | 358 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `hotpotqa` | **SnapKV** | 25.0% | **27.55** | — | 93.7 | 443 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `hotpotqa` | **PyramidKV** | 25.0% | **28.23** | — | 93.7 | 446 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `hotpotqa` | **Quest** | 25.0% | **26.84** | — | 374.6 | 355 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `2wikimqa` | **StreamingLLM** | 10.0% | **18.27** | — | 20.6 | 126 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `2wikimqa` | **SnapKV** | 10.0% | **22.02** | — | 20.6 | 187 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `2wikimqa` | **PyramidKV** | 10.0% | **22.27** | — | 20.6 | 188 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `2wikimqa` | **Quest** | 10.0% | **22.20** | — | 204.7 | 123 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `2wikimqa` | **StreamingLLM** | 25.0% | **20.75** | — | 51.2 | 126 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `2wikimqa` | **SnapKV** | 25.0% | **23.44** | — | 51.2 | 187 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `2wikimqa` | **PyramidKV** | 25.0% | **23.25** | — | 51.2 | 189 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `2wikimqa` | **Quest** | 25.0% | **23.41** | — | 204.7 | 123 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `qasper` | **StreamingLLM** | 10.0% | **15.67** | — | 14.7 | 75 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `qasper` | **SnapKV** | 10.0% | **23.49** | — | 14.7 | 123 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `qasper` | **PyramidKV** | 10.0% | **21.92** | — | 14.7 | 122 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `qasper` | **Quest** | 10.0% | **23.16** | — | 146.4 | 74 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `qasper` | **StreamingLLM** | 25.0% | **19.56** | — | 36.6 | 75 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `qasper` | **SnapKV** | 25.0% | **24.93** | — | 36.6 | 122 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `qasper` | **PyramidKV** | 25.0% | **24.93** | — | 36.6 | 122 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | LongBench | `qasper` | **Quest** | 25.0% | **28.56** | — | 146.4 | 74 | 100 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@32768` | **StreamingLLM** | 10.0% | **6.00** | — | 85.5 | 1372 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@32768` | **SnapKV** | 10.0% | **100.00** | — | 85.5 | 1582 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@32768` | **PyramidKV** | 10.0% | **100.00** | — | 85.5 | 1584 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@32768` | **Quest** | 10.0% | **98.00** | — | 855.3 | 1365 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@32768` | **StreamingLLM** | 25.0% | **14.00** | — | 213.8 | 1372 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@32768` | **SnapKV** | 25.0% | **100.00** | — | 213.8 | 1589 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@32768` | **PyramidKV** | 25.0% | **100.00** | — | 213.8 | 1588 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `niah_single_1@32768` | **Quest** | 25.0% | **100.00** | — | 855.3 | 1365 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multikey_1@32768` | **StreamingLLM** | 10.0% | **6.00** | — | 78.7 | 1334 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multikey_1@32768` | **SnapKV** | 10.0% | **16.00** | — | 78.7 | 1431 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multikey_1@32768` | **PyramidKV** | 10.0% | **16.00** | — | 78.7 | 1433 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multikey_1@32768` | **Quest** | 10.0% | **90.00** | — | 786.6 | 1331 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multikey_1@32768` | **StreamingLLM** | 25.0% | **28.00** | — | 196.6 | 1334 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multikey_1@32768` | **SnapKV** | 25.0% | **52.00** | — | 196.6 | 1437 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multikey_1@32768` | **PyramidKV** | 25.0% | **60.00** | — | 196.6 | 1436 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `niah_multikey_1@32768` | **Quest** | 25.0% | **94.00** | — | 786.6 | 1331 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `qa_2@32768` | **StreamingLLM** | 10.0% | **34.00** | — | 75.0 | 1093 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `qa_2@32768` | **SnapKV** | 10.0% | **40.00** | — | 75.0 | 1280 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `qa_2@32768` | **PyramidKV** | 10.0% | **40.00** | — | 75.0 | 1282 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `qa_2@32768` | **Quest** | 10.0% | **30.00** | — | 750.5 | 1085 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `qa_2@32768` | **StreamingLLM** | 25.0% | **34.00** | — | 187.6 | 1094 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `qa_2@32768` | **SnapKV** | 25.0% | **32.00** | — | 187.6 | 1288 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `qa_2@32768` | **PyramidKV** | 25.0% | **38.00** | — | 187.6 | 1287 | 50 |
| wave2_pareto | `Qwen2.5-1.5B-Instruct` | RULER | `qa_2@32768` | **Quest** | 25.0% | **34.00** | — | 750.5 | 1087 | 50 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_qa_eng` | **StreamingLLM** | 10.0% | **9.12** | 7.7 -> 4.5 (+3.2) | 336.9 | 1704 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_qa_eng` | **SnapKV** | 10.0% | **12.33** | 10.2 -> 12.0 (-1.8) | 336.9 | 1895 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_qa_eng` | **PyramidKV** | 10.0% | **11.41** | 10.0 -> 9.2 (+0.8) | 336.9 | 1897 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_qa_eng` | **Quest** | 10.0% | **9.87** | 9.4 -> 6.7 (+2.7) | 3370.1 | 1697 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_qa_eng` | **StreamingLLM** | 25.0% | **9.16** | 6.6 -> 6.4 (+0.2) | 842.5 | 1704 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_qa_eng` | **SnapKV** | 25.0% | **11.23** | 9.8 -> 6.9 (+2.9) | 842.5 | 1903 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_qa_eng` | **PyramidKV** | 25.0% | **11.68** | 9.9 -> 8.2 (+1.7) | 842.5 | 1902 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_qa_eng` | **Quest** | 25.0% | **12.06** | 9.6 -> 12.0 (-2.4) | 3370.1 | 1697 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_kv` | **StreamingLLM** | 10.0% | **0.00** | 0.0 -> 0.0 (+0.0) | 337.0 | 1705 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_kv` | **SnapKV** | 10.0% | **2.00** | 0.0 -> 2.5 (-2.5) | 337.0 | 1896 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_kv` | **PyramidKV** | 10.0% | **1.50** | 2.5 -> 2.5 (+0.0) | 337.0 | 1898 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_kv` | **Quest** | 10.0% | **0.00** | 0.0 -> 0.0 (+0.0) | 3370.2 | 1698 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_kv` | **StreamingLLM** | 25.0% | **0.00** | 0.0 -> 0.0 (+0.0) | 842.5 | 1704 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_kv` | **SnapKV** | 25.0% | **2.50** | 2.5 -> 2.5 (+0.0) | 842.5 | 1904 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_kv` | **PyramidKV** | 25.0% | **2.50** | 2.5 -> 2.5 (+0.0) | 842.5 | 1903 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_kv` | **Quest** | 25.0% | **0.50** | 0.0 -> 0.0 (+0.0) | 3370.2 | 1698 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_vt` | **StreamingLLM** | 10.0% | **1.90** | 0.5 -> 1.0 (-0.5) | 337.1 | 1705 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_vt` | **SnapKV** | 10.0% | **15.50** | 15.0 -> 17.0 (-2.0) | 337.1 | 1894 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_vt` | **PyramidKV** | 10.0% | **14.80** | 15.5 -> 16.0 (-0.5) | 337.1 | 1896 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_vt` | **Quest** | 10.0% | **14.30** | 13.5 -> 15.5 (-2.0) | 3371.5 | 1699 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_vt` | **StreamingLLM** | 25.0% | **5.70** | 3.5 -> 4.5 (-1.0) | 842.8 | 1706 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_vt` | **SnapKV** | 25.0% | **16.40** | 17.0 -> 17.5 (-0.5) | 842.8 | 1903 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_vt` | **PyramidKV** | 25.0% | **14.70** | 16.5 -> 15.5 (+1.0) | 842.8 | 1902 | 40 |
| wave2_pareto | `Qwen3-1.7B` | SCBench | `scbench_vt` | **Quest** | 25.0% | **12.90** | 13.5 -> 13.0 (+0.5) | 3371.5 | 1699 | 40 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `hotpotqa` | **StreamingLLM** | 10.0% | **31.01** | — | 149.7 | 456 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `hotpotqa` | **SnapKV** | 10.0% | **38.95** | — | 149.7 | 543 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `hotpotqa` | **PyramidKV** | 10.0% | **40.35** | — | 149.7 | 543 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `hotpotqa` | **Quest** | 10.0% | **41.04** | — | 1496.8 | 453 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `hotpotqa` | **StreamingLLM** | 25.0% | **37.85** | — | 374.1 | 456 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `hotpotqa` | **SnapKV** | 25.0% | **42.74** | — | 374.1 | 547 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `hotpotqa` | **PyramidKV** | 25.0% | **42.15** | — | 374.1 | 550 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `hotpotqa` | **Quest** | 25.0% | **42.80** | — | 1496.8 | 453 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `2wikimqa` | **StreamingLLM** | 10.0% | **21.35** | — | 82.2 | 166 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `2wikimqa` | **SnapKV** | 10.0% | **23.50** | — | 82.2 | 232 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `2wikimqa` | **PyramidKV** | 10.0% | **22.42** | — | 82.2 | 232 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `2wikimqa` | **Quest** | 10.0% | **23.70** | — | 816.9 | 164 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `2wikimqa` | **StreamingLLM** | 25.0% | **23.97** | — | 204.2 | 166 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `2wikimqa` | **SnapKV** | 25.0% | **24.21** | — | 204.2 | 233 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `2wikimqa` | **PyramidKV** | 25.0% | **24.17** | — | 204.2 | 234 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `2wikimqa` | **Quest** | 25.0% | **25.02** | — | 816.9 | 164 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `qasper` | **StreamingLLM** | 10.0% | **25.23** | — | 58.6 | 99 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `qasper` | **SnapKV** | 10.0% | **34.54** | — | 58.6 | 152 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `qasper` | **PyramidKV** | 10.0% | **29.51** | — | 58.6 | 152 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `qasper` | **Quest** | 10.0% | **35.71** | — | 583.7 | 97 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `qasper` | **StreamingLLM** | 25.0% | **26.95** | — | 145.9 | 99 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `qasper` | **SnapKV** | 25.0% | **35.91** | — | 145.9 | 152 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `qasper` | **PyramidKV** | 25.0% | **35.50** | — | 145.9 | 152 | 100 |
| wave2_pareto | `Qwen3-1.7B` | LongBench | `qasper` | **Quest** | 25.0% | **38.35** | — | 583.7 | 97 | 100 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `niah_single_1@32768` | **StreamingLLM** | 10.0% | **6.00** | — | 342.1 | 1733 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `niah_single_1@32768` | **SnapKV** | 10.0% | **100.00** | — | 342.1 | 1953 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `niah_single_1@32768` | **PyramidKV** | 10.0% | **100.00** | — | 342.1 | 1956 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `niah_single_1@32768` | **Quest** | 10.0% | **100.00** | — | 3421.3 | 1724 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `niah_single_1@32768` | **StreamingLLM** | 25.0% | **14.00** | — | 855.3 | 1733 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `niah_single_1@32768` | **SnapKV** | 25.0% | **100.00** | — | 855.3 | 1962 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `niah_single_1@32768` | **PyramidKV** | 25.0% | **100.00** | — | 855.3 | 1960 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `niah_single_1@32768` | **Quest** | 25.0% | **100.00** | — | 3421.3 | 1724 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `niah_multikey_1@32768` | **StreamingLLM** | 10.0% | **6.00** | — | 314.6 | 1641 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `niah_multikey_1@32768` | **SnapKV** | 10.0% | **82.00** | — | 314.6 | 1748 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `niah_multikey_1@32768` | **PyramidKV** | 10.0% | **78.00** | — | 314.6 | 1749 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `niah_multikey_1@32768` | **Quest** | 10.0% | **96.00** | — | 3146.4 | 1639 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `niah_multikey_1@32768` | **StreamingLLM** | 25.0% | **28.00** | — | 786.5 | 1641 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `niah_multikey_1@32768` | **SnapKV** | 25.0% | **94.00** | — | 786.5 | 1756 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `niah_multikey_1@32768` | **PyramidKV** | 25.0% | **90.00** | — | 786.5 | 1755 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `niah_multikey_1@32768` | **Quest** | 25.0% | **94.00** | — | 3146.4 | 1639 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `qa_2@32768` | **StreamingLLM** | 10.0% | **32.00** | — | 300.1 | 1382 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `qa_2@32768` | **SnapKV** | 10.0% | **42.00** | — | 300.1 | 1578 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `qa_2@32768` | **PyramidKV** | 10.0% | **42.00** | — | 300.1 | 1579 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `qa_2@32768` | **Quest** | 10.0% | **46.00** | — | 3001.9 | 1374 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `qa_2@32768` | **StreamingLLM** | 25.0% | **36.00** | — | 750.4 | 1382 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `qa_2@32768` | **SnapKV** | 25.0% | **48.00** | — | 750.4 | 1586 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `qa_2@32768` | **PyramidKV** | 25.0% | **48.00** | — | 750.4 | 1584 | 50 |
| wave2_pareto | `Qwen3-1.7B` | RULER | `qa_2@32768` | **Quest** | 25.0% | **42.00** | — | 3001.9 | 1374 | 50 |
