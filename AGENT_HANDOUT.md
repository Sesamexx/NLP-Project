# TrajKV-SLM · AI 开发交接

在 `NLP_Project/` 根目录工作。先读 [README](README.md) 了解三人的分工与交接顺序，再按任务查看本文件。

## 1. 怎么向队友解释实验结果

汇报时，用一两句话说清楚实际跑了多少数据、哪些环节用了模拟或替代实现、结果能说明什么。只跑了部分样本、跳过了评测步骤，或有些情况还没核实时，直接告诉队友还缺什么。要不要把结果写进报告，由组员根据用途决定。

例如，假设你用真实模型跑了一个小样本，但用的是保留完整 KV 的缓存实现，可以这样说。

> 这次只用 Qwen 跑了 1 篇文档、5 轮问答。可以看看不同选页方法在这几个问题上答得怎么样。程序还保留着整篇文档的 KV，所以这次没测出双层缓存能省多少显存。

几组结果的实验条件相同时，统一说明一次就够了。如果有的回答由模型生成，有的是模拟的，指出各自对应哪一组即可。无需固定标签或逐行重复。

### 从哪里核对

- 看 `run.json` 和 `summary.json` 的 `reporting`。实际篇数和轮数看 `documents`、`turns`，已知限制看 `limitations`。对照实验计划确认覆盖范围，缺少记录时说明不确定的地方。
- 从 `run.json` 的 `schema_version=2` 起，`reporting` 不再包含 `submission` 和 `review`。读取旧记录时也可以忽略这两项。逐轮记录格式不变。
- `status=complete` 表示程序正常结束。`--limit 0` 会遍历当前数据处理程序筛选后的样本。`--selector full` 表示保留单篇文档的全部页。这三个条件都不能单独说明跑完了全部数据。
- `--verify` 用来核对选出的 KV 和首轮全页 logits。测速度时另跑一次，避免校验影响计时。

## 2. 当前实现与模块边界

现有框架支持用固定页码分别验证选择、取页、生成和评分。参考后端完整保留源 KV。双层后端 `two_tier` 实现原精度 CPU 源缓存及 GPU 热页复用。INT4 和异步传输尚未实现，实际性能以测量结果为准。当前真实数据入口是项目改编的 QuAC，不能据此宣称完成 Proposal 的整套基准。

| 模块 | 代码与调用约定 |
|---|---|
| 公共入口 | [run.py](trajkv/run.py) 组织每篇文档和每轮问题。保持 [contracts.py](trajkv/contracts.py) 中的数据结构，复用 [pages.py](trajkv/pages.py) 做预算、页码和证据映射 |
| 数据 · Zhao | 在 [data/registry.py](trajkv/data/registry.py) 注册 `DATASETS[name]`。`Adapter(cfg).episodes()` 产出 `Episode(document, turns, labels)`。文档 ID 唯一，轮号从 1 连续递增，证据用从 0 开始的 token 半开区间 |
| 选页 · Xun | 在 [selection/registry.py](trajkv/selection/registry.py) 注册 `SELECTORS[name]`。构造器接收策略名。每篇调用 `reset(doc, layout)`，每轮 `select(view, budget)` 返回 `Selection(page_ids, page_scores)` |
| 缓存 · Cheng | 在 [cache/registry.py](trajkv/cache/registry.py) 注册无参 `BACKENDS[name]`。`load(source, layout)` 后逐轮 `materialize(page_ids)` 返回 `CacheView`，文档结束时 `close()`。先对照 [reference.py](trajkv/cache/reference.py) |
| 引擎 · Xun | [qwen.py](trajkv/model/qwen.py) 对每篇调用一次 `prefill(doc)`，每轮用 `generate(cache, prompt)` 产生 `Generation`。[mock.py](trajkv/model/mock.py) 只用于检查各模块之间的数据传递 |
| 评测 · Zhao | [metrics.py](trajkv/eval/metrics.py) 的 `evaluate(layout, pages, previous, labels, answer)` 返回命中、召回、新增页数和 F1。[oracle.py](trajkv/eval/oracle.py) 单独处理使用当前标注的诊断 |

各模块只在实际用到时导入模型、分词器或 GPU 依赖。不要复制评测循环。改共享字段、主循环或数据格式前与使用方对齐，不兼容变化须升级日志版本。

### 数据和选页

- `Document` 保存原始 token ID 与逐页文本。`TurnView` 只给当前问题、允许的历史和上轮页码。普通策略不能看到当轮答案、证据或未来问题。文档切换时清空状态。
- `N` 为文档 token 数，`B` 为页大小，页数 `M = ceil(N/B)`，保留 `K = floor(budget*M)` 页。页码从 0 开始，升序、无重复、严格满足预算。末页按实际长度取。各层各头共用同一组页。分数按文档顺序存，同分优先小页码。
- [滑窗](trajkv/selection/window.py) 的 `sliding_window` 只取最后 K 页。`sink_window` 取首页和最后 K−1 页。窗口边界固定在文档末尾，历史另行输入。除纯滑窗外，首尾页计入预算。`full` 保留全部页。
- [基础策略](trajkv/selection/basic.py) 中，`current` 按当轮问题做词项匹配，`frozen` 复用首问页。`ema` 首轮用当前得分，后续用 40% 当前归一化得分和 60% 历史累计得分。`local` 与 `local_ema` 在相应得分上向前 2 页、向后 8 页扩展，按距离衰减。
- 新数据集只有在使用配置指定的 Qwen 分词器且保留原始文档 token ID 序列时，才可声明 `uses_qwen_tokens = True`。不要把整篇文档解码后重新分词。`tiny` 的位置编号不能喂给真实模型。

### 取页和生成

设指令前缀长 `P`。保留前缀 `[0,P)`，每层 K 和 V 沿维度 2 按原顺序取出 `P + 文档位置`。可写缓存的物理长度为 `P + 选中 token 数`，下一 token 的绝对位置仍为 `P + N`。不要用压缩长度重设 RoPE 位置。

每轮在独立副本上追加提示与答案，不污染源。测试非连续页、残缺末页和 A → B → A 恢复。测双层缓存前确认主循环和后端均不持有多余的 GPU 全量副本。记录实际主机到显卡传输字节，未测填 `null`。逻辑换页数不能代替该读数。

`two_tier` 加载时将源 KV 转至 CPU 并替换 `PrefillResult.source`，保留原始精度；从首轮起按需把前缀和新页同步复制到 GPU。热页在连续轮次间复用，淘汰时直接释放 GPU 副本。独立拼接的生成缓存会额外占用显存。CPU 和模拟模式可检查取页，但没有 GPU 传输读数。

## 3. 运行命令与依赖

从仓库根目录用 Python 3.11+ 执行。单入口为 `python -m trajkv.run`，参数覆盖 JSON 默认值。所有相对路径以工作目录为准，每次使用新的 `--out` 目录。

### 不加载模型，检查各模块能否配合

以下均为合成样例。只用标准库。Xun 可单独选页，Cheng 可直接回放随包固定页码，Zhao 可直接用模拟回答检查评分。无需等待其他人的实现。

```sh
python -S -m unittest discover -s tests -v
python -S -m trajkv.run --mode selection --out runs/tiny
python -S -m trajkv.run --mode replay --trace fixtures/trace.jsonl --out runs/backend
python -S -m trajkv.run --mode replay --trace runs/tiny/turns.jsonl --out runs/replayed
python -S -m trajkv.run --mode generate --mock --history-mode generated --out runs/demo
```

[smoke.json](configs/smoke.json) 默认使用 [tiny.jsonl](fixtures/tiny.jsonl)，每页 4 词、预算 12.5%、策略 EMA。核对 [expected.json](fixtures/expected.json) 与 [trace.jsonl](fixtures/trace.jsonl)。两者是合成测试输入，不能当作实验结果。

| 模式 | 实际执行内容 | 可以检查什么 |
|---|---|---|
| `selection` | 只选页，不加载语言模型或取 KV | 页码、证据覆盖、逻辑新增页数 |
| `replay` | 按记录页码取带位置标签的模拟 KV，跳过选页与生成 | 逐层顺序、位置、长度、跨轮隔离 |
| `generate --mock` | 使用模拟 KV，从取回的页中选词项最匹配的一页作答，无匹配时返回 `unknown` | 仅验证回答、历史及评分传递。限 CPU，不加 `--verify`。计时、模型 token 数与传输量为空 |
| `replay --real` | 真实预填充和逐层 KV 校验，不解码 | 在同一份轨迹上验证取页，不能评价回答质量 |
| `generate` | 真实模型预填充、逐轮选页取页、贪心解码 | 比较相同问题下的回答和 F1 |

### 用 QuAC 样本测试选页

[quac.json](configs/quac.json) 默认只取 1 篇文档。适配器对每个标题选一段前 5 问都可回答、证据可对齐的对话，加入异主题干扰文本。默认种子 107，文档长 8,192 个 token，每页 64 个 token，选 16 页。这里使用真实问答改编的数据和真实分词器，没有模型推理。

```sh
python -m pip install -e ".[data]"
python scripts/fetch.py
python -m trajkv.run --config configs/quac.json --selector sliding_window --out runs/window
python -m trajkv.run --config configs/quac.json --selector current --out runs/current
python -m trajkv.run --config configs/quac.json --selector ema --out runs/ema
```

依赖见 [pyproject.toml](pyproject.toml)。[fetch.py](scripts/fetch.py) 按 [SHA256SUMS](SHA256SUMS) 校验数据、配置和分词器。默认用 `raw/val.json` 和 `model/`。资源放上级目录时使用 `--root ..` 下载，并给主入口传 `--input ../raw/val.json --model ../model`。自备权重须独立核验。

### 用真实模型在少量样本上试跑

先用 1 篇文档试跑，按需增加到 10 篇。两种规模都只用于检查流程。用真实 KV 回放时，需要上一步记录的 EMA 页码。让模型生成回答时，程序会自行选页，无需先回放。参考后端仍保留整个源 KV。

```sh
python -m pip install -e ".[model]"
python scripts/fetch.py --weights
python -m trajkv.run --config configs/quac.json --mode replay --real --trace runs/ema/turns.jsonl --out runs/kv
python -m trajkv.run --config configs/quac.json --mode generate --selector ema --verify --max-new-tokens 12 --out runs/qa
python -m trajkv.run --config configs/quac.json --mode generate --selector current --max-new-tokens 12 --out runs/qa-current
python -m trajkv.run --config configs/quac.json --mode generate --selector full --max-new-tokens 12 --out runs/full
```

- **模型**　Qwen3-1.7B，BF16、SDPA，默认 CPU、8 线程。具备兼容环境时加 `--device cuda`。文档按 1,024 token 分块预填充。配置默认生成上限 24，示例缩至 12，仅供调试。正式比较需锁定模板和上限并检查截断。
- **回放**　切换后端用 `--backend`。保持数据、种子、页大小、文档长度、`--limit` 与源运行一致。首行决定策略、预算、标题和历史设置。回放不重建答案，只复现页码。核对来源运行和轨迹哈希，保留原始文件。
- **输入条件**　`--title-visible` 控制选页器能否额外看见主题，原文仍有小节标题，模型提示始终含主题。`reference` 使用以往参考回答。`--history-mode generated` 使用本策略已生成的回答。两类历史与两种标题设置分开比较。

### 双层缓存正确性与性能对比

使用相同数据、模型、预算和页码轨迹，先在单篇文档上校验，随后在 10 篇文档上做开发阶段的性能对比。

```sh
python -S -m trajkv.run --mode replay --backend two_tier --trace fixtures/trace.jsonl --out runs/tier-smoke
python -m trajkv.run --config configs/quac.json --out runs/trace-one
python -m trajkv.run --config configs/quac.json --mode replay --real --device cuda --backend two_tier --trace runs/trace-one/turns.jsonl --out runs/tier-check
python -m trajkv.run --config configs/quac.json --mode generate --device cuda --backend two_tier --verify --out runs/tier-logits
python -m trajkv.run --config configs/quac.json --limit 10 --out runs/trace-ten
for backend in reference two_tier; do
  python -m trajkv.run --config configs/quac.json --limit 10 --mode replay --real --device cuda --backend "$backend" --benchmark --trace runs/trace-ten/turns.jsonl --out "runs/replay-$backend"
  python -m trajkv.run --config configs/quac.json --limit 10 --mode generate --device cuda --backend "$backend" --benchmark --out "runs/generate-$backend"
done
```

`--benchmark` 在同一进程内用首篇文档的首轮预热一次，释放预热缓存后重新开始记录。该选项只用于真实 CUDA 回放或生成，跳过逐轮 KV 校验，不能与 `--verify` 同用。默认真实回放仍逐轮校验 KV。生成对比使用相同的参考历史，同时核对生成运行的页码和选择轨迹一致。

- `h2d_bytes` 统计每轮实际复制的 KV 张量字节数，包含首次加载的前缀和新页，重复热页为零。Reference 的 KV 取页在 GPU 内完成，因此为零。该指标不包含索引、提示词、初始 GPU 到 CPU 的全量转移或传输协议开销。
- 性能运行额外写出 `cache_stats.jsonl`，按 `run_id/doc_id/turn_id` 与逐轮记录关联。首轮有文档级 `baseline_cuda_bytes`、`prefill_peak_cuda_bytes`、`load_ms`、`load_peak_cuda_bytes`、`loaded_cuda_bytes`。每轮记录取页峰值 `gather_peak_cuda_bytes`、取页完成时 `materialized_cuda_bytes`、取页及生成峰值 `turn_peak_cuda_bytes` 和释放生成副本后的 `resident_cuda_bytes`。
- 显存读数为 PyTorch CUDA allocator 的实际已分配张量内存（含模型），以每篇的 baseline 为基准可计算额外显存。缓存池预留、驱动及其他进程占用不计入。预填充峰值单独比较，因为双层缓存是在预填充后才转至 CPU。

## 4. 评分、诊断与验收

- `run.json` 保存运行 ID、版本、有效配置、输入哈希、设备、依赖及运行范围。`turns.jsonl` 每轮一行，保留 `run_id`、`doc_id`、`turn_id`、`fingerprint`、页码和指标。跨方法按文档和轮次配对。指纹不含标注，另核对输入哈希。分享逐轮记录时附上运行清单和汇总，方便队友核对实验条件。
- `summary.json` 的 `all` 含首问，`followups` 只含第 2 轮起的问题，不能自动区分换题和回访。均值跳过 `null`，`*_n` 记录有效轮数。配对区间按文档重采样，保留同一文档的全部轮次。
- `hit` 要求覆盖全部标注证据页，`recall` 为已覆盖的比例，`new_pages` 是本轮相对于上一轮新增的页数，首轮为空。答案 F1 取各参考回答中最高的标准化词级 F1。无参考或未预测记 `null`，有参考但生成空串记 0。
- **标注干预只做诊断。** 固定相同历史和页预算。从 Current 出发，`oracle` 强制补全证据，`sham` 换出同一批页但从原集合之外补入等量非证据页，`drop_gold` 排除全部证据。缺标注或约束不可行时停止。优先在 Current 漏页轮次配对比较 Oracle 与 Sham，在命中轮次比较 Current 与 DropGold。Oracle 只保证可行时的证据覆盖，不能保证答案 F1 上界。
- **正确性与性能分开测。** `--verify` 对每轮选中 KV 逐层核对，并在每篇首问对比全页与源缓存的下一 token logits。严格检查失败需记录设备、精度和最大误差，不能自行放宽。独立测速时先预热，再关闭 `--verify`。`ttft_ms` 是选页、取页和首步解码耗时之和，不含加载、预填充、索引建立或校验。另记预填充开销、常驻和峰值显存。
- **交接前**　运行第 3 节的离线检查。每个新增模块补针对性测试。改动模型推理代码后，再用真实模型连续回答 5 个问题，核对同一配置下的页码、位置和 logits。真实资源不可用时报告未测项，绝不能用模拟通过代替。

## 5. 代码与仓库边界

按 [AGENTS.md](AGENTS.md) 执行。人类决定 Git 命名、提交、推送和发布。没有新的明确授权，不暂存、不提交、不建分支或远端、不修改身份、不发布、不启动付费 GPU。代码、路径、配置、测试输入和 JSON 输出用英文 ASCII。沟通文档可用中文。模型、原始数据、密钥、机器路径和本地运行目录不得混入分发包。
