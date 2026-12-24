# TrajKV-SLM · Report version 1

[English ACL report](report.pdf) · [LaTeX source](latex/main.tex) · [External QA handoff](../../experiments/external_eval/README.md)

This public edition omits student IDs. The separate course PDF contains the required declarations and student IDs. Compile from latex/ with bash build.sh using TeX Live, pdfLaTeX and BibTeX. The ACL style and bibliography files come from https://github.com/acl-org/acl-style-files.

The study uses real Packed KV transfers and generated answers on filtered datasets. The standard 192 dialogues and 128 additional IDs are separate cohorts. The two QuAC wordings share 108 pairs. Identical deterministic inputs within a turn share a single decode. The ranking experiment is unsuitable for comparing TTFT.

The tables directory contains aggregate outcomes only. The standard estimates are in results.csv, the new cohort in extension.csv, and the corresponding model histories in generated.csv and extension_generated.csv. Pooled comparisons are exploratory. The three ranking alternatives change the incoming page choice with turnover fixed per question. timing.csv and paired_summary.csv come from separate systems measurements.

The external benchmark entry point includes the frozen experiment runtime. LongBench has a CPU page replay of 750 historical cases. No new LongBench GPU scores are claimed. SCBench has only a synthetic CPU interface check. RULER has no new dataset evaluation.
