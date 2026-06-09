---
title: LLAMA KV NVFP4 FP8 Experiment
aliases:
  - NVFP4 FP8 F32 Reference Experiment
artifact: true
type: experiment-plan
domain: project
status: draft
created: 2026-05-02
updated: 2026-06-09
agent: default
tags:
  - project/kv-cache-quantization
  - experiment/nvfp4
  - tool/llama-cpp
related:
  - "[[KV Cache Quantization]]"
  - "[[SageAttention3 NVFP4 Smooth Reference Spec]]"
source_notes: []
---

# LLAMA KV NVFP4 FP8 Experiment

## 一、给 Leader 的说明：做什么，为什么做

### 背景

当前 llama.cpp 中在 KVCache 使用 `K=NVFP4`、`V=FP8` 时，精度下降比较明显。现有实现里，`Q * K` 走 `NVFP4 x NVFP4`，`V * P` 走 `FP8 x FP8`，并且相关计算路径使用 cuBLASLt。

现在需要先判断精度下降的根因：

- 是 `K=NVFP4`、`V=FP8` 这个算法配置本身精度不足；
- 还是工程实现存在问题，尤其是 cuBLASLt 路径导致了额外误差。

### 要做的事情

增加一条临时 reference path，用环境变量控制：

```text
LLAMA_KV_NVFP4_FP8_F32_REF=1
```

这条 reference path 只在以下条件同时满足时生效：

- `--ctk nvfp4`
- `--ctv fp8_e4m3_e8m0_32`
- `LLAMA_KV_NVFP4_FP8_F32_REF=1`

reference path 保持 KVCache 存储格式不变，仍然是：

- K cache：NVFP4
- V cache：FP8

但计算时不走当前 cuBLASLt 的低精度 matmul，而是做量化模拟后转回 F32，再用 `F32 * F32` 计算：

- `Q * K`：Q 先 round 到 NVFP4，再反量化到 F32；K 从 NVFP4 反量化到 F32；然后做 F32 matmul。
- `V * P`：P 先 round 到 FP8，再反量化到 F32；V 从 FP8 反量化到 F32；然后做 F32 matmul。

### 为什么这么做

这个实验把“算法精度”和“工程实现”拆开：

- 如果 reference path 的 PPL 接近 F16 baseline，而 current path 明显变差，说明 `K=NVFP4, V=FP8` 的量化表达本身可能可以接受，cuBLASLt 实现路径更可疑。
- 如果 reference path 和 current path 一样差，说明即使排除 cuBLASLt 实现影响，`K=NVFP4, V=FP8` 这个算法配置本身也不够精确。

### 第一阶段验收方式

开发验证先用 `llama-perplexity` 跑 WikiText，验证 prefill 路径。

固定条件：

| 项目 | 配置 |
| --- | --- |
| 模型 | `qwen3-8b-nvfp4.gguf` |
| 数据集 | WikiText |
| context size | `512` |
| batch size | `2048` |
| 开发期指标 | `llama-perplexity` PPL |
| baseline | `--ctk f16 --ctv f16` |

判定标准：

- 绝对 PPL 差值 `<= 1`：认为接近，可接受。
- 绝对 PPL 差值 `> 1`：认为有明显问题。

### 预期产出

第一阶段产出三组 PPL：

| 组别 | KVCache | 计算路径 | 目的 |
| --- | --- | --- | --- |
| baseline | `K=F16, V=F16` | 默认路径 | 精度基线 |
| current | `K=NVFP4, V=FP8` | 当前 cuBLASLt 路径 | 复现现有精度下降 |
| reference | `K=NVFP4, V=FP8` | F32 reference path | 隔离 cuBLASLt 实现影响 |

根据三组结果做归因：

| 结果 | 结论 |
| --- | --- |
| `PPL_ref` 接近 `PPL_baseline`，但 `PPL_current` 明显差于 baseline | cuBLASLt 实现路径可疑 |
| `PPL_ref` 接近 `PPL_current`，且二者都明显差于 baseline | `K=NVFP4, V=FP8` 算法精度本身不足 |
| `PPL_ref` 介于 baseline 和 current 之间，且差异都超过 1 | 算法精度和工程实现可能都有贡献，需要继续拆分 |
| current、reference 都接近 baseline | PPL 未复现明显问题，后续转向端到端 benchmark / decode 验证 |

### 后续工作

`llama-perplexity` 主要覆盖 prefill 路径。第一阶段验证完成后，需要用端到端 benchmark 验证 decode 路径，确认同一个开关也能覆盖 decode 阶段的 `Q * K` 和 `V * P` 计算。

---

## 二、给 Agent 的实验细节：具体实现和验证

### 目标

在 llama.cpp 中增加临时 reference path，通过环境变量控制：

```text
LLAMA_KV_NVFP4_FP8_F32_REF=1
```

该路径用于验证 `K=NVFP4, V=FP8` 的 KVCache 精度问题是否来自 cuBLASLt 实现。

### 生效条件

reference path 必须同时满足以下条件才启用：

- 环境变量 `LLAMA_KV_NVFP4_FP8_F32_REF=1`
- K cache type 为 `nvfp4`
- V cache type 为 `fp8_e4m3_e8m0_32`

其他任何 KVCache 配置下，即使设置了环境变量，也必须保持原路径。

### 覆盖范围

同一个开关需要覆盖 prefill 和 decode 两类 attention 路径：

- 第一阶段用 `llama-perplexity` 验证 prefill 路径。
- 后续用端到端 benchmark 验证 decode 路径。

### reference path 计算语义

#### K Q matmul

目标是让 `Q * K` 使用 `F32 * F32` reference 计算，但保留 NVFP4 量化误差。

实现要求：

1. K cache 仍然按照 `nvfp4` 存储。
2. Q 在参与 matmul 前，先量化到 NVFP4。
3. Q 从 NVFP4 反量化到 F32。
4. K 从 NVFP4 反量化到 F32。
5. 使用 F32 matmul 计算 `Q * K`。

只有实际参与 matmul 的两侧数值都是 F32 时，打印：

```text
K Q matmul is F32 * F32
```

#### V P matmul

目标是让 `V * P` 使用 `F32 * F32` reference 计算，但保留 FP8 量化误差。

实现要求：

1. V cache 仍然按照 `fp8_e4m3_e8m0_32` 存储。
2. P 在参与 matmul 前，先量化到 `fp8_e4m3_e8m0_32`。
3. P 从 FP8 反量化到 F32。
4. V 从 FP8 反量化到 F32。
5. 使用 F32 matmul 计算 `V * P`。

只有实际参与 matmul 的两侧数值都是 F32 时，打印：

```text
V P matmul is F32 * F32
```

### 实验命令

下面命令中的模型和 WikiText 路径按实际机器路径替换。

#### A. baseline：F16 KVCache

```bash
./llama-perplexity \
  -m /path/to/qwen3-8b-nvfp4.gguf \
  -f /path/to/wikitext.txt \
  -c 512 \
  -b 2048 \
  --ctk f16 \
  --ctv f16
```

记录：

```text
PPL_baseline = <value>
```

#### B. current：当前 NVFP4 / FP8 cuBLASLt 路径

```bash
./llama-perplexity \
  -m /path/to/qwen3-8b-nvfp4.gguf \
  -f /path/to/wikitext.txt \
  -c 512 \
  -b 2048 \
  --ctk nvfp4 \
  --ctv fp8_e4m3_e8m0_32
```

记录：

```text
PPL_current = <value>
```

要求：

- 不应打印 `K Q matmul is F32 * F32`
- 不应打印 `V P matmul is F32 * F32`

#### C. reference：NVFP4 / FP8 KVCache + F32 reference 计算

```bash
LLAMA_KV_NVFP4_FP8_F32_REF=1 ./llama-perplexity \
  -m /path/to/qwen3-8b-nvfp4.gguf \
  -f /path/to/wikitext.txt \
  -c 512 \
  -b 2048 \
  --ctk nvfp4 \
  --ctv fp8_e4m3_e8m0_32
```

记录：

```text
PPL_ref = <value>
```

要求：

- 必须打印 `K Q matmul is F32 * F32`
- 必须打印 `V P matmul is F32 * F32`

### 结果判定

使用绝对 PPL 差值进行第一轮判断：

```text
delta_ref_baseline = abs(PPL_ref - PPL_baseline)
delta_current_baseline = abs(PPL_current - PPL_baseline)
delta_ref_current = abs(PPL_ref - PPL_current)
```

判定阈值：

```text
delta <= 1: 接近，可接受
delta > 1: 明显差异，需要解释
```

判定规则：

| 条件 | 结论 |
| --- | --- |
| `delta_ref_baseline <= 1` 且 `delta_current_baseline > 1` | cuBLASLt 实现路径可疑 |
| `delta_ref_current <= 1` 且 `delta_ref_baseline > 1` 且 `delta_current_baseline > 1` | `K=NVFP4, V=FP8` 算法精度本身不足 |
| 三个 delta 都超过 1，且 `PPL_ref` 介于 baseline 和 current 之间 | 算法精度和工程实现可能都有贡献 |
| `delta_current_baseline <= 1` 且 `delta_ref_baseline <= 1` | PPL 未复现明显问题，转向 decode / benchmark 验证 |

### 实现检查清单

- [ ] 新增环境变量读取：`LLAMA_KV_NVFP4_FP8_F32_REF=1`
- [ ] 环境变量只在 `ctk=nvfp4 && ctv=fp8_e4m3_e8m0_32` 时生效
- [ ] prefill 路径覆盖 `Q * K` 和 `V * P`
- [ ] decode 路径覆盖 `Q * K` 和 `V * P`
- [ ] `Q * K` reference path 中，Q round 到 NVFP4 后再反量化到 F32
- [ ] `Q * K` reference path 中，K 从 NVFP4 反量化到 F32
- [ ] `V * P` reference path 中，P round 到 FP8 后再反量化到 F32
- [ ] `V * P` reference path 中，V 从 FP8 反量化到 F32
- [ ] F32 reference 计算实际生效时打印 `K Q matmul is F32 * F32`
- [ ] F32 reference 计算实际生效时打印 `V P matmul is F32 * F32`
- [ ] baseline 和 current 实验不打印上述两条 reference 日志
- [ ] 三组实验除 KVCache 类型和环境变量外，其余参数完全一致

### 实验记录模板

| 组别 | ctk | ctv | 环境变量 | PPL | 是否打印 KQ F32 日志 | 是否打印 VP F32 日志 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | `f16` | `f16` | 无 |  | 否 | 否 |  |
| current | `nvfp4` | `fp8_e4m3_e8m0_32` | 无 |  | 否 | 否 |  |
| reference | `nvfp4` | `fp8_e4m3_e8m0_32` | `LLAMA_KV_NVFP4_FP8_F32_REF=1` |  | 是 | 是 |  |

### 最终输出

实验完成后输出：

1. 三组 PPL 原始日志。
2. 三组 PPL 汇总表。
3. 三个 delta：
   - `delta_ref_baseline`
   - `delta_current_baseline`
   - `delta_ref_current`
4. 根据判定规则给出归因结论。
5. 如果 reference 与 current 均显著差于 baseline，继续讨论是否需要拆分 K-only / V-only 实验。
