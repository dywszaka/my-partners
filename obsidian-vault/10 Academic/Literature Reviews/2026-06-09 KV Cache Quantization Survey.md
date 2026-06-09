---
title: "大语言模型 KV Cache 量化综述：从低比特存储到误差感知与系统协同"
aliases:
  - KV Cache Quantization Survey
artifact: true
type: literature-review
domain: academic
status: complete
created: 2026-06-09
updated: 2026-06-09
agent: academic-writing-agent
tags:
  - academic/literature-review
  - topic/kv-cache
  - topic/llm-inference
related:
  - "[[KV Cache Quantization]]"
source_notes: []
---

# 大语言模型 KV Cache 量化综述：从低比特存储到误差感知与系统协同

## 摘要

自回归大语言模型在解码时缓存历史 token 的 Key 和 Value，以避免重复计算注意力投影。然而，KV Cache 的容量随批大小、上下文长度和网络层数线性增长，并且每生成一个 token 都需要读取历史缓存，因此它同时构成显存容量瓶颈和内存带宽瓶颈。KV Cache 量化试图以 INT8、INT4、INT2、FP4 乃至 1 bit 表示替代 FP16/BF16，在尽量保持模型质量的同时扩大批量、上下文长度和服务吞吐。

本文梳理截至 **2026 年 6 月 9 日** 的 KV Cache 量化研究。基础工作从 Transformer、Multi-Query Attention、Grouped-Query Attention、PagedAttention、FlexGen 和 LLM-QAT 展开；专用 KV 量化以 KVQuant、KIVI、GEAR、Coupled Quantization、SKVQ、ZipCache 和 QJL 为代表；后续研究进一步转向层级混合精度、旋转与归一化、向量量化、注意力感知误差建模、长链推理解码和 prefill-decode 分离传输。本文的核心判断是：KV Cache 量化已经从“选择几 bit”演变为一个联合优化问题，其关键变量包括量化轴、分组粒度、异常值处理、残差保护、误差目标、在线统计、内核实现和服务架构。名义位宽不能代表真实压缩率，缓存压缩也不能自动转化为端到端加速；仅用困惑度或短上下文评测，尤其容易低估自回归解码中的误差累积。

**关键词：** 大语言模型；KV Cache；后训练量化；长上下文推理；低比特注意力；推理系统

## 1. 研究范围与文献口径

本文关注 Transformer 自回归推理中的 **KV Cache 数值量化**，同时讨论与其紧密相关的混合精度、异常值保护、低秩误差补偿、向量量化和传输量化。单纯的 token 驱逐、稀疏注意力、缓存合并和低秩压缩不属于狭义量化，但在与量化联合使用时会纳入讨论。

本文不是一篇遵循 PRISMA 流程的系统综述。文献主要来自论文正式页面、OpenReview、PMLR、NeurIPS Proceedings 和 arXiv；时间截止到 2026 年 6 月 9 日。正文区分以下状态：

- **正式发表或接收**：已有会议或论文集页面。
- **预印本**：仅有 arXiv 版本，结果尚需独立复现和同行评审。
- **相关工作**：研究对象是低比特 attention，而非完整的持久化 KV Cache，但对 KV 量化有直接启发。

证据访问层级也不完全相同：基础与代表性论文主要依据正式论文页面和公开全文；2026 年 5 至 6 月的最新工作主要依据 arXiv v1 元数据、摘要和公开论文版本，其性能数字应理解为作者报告结果，而不是本文独立复现的结论。

## 2. KV Cache 为什么成为瓶颈

### 2.1 从注意力计算到缓存

标准自注意力计算为

$$
Q=XW_Q,\qquad K=XW_K,\qquad V=XW_V,
$$

$$
\mathrm{Attention}(Q,K,V)
=
\mathrm{softmax}\left(\frac{QK^\top}{\sqrt{d_h}}\right)V.
$$

在自回归解码中，第 $t$ 个 token 的 Query 只需计算一次，但它必须与此前所有 Key 做点积，再用得到的概率对所有 Value 加权。缓存历史 $K$ 和 $V$ 可以避免每一步重新计算它们，这一做法源于 Transformer 的推理结构 [1]，并已成为生成式模型的标准实现。

若批大小为 $B$、层数为 $L$、缓存长度为 $T$、KV head 数量为 $H_{kv}$、每个 head 的维度为 $d_h$、每个元素占 $q$ bit，则忽略 scale、zero-point、索引和对齐开销时：

$$
M_{KV}
=
2BLTH_{kv}d_h\frac{q}{8}.
$$

前面的 2 分别对应 Key 与 Value。以 32 层、32 个 KV heads、head dimension 为 128 的模型为例，单序列 32K token 的 BF16 KV Cache 约为 16 GiB。若结构使用 8 个 KV heads 的 GQA，则约为 4 GiB。由此可见，MQA [2] 和 GQA [3] 通过减少 KV heads 从结构上压缩缓存，而数值量化则进一步减少每个缓存元素的位宽，两者是正交手段。

### 2.2 容量瓶颈与带宽瓶颈

KV Cache 带来两种不同压力：

1. **容量压力**：缓存占据 HBM，限制最大上下文和并发批量。
2. **带宽压力**：解码每一步都要读取历史 K/V，算术强度低，常呈 memory-bound。

PagedAttention [4] 解决了缓存分配、碎片和共享问题，但没有减少每个元素的字节数。量化能够降低实际传输字节，但只有在低比特读取、反量化和注意力计算被融合进高效内核时，才可能改善 token latency。若先把整个缓存反量化到 FP16，再调用普通 attention，显存容量可能下降，运行时间却未必改善。

## 3. 最基础的研究脉络

### 3.1 结构与系统基础

| 工作 | 作用 | 与 KV 量化的关系 |
| --- | --- | --- |
| Transformer [1] | 建立基于 Q/K/V 的自注意力 | 定义 KV Cache 的计算对象 |
| Multi-Query Attention [2] | 所有 Query heads 共享一组 K/V | 从架构上减少 KV heads |
| Grouped-Query Attention [3] | 在 MHA 与 MQA 之间折中 | 成为现代 LLM 常见结构，改变缓存规模与量化敏感度 |
| FlexGen [5] | 面向单 GPU 的分层卸载推理 | 较早在系统中使用 4-bit group-wise KV Cache 压缩 |
| PagedAttention/vLLM [4] | 分页管理 KV Cache | 形成后来低比特缓存内核必须兼容的服务基础 |
| LLM-QAT [6] | 对权重、激活和 KV Cache 做数据无关 QAT | 证明 4-bit KV Cache 可通过训练适配，但需要训练流程 |
| H2O [23] | 保留 heavy hitter 与近期 token | 代表 KV Cache 驱逐路线，不改变保留元素的数值精度 |

这些工作说明，KV Cache 量化不能脱离模型结构和服务系统讨论。相同的位宽在 MHA、GQA 和 MQA 上对应不同的缓存总量；相同的压缩率在连续内存、PagedAttention 和 prefill-decode 分离系统中也会产生不同收益。

### 3.2 从通用激活量化到专用 KV 量化

通用后训练量化通常采用仿射标量量化：

$$
\hat{x}
=
\mathrm{clip}\left(
\mathrm{round}\left(\frac{x}{s}\right)+z,
q_{\min},q_{\max}
\right),
\qquad
\tilde{x}=s(\hat{x}-z),
$$

其中 $s$ 是 scale，$z$ 是 zero-point。量化质量不仅由 bit 数决定，还取决于：

- 对称还是非对称量化；
- per-tensor、per-token、per-channel 还是 group-wise；
- group size；
- scale 和 zero-point 的数据类型；
- clipping 规则；
- 是否单独保存异常值；
- 最新 token 是否保留高精度 residual window。

KV Cache 与普通静态权重不同。它由在线 token 动态生成，分布随层、head、位置和输入变化，而且会在之后每个解码步骤被重复读取。因此，权重量化中有效的离线校准方法不能直接照搬。

### 3.3 量化与 token 驱逐的边界

KV Cache 压缩至少包含两个正交维度：

- **量化**：保留 token，但减少每个 K/V 元素的表示位数；
- **驱逐或稀疏保留**：删除部分 token，只保存被判断为重要的缓存。

H2O [23] 根据 attention 中 heavy hitter 的持续重要性，联合保留高累计注意力 token 与近期 token。SnapKV [25] 则利用 prompt 末尾 observation window 的注意力模式选择每个 head 应保留的 prompt token，并对其聚类。二者直接解决 KV Cache 容量问题，但不属于狭义数值量化。

它们仍应出现在量化综述中，原因是二者可以联合优化：驱逐相当于给某些 token 分配 0 bit，量化则给保留 token 分配有限 bit。不过，比较时必须分开报告“保留多少 token”和“每个保留元素占多少 bit”。

## 4. 第一代专用 KV Cache 量化

### 4.1 KVQuant：分布、RoPE 与非均匀码本

KVQuant [7] 是 2024 年代表性工作之一。它把低于 4 bit 的困难拆成四个问题：

- Key 使用 per-channel 量化；
- 在 RoPE 之前量化 Key，以减少旋转位置编码对分布的扰动；
- 按层敏感度构造非均匀数据类型；
- 用 dense-and-sparse 表示分离异常值。

KVQuant 的重要贡献不只是给出 3-bit 结果，而是明确指出 **量化位置和表示形式会改变误差**。论文在多个模型上报告 3-bit KV 的困惑度退化小于 0.1，并实现定制 CUDA kernel；其“千万 token”结果展示的是缓存容量上限，而不是模型在任意千万长度任务上的有效推理能力。

### 4.2 KIVI：K 与 V 的非对称粒度

KIVI [8] 对后续研究影响最大的一点，是系统比较了 K 与 V 的异常值分布：

- Key 的稳定异常值集中在特定 channel，因此采用 **per-channel Key quantization**；
- Value 更适合 **per-token quantization**；
- 最新一段 token 保持高精度，较老缓存再转为 2 bit。

这种 K/V 非对称设计成为大量后续方法的强基线。它还提示：所谓“2-bit KV Cache”通常不是所有缓存和元数据都严格占 2 bit；高精度 residual window、scale、zero-point、打包对齐都应计入有效 bits per element。

### 4.3 GEAR：量化误差不是纯随机噪声

GEAR [9] 把误差分为三部分：

$$
X \approx Q(X) + LR^\top + S,
$$

其中 $Q(X)$ 表示大多数普通值的低比特量化，$LR^\top$ 近似具有结构的低秩误差，$S$ 修复少量异常值误差。该思路说明极低位宽下，仅调 scale 或 clipping 可能不够；量化残差中仍可能存在可压缩结构。

代价是系统复杂度增加。低秩项和稀疏项会引入额外存储、更新及计算，因此必须比较 **净压缩率和端到端吞吐**，不能只比较主量化张量的位宽。

### 4.4 Coupled Quantization 与 QJL：超越独立标量量化

Coupled Quantization（CQ）[10] 从信息论角度指出，不同 channel 之间存在依赖，逐 channel 独立量化没有利用联合分布。CQ 将多个 channel 耦合编码，并在 NeurIPS 2024 报告了可用的 1-bit KV Cache。

QJL [13] 使用 1-bit Quantized Johnson-Lindenstrauss transform，目标是以低开销近似 Query-Key 内积。它代表另一条路线：不一定精确重建 K，而是直接保护 attention 真正需要的几何量，即内积或相似度。

这两项工作共同推动研究目标从“最小化元素 MSE”转向“保留下游 attention 运算”。但 1 bit 的名义结果高度依赖附加变换、元数据、误差估计方式和内核，因此不能与简单 INT2 按位宽直接横向比较。

### 4.5 SKVQ 与 ZipCache：保护重要 token

SKVQ [11] 结合通道重排、剪裁和滑动窗口，将最新 token 保持在较高精度。ZipCache [12] 则利用归一化 attention score 识别 salient token，再给不同 token 分配不同位宽，并设计近似方法避免显式保存完整 attention matrix。

这类方法的共同假设是：token 对未来生成的重要性不均匀。它们通常比全局固定 bit 更灵活，但也面临三个问题：

1. 重要性是随 Query 和生成阶段变化的；
2. 在线统计与不规则位宽会增加运行时开销；
3. 重要 token 的判定错误可能造成突发性质量下降。

## 5. 2025 年后的主要方向

### 5.1 层级与对象级混合精度

KVTuner [14] 指出各层对 KV 量化的敏感度不同，而且 K 通常比 V 更敏感。它离线搜索硬件友好的 layer-wise K/V precision pair，再在推理时直接使用，避免逐 token 在线决策。该方向将量化看作受预算约束的组合优化：

$$
\min_{\{b_l^K,b_l^V\}}
\mathcal{L}_{quality}
\quad
\mathrm{s.t.}
\quad
\sum_l C_l(b_l^K,b_l^V)\leq C_{\mathrm{budget}}.
$$

优点是部署开销低；局限是搜索配置可能依赖模型、任务、上下文长度和校准集，跨域稳定性需要单独验证。

### 5.2 RoPE 感知和坐标变换

PolarQuant [15] 针对 RoPE 后 Key 的二维旋转结构，将成对维度表示成半径和角度，并把 Query-Key 内积转化为更适合量化和查表的形式。KVQuant 的 pre-RoPE quantization 与 PolarQuant 的极坐标表示都说明：Key 的困难并非只有“有异常值”，还与位置编码如何改变坐标分布有关。

这一路线的系统风险是格式专用化。改变 K 的表示往往要求专门的 dot-product kernel，并需要处理不同 RoPE 变体、GQA、分页缓存和模型实现差异。

### 5.3 旋转、向量量化与几何误差

QuaRot [24] 是旋转量化路线的重要起点。它利用 Transformer 中不改变全精度函数的正交旋转，消除 hidden states、attention activations 和 KV Cache 的异常值，实现包含权重、激活与 KV Cache 的端到端 4-bit 推理。它不是 KV Cache 专用方法，但证明了“先改变坐标系，再做简单量化”可以替代显式保留高精度异常通道。

SpinQuant [26] 进一步指出，随机正交旋转之间的量化结果差异很大，因此使用小规模校准数据学习旋转矩阵。它同样属于端到端 W/A/KV 量化，而非只压缩缓存；对 KV Cache 研究的贡献是将 rotation 从固定预处理升级为数据驱动的误差优化。

RotateKV [27] 则把这条路线专门化到 KV Cache INT2。它结合 outlier-aware rotation、pre-RoPE grouped-head rotation 和 attention-sink-aware protection，在 IJCAI 2025 正式发表。与 QuaRot/SpinQuant 相比，RotateKV 的优化对象、缓存格式和系统评测都直接面向 KV Cache，因此应列入专用量化主线。

TurboQuant [16] 将随机旋转、接近最优 distortion-rate 的标量量化以及残差上的 1-bit QJL 结合起来。它同时关注 MSE 和 inner-product distortion，并在 ICLR 2026 被接收。其意义在于建立了较强的理论基线：对于 KV Cache，量化器应保护 attention 使用的几何结构，而不只是逐元素重构误差。

随机 Hadamard 旋转和其他正交变换随后成为常见组件。它们可以摊平 channel outlier，但也不是 INT2 的充分条件。2026 年工作进一步表明，若变换没有对齐模型实际的 attention 协方差或 token norm 结构，极低位宽仍可能失效。

### 5.4 FP4 attention 与 KV Cache 量化的边界

SageAttention3 [17] 研究 NVFP4 microscaling attention：Q/K 做平滑和 FP4 量化，softmax 概率使用 two-level quantization，再以 FP4 matrix multiplication 加速。这项工作与 KV Cache 量化密切相关，但不能简单等同。

尤其需要区分：

- **低比特 attention**：关注当前 attention 计算中 Q/K/P/V 如何进入低精度矩阵乘；
- **持久化 KV Cache**：还要决定 K/V 在写入缓存时保存什么表示，以及新 token 到来后是否需要更新历史统计。

例如，若 K smoothing 依赖完整序列均值，则 prefill 中可以先平滑再量化；但流式 decode 每加入一个 token，均值都会变化。若先量化原始 K、读取后再平滑，则已经发生的量化误差无法被后处理恢复。因此，论文忠实的 FP4 attention 路径与可追加的在线 KV Cache 格式必须分别验证。

## 6. 截至 2026 年 6 月 9 日的最新进展

以下论文较新，其中除 TurboQuant 外，表中 2026 年 2 月及 5 至 6 月工作目前主要按 arXiv 预印本看待。

| 工作 | 首次公开 | 核心问题 | 方法概括 | 状态 |
| --- | --- | --- | --- | --- |
| InnerQ [18] | 2026-02-26 | 量化精度与硬件执行脱节 | hardware-aware、tuning-free KV 量化 | 预印本 |
| OSCAR [19] | 2026-05-18 | 通用旋转在 INT2 下仍失效 | 离线估计 attention-aware covariance，求固定旋转与 clipping；提供 INT2 kernel | 预印本 |
| OScaR [20] | 2026-05-19 | token norm imbalance 放大 group quantization 误差 | canalized rotation + omni-token scaling | 预印本 |
| KVarN [21] | 2026-06-02 | 长链 autoregressive decoding 中误差跨步累积 | Hadamard rotation + K/V 双轴 variance normalization | 预印本 |
| SpectrumKV [22] | 2026-06-07 | PD 分离服务中 KV Cache 成为网络负载 | 按 token 在 FP16/INT8/INT4 间分配传输精度，并用部署探针决定是否启用 INT4 | 预印本 |

### 6.1 OSCAR 与 OScaR：两种不同的“旋转之后”

名称相近的 OSCAR [19] 与 OScaR [20] 解决的问题并不相同。

OSCAR 认为普通 Hadamard rotation 没有对齐 downstream attention，因而使用离线的谱协方差信息生成固定变换和 clipping。其优势是运行时可使用预计算参数，并强调与 paged KV Cache、SGLang 和 vLLM 的部署兼容。

OScaR 则把极低位宽失败归因于 token norm imbalance：即使 per-channel 处理了 channel outlier，同一量化组内 token 的范数差异仍会迫使共享 scale 覆盖过大范围。它通过旋转与 token scaling 联合整形分布。

二者共同表明，2024 年形成的“Key per-channel、Value per-token”经验仍是基础，但不足以保证 INT2。研究重点已经从选择量化轴，推进到控制二维矩阵在 channel 与 token 两个方向上的联合条件数和统计结构。

### 6.2 KVarN：评测从 prefill 转向长链推理解码

KVarN [21] 明确批评只在 prefill-like 设置或困惑度上评估 KV 量化。它关注数学、代码等长链推理任务中的逐步生成，认为错误 token scale 会造成误差跨时间累积，并使用旋转加双轴方差归一化缓解这一问题。

这是评测范式上的重要变化。KV Cache 是有状态的在线对象；一次量化误差可能改变当前 attention、输出 token 和后续全部 K/V。因而 teacher-forced perplexity、固定 prompt retrieval 和自由生成准确率衡量的并不是同一种误差。

### 6.3 SpectrumKV：从显存对象变为网络对象

prefill-decode disaggregation 将 prompt 处理与 token 生成部署到不同节点。此时 KV Cache 不仅占显存，还必须跨网络传输。SpectrumKV [22] 把问题定义为 per-token precision allocation，而非二元的“传或不传”。

这项工作不等价于常驻 decode KV Cache 的完整量化方案，因为传输后可以恢复到另一种存储格式；但它揭示了新的目标函数：

$$
\mathrm{cost}
=
\mathrm{network\ bytes}
+
\mathrm{encode/decode\ latency}
+
\mathrm{quality\ loss}.
$$

模型对 INT4 的容忍度并不一致，论文因此加入部署时 probe。这一结果提醒实践者：跨模型通用的固定 KV 位宽仍不可靠。

## 7. 方法分类与对比

| 类别 | 代表工作 | 主要优点 | 主要局限 |
| --- | --- | --- | --- |
| K/V 非对称标量量化 | KIVI、KVQuant | 简洁、强基线、易理解 | INT2 以下容易受联合分布和异常值限制 |
| 非均匀量化与异常值分离 | KVQuant、GEAR | 提高极低位宽精度 | 码本、稀疏项和低秩项增加系统复杂度 |
| residual window / salient token 保护 | KIVI、SKVQ、ZipCache | 保护近期或重要信息 | 有效位宽升高；重要性估计有开销 |
| channel 联合或向量量化 | CQ、QJL、TurboQuant | 利用联合结构，保护内积 | 需要专用编码和 kernel |
| 混合精度搜索 | KVTuner | 离线决策，运行时规则简单 | 对校准分布和模型配置敏感 |
| 旋转、平滑与归一化 | QuaRot、SpinQuant、RotateKV、PolarQuant、TurboQuant、OSCAR、OScaR、KVarN | 缓解 outlier、范数失衡和 INT2 崩溃 | 变换成本、在线统计和格式兼容复杂 |
| FP4 attention 协同 | SageAttention3 | 可利用新硬件 FP4 吞吐 | attention 量化语义不自动等于流式 KV Cache |
| 传输混合精度 | SpectrumKV | 直接优化 PD 网络负载 | 不一定减少 decode 节点常驻缓存 |
| token 驱逐与稀疏保留 | H2O、SnapKV | 不需要低比特数值内核，压缩比例可高 | 丢弃历史 token，存在不可恢复的信息损失 |

### 7.1 TCQ 应如何归类

若 `TCQ` 指 **Trellis-Coded Quantization**，它在概念上属于直接 KV Cache 量化：通过有状态 trellis code 提高 2-3 bit 下的码率失真效率，而不是驱逐 token。它与权重量化中的 QTIP/TCQ 思路有关，也可与 TurboQuant 的旋转结合。

但截至本文截止日期，检索到的 KV Cache TCQ 材料主要是社区论文、数据集和 `llama.cpp` 分支实现，尚未找到可核验的 arXiv、OpenReview 或正式论文集记录。因此本文不把它与 KIVI、RotateKV、TurboQuant 等正式或可核验预印本列为同等级证据。若 `TCQ` 实际指另一篇论文，应以完整标题或链接重新归类。

## 8. 评价 KV Cache 量化时最容易犯的错误

### 8.1 名义位宽不等于真实位宽

至少应报告：

$$
\mathrm{effective\ bits}
=
\frac{
\mathrm{quantized\ data}
+
\mathrm{scales}
+
\mathrm{zero\ points}
+
\mathrm{outliers}
+
\mathrm{residual\ window}
+
\mathrm{indices}
+
\mathrm{padding}
}{
\mathrm{number\ of\ KV\ elements}
}.
$$

group 越小，scale 开销越大；混合精度和异常值保护也会显著提高平均位宽。因此，“INT2”只能描述主数据格式，不能替代真实 footprint。

### 8.2 压缩率不等于端到端加速

至少要分别报告：

- quantize/write latency；
- decode attention latency；
- time per output token；
- prefill latency；
- peak HBM usage；
- 可达到的最大 batch；
- 在固定延迟或固定显存预算下的吞吐；
- kernel 是否包含反量化、scale 读取和格式转换。

只有批量增大后吞吐提升，而 batch-1 反而变慢的方法，和真正降低单请求 decode latency 的方法解决的是不同问题。

### 8.3 困惑度稳定不等于生成稳定

建议最少包含四类质量评测：

1. WikiText-2/C4 等语言建模困惑度；
2. LongBench、RULER、Needle-in-a-Haystack 等长上下文能力；
3. MATH、AIME、HumanEval 等长链自由生成；
4. 不同 generation length 下的误差曲线。

还应区分：

- teacher forcing 与 autoregressive generation；
- prefill 量化与 decode 追加；
- 短输出与数千 token 推理轨迹；
- 平均结果与最坏样本崩溃。

### 8.4 MSE 不是唯一目标

对 K 而言，真正影响 attention 的是 $q^\top k$ 和 softmax 后的排序；对 V 而言，误差通过概率加权进入输出。因而可考虑：

$$
\|K-\tilde K\|_2^2,\quad
\|QK^\top-Q\tilde K^\top\|_2^2,\quad
D_{\mathrm{KL}}(P\|\tilde P),\quad
\|PV-\tilde P\tilde V\|_2^2.
$$

这些目标不等价。逐元素 MSE 较小的量化器，可能仍改变 top attention score；反之，重构误差较大但内积无偏的方法，可能保持任务质量。

## 9. 当前共识

从现有文献可以提炼出六点相对稳定的认识：

1. **K 与 V 不应默认采用完全相同的量化粒度。** K 的 channel outlier 和 V 的 token 分布差异是 KIVI 以后最稳定的经验之一。
2. **INT4 已较成熟，INT2 仍需要额外结构。** 极低位宽通常依赖旋转、异常值处理、混合精度、残差窗口或误差补偿。
3. **量化误差应围绕 attention 运算定义。** 内积、softmax 和输出误差比单纯 tensor MSE 更接近实际目标。
4. **在线解码与静态校准不同。** KV Cache 持续追加，统计量、位置编码和误差传播都具有时间依赖。
5. **算法必须与 kernel 一起评价。** 没有 fused low-bit attention 的压缩方案，可能只节省容量而不节省延迟。
6. **不存在跨模型无条件最优的固定 bit。** 层、head、模型家族和任务的敏感度差异推动混合精度和部署时探测。

## 10. 尚未解决的问题

### 10.1 可追加且统计一致的在线量化

许多平滑或归一化方法使用整段序列统计量，但 decode 阶段历史缓存不能随每个新 token 大规模重写。未来需要同时满足：

- 单 token 增量更新；
- 历史表示无需重编码；
- 与 RoPE 和 paged layout 兼容；
- 统计漂移时仍稳定。

### 10.2 面向长链推理的误差理论

现有研究多分析单层或单步重构误差，但自回归生成形成闭环：

$$
\epsilon_t
\rightarrow
\tilde y_t
\rightarrow
(\tilde K_{t+1},\tilde V_{t+1})
\rightarrow
\epsilon_{t+1}.
$$

需要建立量化噪声、token 选择变化和长期任务准确率之间的关系，而不仅是局部 MSE 上界。

### 10.3 统一的 rate-distortion-cost 目标

真实部署要共同优化质量、显存、带宽、网络传输、量化开销和 kernel 吞吐。一个更合理的目标是：

$$
\min_{\pi}
\quad
D_{\mathrm{task}}(\pi)
\quad
\mathrm{s.t.}
\quad
M(\pi)\le M_0,\;
T(\pi)\le T_0,\;
E(\pi)\le E_0,
$$

其中策略 $\pi$ 同时决定层、head、token、K/V、位宽、group size 和保护机制。

### 10.4 标准化真实 footprint 和 kernel 报告

不同论文对 compression ratio、peak memory、KV-only memory 和 total serving memory 的口径不一。需要统一报告：

- KV 数据及全部元数据；
- 模型权重、workspace 和临时反量化 buffer；
- batch、上下文、输出长度；
- GPU、内核、编译配置；
- continuous batching 和 paged cache 设置。

### 10.5 INT2、FP4 与硬件格式的收敛

INT2 具有高压缩率，但原生计算支持有限；NVFP4/MXFP4 等 microscaling 格式更契合新 GPU，但 block scale、布局和累加路径会影响精度。未来研究可能从抽象的“2 bit vs 4 bit”转向具体硬件格式及 attention dataflow 的联合设计。

## 11. 结论

KV Cache 量化的发展可以概括为三个阶段。

第一阶段把 KV Cache 当作普通激活，重点验证 4-bit 或更低位存储是否可行。第二阶段发现 K/V 分布、RoPE、异常值和 token 重要性具有专门结构，由 KVQuant、KIVI、GEAR、CQ、SKVQ、ZipCache 和 QJL 建立了专用方法体系。第三阶段则进入误差与系统协同：KVTuner 进行层级位宽搜索，TurboQuant 和后续工作使用旋转或向量量化保护几何结构，OSCAR、OScaR 与 KVarN 针对 INT2 和长链推理中的误差机制，SpectrumKV 把量化扩展到分离式服务的网络传输。

因此，当前最值得避免的简化是把问题归结为“KV Cache 应该量化到几 bit”。更准确的问题是：**对哪一层、哪一个 head、哪类 token、K 还是 V，在何种位置编码和服务架构下，采用何种表示与误差目标，才能以可执行的 kernel 获得最优质量、容量和延迟折中。**

## 参考文献

[1] Vaswani, A., et al. **Attention Is All You Need.** NeurIPS 2017. <https://arxiv.org/abs/1706.03762>

[2] Shazeer, N. **Fast Transformer Decoding: One Write-Head is All You Need.** 2019. <https://arxiv.org/abs/1911.02150>

[3] Ainslie, J., et al. **GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints.** EMNLP 2023. <https://arxiv.org/abs/2305.13245>

[4] Kwon, W., et al. **Efficient Memory Management for Large Language Model Serving with PagedAttention.** SOSP 2023. <https://arxiv.org/abs/2309.06180>

[5] Sheng, Y., et al. **FlexGen: High-Throughput Generative Inference of Large Language Models with a Single GPU.** ICML 2023. <https://arxiv.org/abs/2303.06865>

[6] Liu, Z., et al. **LLM-QAT: Data-Free Quantization Aware Training for Large Language Models.** Findings of ACL 2024. <https://aclanthology.org/2024.findings-acl.26/>

[7] Hooper, C., et al. **KVQuant: Towards 10 Million Context Length LLM Inference with KV Cache Quantization.** NeurIPS 2024. <https://proceedings.neurips.cc/paper_files/paper/2024/hash/028fcbcf85435d39a40c4d61b42c99a4-Abstract-Conference.html>

[8] Liu, Z., et al. **KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache.** ICML 2024. <https://proceedings.mlr.press/v235/liu24bz.html>

[9] Kang, H., et al. **GEAR: An Efficient Error Reduction Framework for KV Cache Compression in LLM Inference.** NeurIPS ENLSP Workshop 2024. <https://proceedings.mlr.press/v262/kang24a.html>

[10] Zhang, T., et al. **KV Cache is 1 Bit Per Channel: Efficient Large Language Model Inference with Coupled Quantization.** NeurIPS 2024. <https://proceedings.neurips.cc/paper_files/paper/2024/hash/05d6b5b6901fb57d2c287e1d3ce6d63c-Abstract-Conference.html>

[11] Duanmu, H., et al. **SKVQ: Sliding-window Key and Value Cache Quantization for Large Language Models.** 2024. <https://arxiv.org/abs/2405.06219>

[12] He, Y., et al. **ZipCache: Accurate and Efficient KV Cache Quantization with Salient Token Identification.** NeurIPS 2024. <https://proceedings.neurips.cc/paper_files/paper/2024/hash/7e57131fdeb815764434b65162c88895-Abstract-Conference.html>

[13] Zandieh, A., Daliri, M., Han, I. **QJL: 1-Bit Quantized JL Transform for KV Cache Quantization with Zero Overhead.** 2024. <https://arxiv.org/abs/2406.03482>

[14] Li, X., et al. **KVTuner: Sensitivity-Aware Layer-Wise Mixed-Precision KV Cache Quantization for Efficient and Nearly Lossless LLM Inference.** ICML 2025. <https://proceedings.mlr.press/v267/li25dd.html>

[15] Wu, S., et al. **PolarQuant: Leveraging Polar Transformation for Efficient Key Cache Quantization and Decoding Acceleration.** 2025. <https://arxiv.org/abs/2502.00527>

[16] Zandieh, A., Daliri, M., Hadian, M., Mirrokni, V. **TurboQuant: Online Vector Quantization with Near-optimal Distortion Rate.** ICLR 2026. <https://openreview.net/forum?id=tO3ASKZlok>

[17] Zhang, J., et al. **SageAttention3: Microscaling FP4 Attention for Inference and An Exploration of 8-Bit Training.** 2025. <https://arxiv.org/abs/2505.11594>

[18] Tayaranian Hosseini, S. M., Ardakani, A., Gross, W. J. **InnerQ: Hardware-Aware Tuning-Free Quantization of KV Cache for Large Language Models.** arXiv preprint, 2026. <https://arxiv.org/abs/2602.23200>

[19] Zhou, Z., et al. **OSCAR: Offline Spectral Covariance-Aware Rotation for 2-bit KV Cache Quantization.** arXiv preprint, 2026. <https://arxiv.org/abs/2605.17757>

[20] Su, Z., et al. **OScaR: The Occam's Razor for Extreme KV Cache Quantization in LLMs and Beyond.** arXiv preprint, 2026. <https://arxiv.org/abs/2605.19660>

[21] Muller, L. K., et al. **KVarN: Variance-Normalized KV-Cache Quantization Mitigates Error Accumulation in Reasoning Tasks.** arXiv preprint, 2026. <https://arxiv.org/abs/2606.03458>

[22] Pengju, Y. **SpectrumKV: Per-Token Mixed-Precision KV Cache Transfer for Prefill-Decode Disaggregated LLM Serving.** arXiv preprint, 2026. <https://arxiv.org/abs/2606.08635>

[23] Zhang, Z., et al. **H2O: Heavy-Hitter Oracle for Efficient Generative Inference of Large Language Models.** NeurIPS 2023. <https://proceedings.neurips.cc/paper_files/paper/2023/hash/6ceefa7b15572587b78ecfcebb2827f8-Abstract-Conference.html>

[24] Ashkboos, S., et al. **QuaRot: Outlier-Free 4-Bit Inference in Rotated LLMs.** NeurIPS 2024. <https://proceedings.neurips.cc/paper_files/paper/2024/hash/b5b939436789f76f08b9d0da5e81af7c-Abstract-Conference.html>

[25] Li, Y., et al. **SnapKV: LLM Knows What You are Looking for Before Generation.** NeurIPS 2024. <https://openreview.net/forum?id=poE54GOq2l>

[26] Liu, Z., et al. **SpinQuant: LLM Quantization with Learned Rotations.** ICLR 2025. <https://openreview.net/forum?id=ogO6DGE6FZ>

[27] Su, Z., et al. **RotateKV: Accurate and Robust 2-Bit KV Cache Quantization for LLMs via Outlier-Aware Adaptive Rotations.** IJCAI 2025. <https://www.ijcai.org/proceedings/2025/690>

## 附录：建议的入门阅读顺序

若希望从最基础读到最新，可按以下顺序：

1. Attention Is All You Need：理解 Q/K/V 和自回归 attention。
2. MQA、GQA：理解为什么 KV heads 决定缓存结构规模。
3. PagedAttention：理解实际服务中的缓存管理。
4. FlexGen、LLM-QAT：理解早期系统量化和训练适配路线。
5. H2O、SnapKV：先理解 token 驱逐与数值量化的区别。
6. KIVI、KVQuant：掌握专用 KV 量化最重要的分布规律。
7. QuaRot、SpinQuant、RotateKV：理解旋转如何从端到端 4-bit 发展到 KV 专用 INT2。
8. GEAR、CQ、QJL：理解低秩补偿、联合编码和内积保持。
9. ZipCache、KVTuner：理解 token 与 layer 级混合精度。
10. TurboQuant、SageAttention3：理解向量量化和 FP4 attention。
11. OSCAR、OScaR、KVarN：理解 INT2、二维统计和长链误差累积。
12. SpectrumKV：理解 KV Cache 在分离式推理中的网络传输问题。
