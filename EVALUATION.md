# 数据初始化与评测

[服务器上已有的 426 条基线结果](reports/baselines/README.md)包含三款模型的两轮实验。下文介绍使用团队的统一入口进行新评测的方法。

## 准备输入

从仓库根目录执行。只检查数据和选页时，安装数据依赖并获取 QuAC 与 Qwen3-1.7B 分词器即可。

```sh
python -m pip install -e ".[data]"
python scripts/fetch.py
python -m trajkv.run --config configs/quac.json --mode selection --out runs/quac-pages
```

其他数据集使用本地 JSONL，每行一篇文档。下面假设数据集目录与仓库在同一层。可以修改路径，或用 `--model` 指定包含 tokenizer.json 的目录。每次运行请指定新的输出目录。

| 数据集 | 读取规则 | 答案指标 |
| --- | --- | --- |
| QuAC | 原有适配器按种子选可对齐的前五问，加入干扰文本 | 多参考词级 F1 |
| LongBench | hotpotqa、2wikimqa、qasper 的 context、input、answers | 完整回答与首行分别计算多参考 F1，取最高值 |
| SCBench | 按文件名选择任务。每行取 context，缺失时取 input，顺序处理 multi_turns 的前五轮 | scbench_qa_eng 同 LongBench，scbench_kv 检查目标值，scbench_mf 匹配完整数字，scbench_vt 计算目标召回率 |
| RULER | 需要 context 和 outputs。使用 question 或从 input 分离出正文后的提问。支持项目的 niah_single_1、niah_multikey_1、niah_multiquery、vt、qa_2 文件 | 回答中出现的目标字符串占比，忽略大小写 |

## 用同一个入口生成回答

安装模型依赖并准备权重。已有本地权重可以直接指定模型目录。以下命令默认用 EMA、每页 64 个 token、预算 12.5%，每个文件先取一篇。切换方法时替换 `--selector`，保持其余参数和数据文件一致。

```sh
python -m pip install -e ".[model]"
python scripts/fetch.py --weights
data=../datasets
evaluate_one() {
    python -m trajkv.run --config configs/quac.json --mode generate --device cuda \
        --selector ema --history-mode generated --limit 1 --length 8192 \
        --dataset "$1" --input "$2" --out "runs/$1-ema"
}
evaluate_one quac raw/val.json
evaluate_one longbench "$data/LongBench/data/2wikimqa.jsonl"
evaluate_one scbench "$data/SCBench/data/scbench_qa_eng.jsonl"
evaluate_one ruler "$data/RULER/data_100_samples/data/ruler/niah_single_1/validation_4096.jsonl"
```

三个新增适配器按文件顺序读取。`--length` 限制正文 token 数，超长时保留首尾，可能丢失答案证据。Qwen 的提示、对话历史和输出还需要额外空间。正式比较前请检查 `reporting.truncated_documents`，特别是 SCBench 和 16K、32K 的 RULER 文件。短文若无法满足固定页预算，可用 `--selector full` 检查输入，正式对比时统一调整页大小或预算。

## 看哪些字段

- `run.json` 保存配置、输入哈希与实际篇数和轮数。`turns.jsonl` 保存每轮回答、页码和得分。`summary.json` 的 `all` 包含全部轮次，`followups` 从第二轮开始。有效样本数见 `*_n`。
- QuAC 沿用 `f1`。三个新增适配器在逐轮结果中写入 `task_metric` 和 `task_score`，汇总看 `reporting.task_metric` 与 `all.task_score`。分数范围为 0 到 1。只有问答 F1 任务填充 `f1`。选页和回放不产生答案分数。
- F1 忽略大小写、英文标点和冠词，按重复词次数取交集。新增数据没有证据页标注，`hit` 与 `recall` 留空，不能用 oracle 诊断。答案召回率单独记录为 `answer_recall` 对应的任务分数。
- 本入口使用项目的问答模板和 KV 处理方式。历史基线表按 0 到 100 计分，模板、截断、历史和缓存处理不同。旧脚本的数字子串匹配可能让 142 命中 42，新版要求完整数字。请分开报告两套结果。

## 验证范围

`python -S -m unittest discover -s tests -v` 无需模型或网络。另用真实分词器对 QuAC 和三个新增基准共 17 个输入文件各抽一篇，以模拟 KV 和模拟回答检查了 37 轮。上面四个示例另用 Qwen3-1.7B 在 GPU 上各跑一篇，共 12 轮，SCBench 正文发生截断。参考后端保留完整源 KV。这些检查验证读取、生成和计分流程，不能用来比较模型优劣或推断双层缓存性能。
