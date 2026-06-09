---
title: SageAttention3 NVFP4 Smooth Reference Spec
aliases:
  - NVFP4 Smooth Reference Specification
artifact: true
type: technical-specification
domain: project
status: draft
created: 2026-05-06
updated: 2026-06-09
agent: default
tags:
  - project/kv-cache-quantization
  - method/sageattention3
  - experiment/nvfp4
related:
  - "[[KV Cache Quantization]]"
  - "[[LLAMA KV NVFP4 FP8 Experiment]]"
source_notes: []
---

# SageAttention3 NVFP4 Smooth Reference Spec

## 一、和同事讨论对齐：论文核对后的修正版

本文档根据 SageAttention3 论文重新校准实验逻辑。论文地址：

https://arxiv.org/pdf/2505.11594

### 先给结论

原文档里的核心假设“KVCache 写入时保存原始 K/V 的 NVFP4，计算时再临时反量化并 smooth K”不等价于 SageAttention3。

根据论文 Algorithm 1，K smoothing 发生在 K 被 FP4 quantize 之前；如果先把原始 K 存成 NVFP4，再在计算时反量化后 smooth，原始 K 的 FP4 量化误差已经发生，smooth 无法恢复被 raw-K quantization 丢掉的信息。

因此，实验要拆成两类：

| 实验类型 | 目的 | K cache 写入语义 |
| --- | --- | --- |
| paper-faithful | 复现 SageAttention3 的算法语义 | K 先 smooth，再按 NVFP4 存储 |
| diagnostic / ablation | 诊断 raw NVFP4 cache 上后处理是否有帮助 | K 原始值先按 NVFP4 存储，计算时再反量化和 smooth |

这两类实验回答的问题不同，不能混在一起解释。

### 论文里的 NVFP4 量化是什么

论文把 FP4 microscaling quantization 记作 `phi(X)`：

```text
s_ij = max(abs(X_ij)) / 6
Xhat_ij = round_fp4(X_ij / s_ij)
X'_ij = s_ij * Xhat_ij
```

其中每个 `X_ij` 是 `1 x n` 的 microscaling block。

论文比较了两种 FP4：

| 类型 | FP4 数值格式 | block size | scale 格式 |
| --- | --- | --- | --- |
| NVFP4 | E2M1 | `1 x 16` | FP8 E4M3 |
| MXFP4 | E2M1 | `1 x 32` | E8M0 |

论文选择 NVFP4，因为实验中 NVFP4 在 attention quantization 上比 MXFP4 精度更好。

### smooth 到底发生在哪里

论文里的 smooth 分两部分：

| 对象 | 发生位置 | 论文语义 |
| --- | --- | --- |
| K smoothing | K 被切块和量化之前 | `K = K - mean(K)` |
| Q smoothing | 每个 Q tile 参与 QK matmul 前 | `q_bar = mean(Q_i)`，然后 quantize `Q_i - q_bar` |

关键点：

- K smoothing 是量化前的 preprocessing。
- Q smoothing 是每个 Q block 计算前的处理。
- 如果 K 已经以原始值量化成 NVFP4，再反量化后 smooth，只是在“带 raw-K FP4 误差的 K”上做后处理，不是论文算法。

### 如果 K 存入时不 smooth，会不会丢信息

会丢一部分对 paper-faithful 路径有用的信息。

原因是 FP4 microscaling 的 scale 来自每个 `1 x 16` block 的 `max(abs(X))`。smooth 的价值之一是改变待量化张量的分布，降低 outlier 对 block scale 的影响。若先对原始 K 做 NVFP4 量化，scale 已经由原始 K 的 block max 决定，小值的有效分辨率已经损失；之后再反量化并 center，不能恢复这些量化误差。

所以：

- 如果目标是验证 SageAttention3 算法，应当在 K 写入 NVFP4 cache 前 smooth。
- 如果目标是验证“已有 raw NVFP4 KVCache 能否靠计算阶段补救”，可以保留原始 K 写入，但结论只能解释为 diagnostic ablation。

### VP 用 FP4 还是 F32

论文的真实加速路径使用 FP4MM：

```text
O = FP4MM(P_hat, s_P, V_hat, s_V)
```

对于 P，论文不是直接用普通 NVFP4 quantization，而是提出 two-level quantization：

```text
s_P1 = rowmax(P_tilde) / (448 * 6)
P_2 = P_tilde / s_P1
s_P2, P_hat_2 = phi(P_2)
O = FP4MM(P_hat_2, s_P2, V_hat, s_V) * s_P1
```

数据类型语义：

| 变量 | 类型 |
| --- | --- |
| `P_tilde`, `P_2`, `s_P1` | FP32 |
| `P_hat_2`, `V_hat` | FP4 / NVFP4 |
| `s_P2`, `s_V` | FP8 E4M3 |
| VP matmul | FP4MM，硬件 accumulator 可按实现理解为 FP32 累加路径 |

如果我们做 F32 reference path，正确做法不是跳过 P 的 two-level quantization，而是先按论文的 two-level P quantization 产生 `P_hat_2, s_P2, s_P1`，再反量化为 F32，与反量化后的 V 做 F32 matmul：

```text
P_2_deq = dequantize_nvfp4(P_hat_2, s_P2)
V_deq = dequantize_nvfp4(V_hat, s_V)
O_ref = matmul(P_2_deq, V_deq) * s_P1
```

这样 F32 reference 只替换 matmul 执行精度，不改变论文定义的 P/V 量化误差。

### 建议后的实验分组

| 组别 | KVCache / attention 语义 | 目的 |
| --- | --- | --- |
| baseline | `K=F16, V=F16` | PPL 精度基线 |
| raw-nvfp4-control | 原始 K/V 直接存 NVFP4，默认计算 | 测 raw NVFP4 KVCache 损失 |
| raw-nvfp4-post-smooth | 原始 K/V 存 NVFP4，计算时反量化后 smooth | 只作为补救型 ablation |
| paper-faithful-nvfp4 | K 写入前 smooth 后存 NVFP4；V 原始值存 NVFP4；P 用 two-level NVFP4 | 验证 SageAttention3 语义能否接近 baseline |
| paper-faithful-f32-ref | 与 paper-faithful 相同量化语义，但 QK/VP matmul 用反量化 F32 reference | 隔离 matmul 实现误差 |

第一阶段建议至少跑：

1. baseline
2. raw-nvfp4-control
3. paper-faithful-f32-ref

如果 paper-faithful-f32-ref 明显优于 raw-nvfp4-control，说明“量化前 smooth + two-level P quantization”的算法语义有价值。随后再实现真正 FP4MM 路径评估性能。

### 当前确定性发现

| 编号 | 发现 | 对实验设计的影响 |
| --- | --- | --- |
| F1 | 论文里的 NVFP4 是 E2M1 value + FP8 E4M3 scale，block size 是 `1 x 16` | Q/K/V/P 的 fake quant helper 不能只写成“FP4”，必须明确 scale 类型和 block granularity |
| F2 | K smoothing 在 K quantize 之前发生 | paper-faithful 实验里，K cache 如果是 NVFP4，理论上应存 smoothed K，而不是 raw K |
| F3 | Q smoothing 按 query tile 做，示例实现中是每 128 个 query token 一组，每个 channel 一个 mean | Q 的 mean 和补偿项必须跟 query tile 对齐，不能简单用全序列 Q mean 替代 |
| F4 | K smoothing 是沿 seq dim 做 per-channel mean，即每个 head_dim channel 跨 token 求均值后再减掉 | 这不是每个 token 内部做 channel 平均；实现时要避免维度搞反 |
| F5 | 若 raw K 先被 NVFP4 quantize，再 read 后 smooth，无法恢复 raw-K quantization 已丢失的信息 | raw-post-smooth 只能作为 diagnostic ablation，不能解释为 SageAttention3 等价复现 |
| F6 | P 的量化不是 direct NVFP4，而是 two-level quantization | VP 实验必须区分 direct P quant 和 paper-faithful two-level P quant |
| F7 | P 的 `s_P1` 是 per row 的 first-level scale；P 内部仍有 NVFP4 block scale `s_P2` | 文档和代码里要避免把 `s_P1` 与 NVFP4 block scale 混淆 |
| F8 | V 没有论文定义的 per-row first-level scale，只做普通 NVFP4 microscaling | V 的 scale 是 NVFP4 block scale，不应套用 P 的 two-level 外层 scale |
| F9 | VP 的论文加速路径是 FP4MM；F32 reference 只能用于隔离 matmul 实现误差 | F32 reference 不能跳过 P/V 的量化语义，只能把量化后的值反量化再做 F32 matmul |
| F10 | decode 场景下，如果 K mean 定义为全上下文 mean，每 append 一个新 token，历史 K 的正确 centered 值都会变化 | prefill PPL 和 decode 需要拆开验证；不能直接宣称同一 KVCache 策略无代价覆盖 decode |

### 论文和 Python 模拟代码的 Q/K/V/P 处理 Summary

这里的“论文”指 SageAttention3 Algorithm 1 和 Section 2.1/2.2；“代码”指 `/Users/zhaoanka/Downloads/sage3_a100_sim.py` 的 `sageattn3_a100_sim()` 主路径。

#### 先区分三类 scale

| 名称 | 来源 | 粒度 | 用途 |
| --- | --- | --- | --- |
| NVFP4 block scale | 论文和代码都有 | 每个 `1 x 16` block 一个 | `scale = max(abs(block)) / 6`，scale 量化到 FP8 E4M3 |
| P first-level scale `s_P1` | 论文和代码都有 | P 的每一行一个，即 per query row | two-level P quantization，把 P 放大到更好利用 FP8 E4M3 scale 范围 |
| simulation global scale | Python 代码额外加入 | 对传入 `fake_quant_nvfp4_e2m1(x)` 的整个 tensor 一个 | 先把 tensor 缩放到 `448 * 6` 范围附近，再做 block NVFP4；论文公式里没有把 Q/K/V 写成这种全 tensor global scale |

Python 代码里的 NVFP4 fake quant 实际顺序是：

```text
global_scale = max(abs(x)) / (448 * 6)
x_scaled = x / global_scale
block_scale = max(abs(block(x_scaled))) / 6
block_scale = quantize_fp8_e4m3(block_scale)
x_deq = round_fp4_e2m1(x_scaled / block_scale) * block_scale * global_scale
```

所以代码讨论 global scale 时，要明确它是 simulation helper 里的全 tensor scale，不等同于 P 的 per-row `s_P1`。

#### Q 的处理

| 项目 | 论文 | Python 模拟代码 |
| --- | --- | --- |
| smooth | 每个 Q tile 计算 `q_bar = mean(Q_i)`，量化 `Q_i - q_bar` | 默认 `per_block_mean=True`，每 128 个 query token 一个 block；每个 channel 跨这 128 个 token 求 mean，然后减掉 |
| quant group dim | Q 的 head_dim 方向，NVFP4 `1 x 16` | `fake_quant_nvfp4_e2m1(q_centered, group_dim=-1)`，即沿 head_dim 每 16 个元素一组 |
| global scale | 论文没有显式 Q global scale | 代码 helper 对整个 `q_centered` tensor 计算一个 `global_scale=max(abs(q_centered))/(448*6)` |
| matmul | Q_centered 量化后参与 QK，另有 Q mean 补偿项 | `q_fp4 @ k_fp4.T + q_mean @ k_centered.T` |

#### K 的处理

| 项目 | 论文 | Python 模拟代码 |
| --- | --- | --- |
| smooth | `K = K - mean(K)`，发生在 K quantize 之前 | `k_centered = k - mean(k, dim=-2, keepdim=True)`，也是先 smooth 再 fake quant |
| mean 维度 | seq/token 维度；每个 channel 一个 mean | `dim=-2`，即 seq dim；不是每个 token 内部对 channel 求 mean |
| quant group dim | K 的 head_dim 方向，NVFP4 `1 x 16` | `fake_quant_nvfp4_e2m1(k_centered, group_dim=-1)`，即沿 head_dim 每 16 个元素一组 |
| global scale | 论文没有显式 K global scale | 代码 helper 对整个 `k_centered` tensor 计算一个 simulation global scale |
| cache 语义影响 | 若严格 paper-faithful，K cache 应存 smoothed K 的 NVFP4 表示 | 代码不是 KVCache append 实现；它对传入的完整 K 先 smooth 再 fake quant |

#### V 的处理

| 项目 | 论文 | Python 模拟代码 |
| --- | --- | --- |
| smooth | 不做 V smoothing | 不做 V smoothing |
| quant group dim | V 使用 NVFP4 microscaling，论文实现还会考虑 VP 的布局约束 | `v_padded = pad(v, dim=-2, multiple=128)` 后 `fake_quant_nvfp4_e2m1(v_padded, group_dim=-2)` |
| 代码中的分组方向 | 论文描述为 FP4 attention 的 V block；硬件实现里 V 需要适配第二个 GEMM 布局 | 代码沿 seq/token 维度分组，每个 head_dim channel 上跨 16 个 token 共用 block scale |
| global scale | 论文没有给 V 加 P 那样的 first-level scale | 代码 helper 对整个 `v_padded` tensor 计算一个 simulation global scale |
| VP matmul | `FP4MM(P_hat, s_P, V_hat, s_V)` | 反量化后的 `probs.float() @ v_fp4.float()`，即 F32 matmul simulation |

#### P 的处理

| 项目 | 论文 | Python 模拟代码 |
| --- | --- | --- |
| P 来源 | online softmax 后的 `P_tilde` | `_softmax_with_optional_mask(scores, ...)` |
| quantization | two-level NVFP4，不是 direct NVFP4 | 默认 `NVFP4_SAGE3_SIM_P_QUANT_FORMAT=nvfp4_twolevel` |
| first-level scale | `s_P1 = rowmax(P_tilde) / (448 * 6)`，per row | `first_level_scale = row_max / (448 * 6)`，`row_max = probs.amax(dim=-1, keepdim=True)` |
| second-level quant | `P_2 = P_tilde / s_P1` 后做 `phi(P_2)` | `scaled_probs = probs / first_level_scale` 后调用 `fake_quant_nvfp4_e2m1(scaled_probs, group_dim=-1)` |
| group dim | P 的 key/token 方向，每 16 个 key 概率一组 | `group_dim=-1`，即 P 的最后一维 key_seq |
| global scale | 论文的 P 只有 per-row `s_P1` + NVFP4 block scale | 代码在 `scaled_probs` 上还会额外计算 helper 内部的 simulation global scale |
| VP 输出 | `O = FP4MM(P_hat_2, s_P2, V_hat, s_V) * s_P1` | `probs` 已经乘回 `first_level_scale`，然后 `probs.float() @ v_fp4.float()` |

#### 一句话总结

| 张量 | smooth | 量化分组 | scale 重点 |
| --- | --- | --- | --- |
| Q | 每 128 个 query token 一组，每个 channel 求 mean 后减掉 | 沿 head_dim，每 16 个元素一组 | 代码有 simulation global scale；论文没有显式 Q global scale |
| K | 全 key sequence 上，每个 channel 求 mean 后减掉 | 沿 head_dim，每 16 个元素一组 | paper-faithful 要在 K quantize/cache write 前 smooth |
| V | 不 smooth | 代码沿 seq dim，每 16 个 token 一组 | 没有 P 的 per-row `s_P1`；代码有 simulation global scale |
| P | 不叫 smooth；softmax 后做 two-level quant | 沿 key_seq，每 16 个概率一组 | `s_P1` 是 per row；内部还有 NVFP4 block scale；代码额外有 simulation global scale |

### 用 llama.cpp 的 `ne[]` 维度重新解释

llama.cpp / ggml 的 tensor 维度用 `ne[0]..ne[3]` 表示。对普通 attention，代码注释里 Q/K/V 初始形状是：

```text
q_cur: [n_embd_head_q, n_head_q,  n_tokens]
k_cur: [n_embd_head_k, n_head_kv, n_tokens]
v_cur: [n_embd_head_v, n_head_kv, n_tokens]
```

对应到 `ne[]`：

| tensor | `ne[0]` | `ne[1]` | `ne[2]` | `ne[3]` |
| --- | --- | --- | --- | --- |
| `q_cur` | `n_embd_head_q` / head_dim | `n_head_q` | `n_tokens` | 通常为 1 |
| `k_cur` | `n_embd_head_k` / head_dim | `n_head_kv` | `n_tokens` | 通常为 1 |
| `v_cur` | `n_embd_head_v` / head_dim | `n_head_kv` | `n_tokens` | 通常为 1 |

进入 `build_attn_mha()` 后，llama.cpp 会做：

```text
q = ggml_permute(q, 0, 2, 1, 3)
k = ggml_permute(k, 0, 2, 1, 3)
v = ggml_permute(v, 0, 2, 1, 3)
```

因此 attention kernel 里更常见的逻辑形状变成：

```text
q/k/v: [head_dim, tokens, heads, stream]
```

对应：

| attention 内部视图 | `ne[0]` | `ne[1]` | `ne[2]` | `ne[3]` |
| --- | --- | --- | --- | --- |
| `q` | head_dim | query tokens | query heads | stream |
| `k` | head_dim | key/value tokens | kv heads | stream |
| `v` | head_dim | key/value tokens | kv heads | stream |

#### Q：用 `ne[]` 表达

Q smoothing：

```text
在 attention 内部视图里：
对每个 stream、每个 head、每个 head_dim channel：
沿 ne[1] 的 query token 维度，每 128 个 token 一个 block 求 mean。
```

如果 `q.ne = [128, 256, 32, 1]`：

```text
ne[0] = 128  # head_dim
ne[1] = 256  # query tokens
ne[2] = 32   # heads
```

则 Q smoothing 是：

```text
block0: ne[1] token 0..127
block1: ne[1] token 128..255

对每个 ne[2] head、每个 ne[0] channel，分别在 block 内求 mean。
```

Q 量化：

```text
沿 ne[0] head_dim 做 NVFP4 block quantization。
每 16 个 ne[0] 元素共用一个 block scale。
```

也就是对同一个 token、同一个 head：

```text
q[ne0=0..15,   token, head]  -> group 0
q[ne0=16..31,  token, head]  -> group 1
...
q[ne0=112..127, token, head] -> group 7
```

#### K：用 `ne[]` 表达

K smoothing：

```text
在 attention 内部视图里：
对每个 stream、每个 kv head、每个 head_dim channel：
沿 ne[1] 的 key token 维度，对整个当前 key sequence 求 mean。
```

如果 `k.ne = [128, 512, 8, 1]`：

```text
ne[0] = 128  # head_dim
ne[1] = 512  # key tokens / n_kv
ne[2] = 8    # kv heads
```

则 K smoothing 是：

```text
K_mean[ne0, ne2, ne3] = mean(K[ne0, ne1=0..511, ne2, ne3])
K_centered[ne0, ne1, ne2, ne3] = K[ne0, ne1, ne2, ne3] - K_mean[ne0, ne2, ne3]
```

K 量化：

```text
沿 ne[0] head_dim 做 NVFP4 block quantization。
每 16 个 ne[0] 元素共用一个 block scale。
```

paper-faithful 约束：

```text
K_centered 应在写入 / 表示为 NVFP4 之前生成。
如果先把 raw K 按 ne[0] 量化进 cache，再取出沿 ne[1] smooth，已经不是论文等价语义。
```

#### V：用 `ne[]` 表达

V 不做 smooth。

这里要区分 **Python 模拟代码** 和 **llama.cpp 当前 KV cache 量化约束**：

| 来源 | V 的逻辑量化方向 |
| --- | --- |
| Python 模拟代码 | `group_dim=-2`，对应 PyTorch `[batch, head, seq, head_dim]` 的 seq 维；换成 llama.cpp attention 内部视图就是沿 `ne[1]` token 维度分组 |
| llama.cpp 当前 KV cache type 检查 | 要求 `n_embd_head_v % block_size == 0`，说明默认 cache quantized row 更自然是沿 `ne[0]` head_dim 满足 block size |

因此，如果严格照 Python 模拟：

```text
v.ne = [head_dim, n_kv, n_head_kv, stream]
沿 ne[1] key/value token 维度，每 16 个 token 一组：
v[channel, token=0..15, head] -> group 0
v[channel, token=16..31, head] -> group 1
```

但如果走 llama.cpp 现有 `--ctv nvfp4` KV cache 类型，必须先确认其实际 block layout。当前代码有如下约束：

```text
n_embd_head_v % ggml_blck_size(type_v) == 0
```

这更像是要求 V cache 每个 head_dim row 可以按 `ne[0]` 分块。因此文档中的实验必须明确：

```text
V 是复用 llama.cpp 现有 KV cache NVFP4 布局，还是实现一个匹配 SageAttention3 / Python 模拟的 V-transposed token-dim quant layout。
```

#### P：用 `ne[]` 表达

非 flash attention 显式路径中：

```text
kq = ggml_mul_mat(k, q)
kq = softmax(kq)
```

这个 `kq` 就是 P / attention probs。逻辑形状可理解为：

```text
P: [key tokens, query tokens, heads, stream]
```

对应：

| P / `kq` | `ne[0]` | `ne[1]` | `ne[2]` | `ne[3]` |
| --- | --- | --- | --- | --- |
| attention probs | key tokens / n_kv | query tokens | heads | stream |

P 的 two-level quantization：

```text
s_P1 = rowmax(P) / (448 * 6)
```

用 `ne[]` 表达：

```text
对每个 query token ne[1]、每个 head ne[2]、每个 stream ne[3]：
沿 ne[0] key token 维度取 max，得到一个 per row 的 s_P1。
```

P 的 second-level NVFP4：

```text
P_2 = P / s_P1
沿 ne[0] key token 维度，每 16 个 key 概率一组做 NVFP4 block quantization。
```

也就是：

```text
P[key=0..15,   query, head] -> group 0
P[key=16..31,  query, head] -> group 1
...
```

#### QK 和 VP 的 `ne[]` 计算关系

QK：

```text
q.ne = [head_dim, query_tokens, q_heads, stream]
k.ne = [head_dim, key_tokens,   kv_heads, stream]

P/kq.ne = [key_tokens, query_tokens, q_heads, stream]
```

VP：

```text
P.ne = [key_tokens, query_tokens, heads, stream]
V.ne = [head_dim,   key_tokens,   heads, stream]

O.ne = [head_dim, query_tokens, heads, stream]
```

最终 llama.cpp 会把 attention output reshape / permute 回：

```text
[head_dim * heads, query_tokens]
```

#### 用 `ne[]` 的一句话总结

| 张量 | smooth 的 `ne[]` 维度 | quant group 的 `ne[]` 维度 | 备注 |
| --- | --- | --- | --- |
| Q | 沿 `ne[1]` query token，每 128 token 一组；每个 `ne[0]` channel 单独求 mean | 沿 `ne[0]` head_dim，每 16 个 channel 一组 | Q mean 需要补偿回 QK |
| K | 沿 `ne[1]` key token，全当前 key sequence；每个 `ne[0]` channel 单独求 mean | 沿 `ne[0]` head_dim，每 16 个 channel 一组 | paper-faithful 要在 K 写 cache / quant 前 smooth |
| V | 不 smooth | Python 模拟沿 `ne[1]` token；llama.cpp 现有 cache quant 约束更偏向 `ne[0]` head_dim | 这是当前实验需要确认的实现差异 |
| P | 不 smooth；softmax 后 two-level quant | 沿 `ne[0]` key token，每 16 个概率一组 | `s_P1` 是对 `ne[0]` rowmax 后得到的 per query-row scale |

### 当前待讨论点

| 编号 | 问题 | 为什么需要讨论 |
| --- | --- | --- |
| D1 | 第一阶段是否只做 prefill PPL，而不覆盖 decode？ | 论文 Algorithm 1 没有直接解决 KVCache append 时全局 K mean 动态变化的问题 |
| D2 | 如果要做 paper-faithful KVCache，是否接受 K cache 存的是 smoothed K？ | 这会改变当前“KVCache 存原始 K”的假设，但更接近论文 |
| D3 | decode 时 K mean 如何维护？ | 如果每次 append 后重新计算并重写全量 K cache，代价很高；如果不重写，则不是严格全局 mean |
| D4 | 是否需要保留 raw-post-smooth 组？ | 它不能代表论文复现，但能回答“已有 raw NVFP4 KVCache 是否还能补救” |
| D5 | P 的 two-level quantization 是否作为必需项进入主实验？ | 如果用 direct NVFP4 P quant，VP 精度结论会偏离论文 |
| D6 | llama.cpp 的 NVFP4 存储格式是否还有实现层 global scale？ | 如果有，需要和论文的 `s_P1`、block scale `s_P2/s_V` 分开命名 |
| D7 | paper-faithful-f32-ref 接近 baseline 后，下一步是否实现真正 FP4MM？ | F32 reference 只能说明算法语义可能有效，不能说明性能收益 |
| D8 | PPL 阈值 `delta <= 1` 是否仍作为第一轮判断标准？ | 修正实验语义后，可能需要重新确认可接受精度阈值 |

### 需要重新对齐的点

1. 我们要验证的是 SageAttention3 论文等价算法，还是验证 raw NVFP4 KVCache 的后处理补救？
2. 如果要做 paper-faithful KVCache，是否接受 K cache 存储的是 smoothed K，而不是原始 K？
3. 对 decode 场景，K mean 会随上下文增长变化，是否先只做 prefill PPL，decode 单独设计？
4. VP 是否必须采用论文的 two-level P quantization，而不是普通 direct NVFP4 quantization？
5. F32 reference path 是否只用于隔离 matmul 实现误差，而不是作为最终算法路径？

---

## 二、给 Agent 的实现与验证 Spec

### 目标

在 llama.cpp 中设计一个可验证 SageAttention3 FP4 attention 语义的实验，衡量 `K=NVFP4, V=NVFP4` 在论文式 smooth 和 P two-level quantization 下的 PPL。

第一阶段优先验证 prefill PPL。decode 因为 K mean 会随 cache 追加变化，暂不和 prefill 共用结论。

### 非目标

- 不把 raw-K-cache 后 smooth 解释为 SageAttention3 复现。
- 不用 direct NVFP4 P quantization 代表论文的 P quantization。
- 不先追求性能；F32 reference path 可以很慢。
- 不在没有 decode 设计前宣称支持完整生成路径。

### 量化 helper 语义

实现或复用 NVFP4 helper 时，按论文 `phi(X)`：

```text
block size = 1 x 16
scale s_ij = max(abs(X_ij)) / 6
scale type = FP8 E4M3
value type = FP4 E2M1
dequant X'_ij = s_ij * Xhat_ij
```

可用 E2M1 absolute levels：

```text
0, 0.5, 1, 1.5, 2, 3, 4, 6
```

### paper-faithful QK 语义

K 的处理顺序：

```text
K_raw_f16
K_mean = mean(K_raw_f16, seq_dim, keepdim=true)
K_smooth = K_raw_f16 - K_mean
K_hat, s_K = nvfp4_quantize(K_smooth)
store K_hat, s_K in KVCache
```

注意：

- K smoothing 必须发生在 K quantize / cache write 之前。
- prefill 中 `K_mean` 对每个 query row 只造成 softmax 前 logits 的常数平移，因此不需要额外补偿项。
- decode 中 `K_mean` 的定义和 cache 更新策略需要单独设计，不在第一阶段结论里覆盖。

Q 的处理顺序：

```text
Q_i_raw_f16
q_bar_i = mean(Q_i_raw_f16, query_tile_dim, keepdim=true)
Q_i_smooth = Q_i_raw_f16 - q_bar_i
Q_hat_i, s_Q = nvfp4_quantize(Q_i_smooth)
```

QK scores：

```text
S_ij =
  matmul(dequant(Q_hat_i, s_Q), dequant(K_hat_j, s_K).T)
  + matmul(q_bar_i, dequant(K_hat_j, s_K).T)
```

F32 reference path 要求：

- Q 和 K 仍先经过 NVFP4 quant/dequant。
- QK matmul 用 dequant 后的 F32 tensor 做。
- 保留 Q smoothing 的补偿项。

### paper-faithful VP 语义

V 的处理顺序：

```text
V_raw_f16
V_hat, s_V = nvfp4_quantize(V_raw_f16)
store V_hat, s_V in KVCache
```

P 的处理顺序必须使用 two-level quantization：

```text
P_tilde = online_softmax(S)
s_P1 = rowmax(P_tilde) / (448 * 6)
P_2 = P_tilde / s_P1
P_hat_2, s_P2 = nvfp4_quantize(P_2)
```

VP output：

```text
O = matmul(dequant(P_hat_2, s_P2), dequant(V_hat, s_V)) * s_P1
```

如果实现真正 FP4MM 路径，则对应论文：

```text
O = FP4MM(P_hat_2, s_P2, V_hat, s_V) * s_P1
```

### 实验开关建议

主开关：

```text
LLAMA_KV_NVFP4_SAGE3_REF=1
```

触发条件：

- `LLAMA_KV_NVFP4_SAGE3_REF=1`
- `--ctk nvfp4`
- `--ctv nvfp4`
- prefill path

可选诊断开关：

```text
LLAMA_KV_NVFP4_RAW_POST_SMOOTH=1
```

该开关只用于验证“原始 K/V 已经存成 NVFP4 后，计算时后处理是否还有补救效果”，不要把它标注成 SageAttention3。

### PPL 实验命令

baseline：

```bash
./llama-perplexity \
  -m /path/to/model.gguf \
  -f /path/to/wikitext.txt \
  -c 512 \
  -b 2048 \
  --ctk f16 \
  --ctv f16
```

raw NVFP4 control：

```bash
./llama-perplexity \
  -m /path/to/model.gguf \
  -f /path/to/wikitext.txt \
  -c 512 \
  -b 2048 \
  --ctk nvfp4 \
  --ctv nvfp4
```

paper-faithful F32 reference：

```bash
LLAMA_KV_NVFP4_SAGE3_REF=1 ./llama-perplexity \
  -m /path/to/model.gguf \
  -f /path/to/wikitext.txt \
  -c 512 \
  -b 2048 \
  --ctk nvfp4 \
  --ctv nvfp4
```

raw post-smooth diagnostic：

```bash
LLAMA_KV_NVFP4_RAW_POST_SMOOTH=1 ./llama-perplexity \
  -m /path/to/model.gguf \
  -f /path/to/wikitext.txt \
  -c 512 \
  -b 2048 \
  --ctk nvfp4 \
  --ctv nvfp4
```

### 结果记录

| 组别 | PPL | 与 baseline 差值 | 解释 |
| --- | --- | --- | --- |
| baseline | `<PPL_baseline>` | `0` | F16 KVCache |
| raw-nvfp4-control | `<PPL_raw>` | `<delta_raw>` | 原始 NVFP4 KVCache |
| paper-faithful-f32-ref | `<PPL_sage3_ref>` | `<delta_sage3_ref>` | 论文式 K smooth + two-level P quant + F32 matmul |
| raw-post-smooth | `<PPL_post_smooth>` | `<delta_post_smooth>` | 仅诊断，不代表论文复现 |

### 判定逻辑

| 结果 | 结论 |
| --- | --- |
| `paper-faithful-f32-ref` 接近 baseline，raw control 差 | 论文式量化语义有效，下一步实现/验证 FP4MM 性能路径 |
| `paper-faithful-f32-ref` 比 raw control 好但仍差于 baseline | smooth 和 two-level P 有帮助但不足 |
| `paper-faithful-f32-ref` 与 raw control 接近 | NVFP4 KVCache 表达或当前实现仍是主要瓶颈 |
| `raw-post-smooth` 好于 raw control，但差于 paper-faithful | 量化前 smooth 比量化后补救更关键 |
| `raw-post-smooth` 接近 paper-faithful | raw cache 后处理可能足够，但仍需说明这不是论文原始语义 |

### Agent 交付要求

实现 agent 完成后必须说明：

1. K smoothing 是在 cache write 前还是 read 后发生。
2. K cache 中保存的是 raw K 还是 smoothed K。
3. V cache 的 NVFP4 quantization 是否使用 `1 x 16` block + FP8 E4M3 scale。
4. P 是否使用 two-level quantization，而不是 direct NVFP4。
5. VP 是 FP4MM 路径还是 F32 reference 路径。
6. 三组或四组 PPL 结果。
7. decode 是否覆盖；如果没有覆盖，要明确写明只验证 prefill。
