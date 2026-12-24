# TrajKV 外部数据集测评交接

## 交接目标

请在已有方法上验证跨数据集泛化。当前 CoQA、DoQA、MultiDoc2Dial 和 QuAC 评测协议不变。先用 LongBench 复核历史口径，再测原 50 题以外的样本或其他英文问答子集。若重点研究多轮历史，请加做 SCBench。组内只需要一个外部评测补充表，不需要改主表。

| 优先级 | 工作 | 要回答的问题 |
|---|---|---|
| 1 | LongBench 的 HotpotQA、2WikiMQA、Qasper 各 50 题校准 | 同样本、同页号、同评分下能否复现旧结果 |
| 2 | 同一版本各任务后续 50 题，或新的英文 QA 子集 | Local 和 Wide 相对 Current 的收益能否迁移 |
| 3 | SCBench 的 scbench_qa_eng，先试 2 段再扩至 50 段 | 多轮 Reuse、Keep auto 和三个新排序方法能否改善追问 |
| 可选 | RULER | 输出值召回率如何，独立列出 |

LongBench 这里每题只有一个回合，所有轨迹都会重置。Reuse、Keep auto 和三种重排方法首问都退化到同一套局部选页。单轮用 Current、Local、Wide、末尾滑窗和 Full 足够。单轮结论不能用来说明换题恢复、历史回答的影响或轮间传输节约。

## 开始前

从项目根目录运行。使用 Python 3.11 或 3.12。入口优先加载本目录下的 runtime/trajkv 冻结版本，复用 trajkv.run。不会改变仓库顶层代码，也不需要合并其他开发分支。源码摘要为 176ab0ec18851246714f7e6534f52248839fdf7944a8816f5e192d4755bd9480。

```bash
export PYTHONPATH="$PWD"
E="$PWD/experiments/external_eval"
DATA="$PWD/raw/evidence"
python "$E/external.py" --input "$DATA/hotpotqa.jsonl"
```

默认只打印计划，无需 GPU 或模型。CPU 选页需要 tokenizers 0.22.2 和本地 model/tokenizer.json。真实生成使用 Qwen3-1.7B，revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e，PyTorch 2.8.0 + CUDA 12.8、Transformers 4.56.2、BF16、SDPA。可以用 --model 指向本地模型目录。脚本不下载数据或模型。

每个任务使用独立的 UTF-8 JSONL。LongBench 每行包含 context、input、answers，文件名就是任务名。仅在本机保留原文。请沿用 Zhao 的同版本输入并检查 inputs.sha256。不同的 JSON 序列化会导致文件哈希不同，先核查样本顺序和内容，无法确认一致就单独标注新切片。

## 1. 对齐已完成的历史 GPU 实验

以下命令只做 CPU 选页。输出根目录每次独立创建。若使用不同机器，确保路径存在且模型 tokenizer 相同。

```bash
set -eu
R=$(mktemp -d)
for task in hotpotqa 2wikimqa qasper
do
  python "$E/external.py" --input "$DATA/$task.jsonl" --legacy50 --mode selection --out "$R/$task"
  python "$E/baseline_check.py" "$R/$task"
done
```

--legacy50 只接受原 50 条、skip=0 的指定文件。baseline_check.py 按顺序校验文档、轮次、输入指纹和有序页号。三个任务、五种方法应有 15 行 50 aligned。若 CPU 通过，已有 750 条真实生成记录的汇总可直接作为历史参照，无需为验证入口重复生成。

| 项目 QA F1，百分制 | Current | Local | Wide | Sliding | Full |
|---|---:|---:|---:|---:|---:|
| HotpotQA | 32.43 | 36.38 | 36.37 | 15.21 | 31.49 |
| 2WikiMQA | 24.69 | 18.87 | 19.70 | 17.69 | 19.14 |
| Qasper | 23.70 | 20.85 | 20.79 | 13.07 | 29.47 |

表格来自 night491 的历史 GPU 记录，archive.csv 只包含分数、摘要与配置标识。本次在交付版运行了 750 条 CPU 选页并全部对齐。未新增 LongBench GPU 分数。不要混入早期 426 组实验。

## 2. 在不同样本上评测已有方法

完整文件需至少 100 条，且前 50 题已确认与历史切片一致。若只有旧 50 题文件，不能用它直接跳过 50 题。新任务可从 --skip 0 开始。正式运行前先用相同参数配合 --mode selection 校验行数。下列 generate 命令才启动真实 GPU。

```bash
FULL="$PWD/raw/longbench"
R=$(mktemp -d)
python "$E/external.py" --input "$FULL/hotpotqa.jsonl" --skip 50 --limit 50 --mode selection --out "$R/check"
python "$E/external.py" --input "$FULL/hotpotqa.jsonl" --skip 50 --limit 50 --mode generate --out "$R/hotpotqa"
```

将文件名替换为 2wikimqa.jsonl、qasper.jsonl 或新增任务名。LongBench 用文档长度上限 32,768 token，超长取首尾各半。每页 64 token，按截断后实际页数向下取 12.5%，不同长度的文档保留页数可变。序列过短无法覆盖首尾固定页时停止，报告问题，不能逐方法删题。Local 前 2 后 8，Wide 前 1 后 12，衰减均为 0.8。Sliding 只固定末页。四个预算方法使用 two_tier，Full 使用全部页和 reference 后端。Full 的资源预算不同。每题最多生成 64 token，种子 107。

## 3. 进一步做多轮验证

SCBench 文件名用 scbench_qa_eng.jsonl，每行 context 或 input 提供背景，multi_turns 是含 input 和 answer 的数组。最多取前五问。先运行 CPU，确认至少存在一个追问，且 Reuse 与三种排序逐题换页数相等。多轮统一用 Packed，Keep auto 是可改变传输量的额外对照。

```bash
SC="$PWD/raw/scbench/scbench_qa_eng.jsonl"
R=$(mktemp -d)
python "$E/external.py" --dataset scbench --input "$SC" --limit 2 --mode selection --out "$R/check"
python "$E/external.py" --dataset scbench --input "$SC" --limit 2 --mode generate --out "$R/ref"
python "$E/external.py" --dataset scbench --input "$SC" --limit 2 --mode generate --history generated --out "$R/gen"
```

先核对两段，扩量时另开输出目录。SCBench 目前只用合成样例做过 CPU 接口检查，未跑真实数据。RULER 通过 --dataset ruler 使用包含 context、question、outputs 的 JSONL，单独报告 answer_recall。两个适配器都采用项目评分，不等同官方榜单。

## 回传什么

1. 每组交回 scores.csv、protocol.json 和一段观察。写清数据版本、行范围、任务名、历史模式、硬件、样本数、失败及截断情况。status 应为 complete。保留每个方法目录中的原始 run.json、turns.jsonl 和 cache_stats.jsonl 供本机复核，原文与回答不要放入 Git。
2. scores.csv 的 task_score_100 是项目任务分乘 100。qa_f1 在完整答案和第一行两种候选中，对所有参考取最大归一化词 F1。单轮只看 all，多轮把 followups 与 all 分开，优先看 followups。CPU 选页时分数和真实传输留空。没有证据标注时不能报页命中率。当前适配器的截断计数会包含跳过的前缀，skip 非零时另核所选行。
3. 各方法的样本指纹、行数、输入哈希和范围必须一致。记录每个数据集的单独结果，不要将不同指标、历史、切片或预算混合平均。若 Full 显存不足，记录失败和可运行范围，另建所有方法都能完成的等样本对照。
