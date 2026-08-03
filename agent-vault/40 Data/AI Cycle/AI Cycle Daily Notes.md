---
title: AI 周期每日跟踪
aliases:
  - AI Cycle Daily Notes
artifact: true
type: research-log
domain: data
status: ongoing
created: 2026-06-03
updated: 2026-08-03
agent: investment-analyst-agent
tags:
  - research-log/ai-cycle
  - topic/ai-infrastructure
related:
  - "[[AI Cycle]]"
source_notes:
  - "[[AI Cycle Source Ledger]]"
---

# AI 周期每日跟踪

> [!warning] 反转预警规则
> 每次运行必须逐项检查 [[reversal-alerts.csv]] 中的四类领先信号：book-to-bill、backlog/RPO、租赁和 pipeline。单期走弱记为 `yellow / watch`，满足连续性或明确下降/取消条件记为 `red / alert`，缺少可比数据记为 `gray / insufficient_data`。完整阈值和误报排除规则见 [[AI Cycle Data Collection Requirements]]。

## 2026-08-03 Hyperscaler Q2 capex、AI 使用货币化与 RPO 观察

数据截止：2026-08-03 11:22，Asia/Shanghai。

### 摘要

本轮已重新对完整历史和最新可比期间执行四类领先反转检查；出现一个 `yellow / watch` 和一个 `red / alert`。黄色项是 `Backlog / RPO`：Microsoft Commercial RPO headline 同比增速降至 +84%，较此前 OpenAI 大单拉动的高位明显降温，但 ex-OpenAI RPO 仍同比 +25%，且顺序增量来自 frontier labs 以外客户，因此是观察项而非需求反转确认。红色项仍是 `Pipeline 滑坡`：QTS Digital Gateway 项目终止继续触发项目取消规则，性质仍是法律/许可项目风险，不是已确认的 AI 终端需求下滑。`Book-to-bill` 与 `租赁走弱` 为 `green / no_signal`。

### 新增已验证事实

- Microsoft FY2026 Q4 官方披露 AI business annual revenue run rate 超过 700 亿美元、同比增长超过 120%；Microsoft 365 Copilot paid seats 超过 3000 万；GitHub Copilot revenue sequential growth 超过 60%，且 GitHub Copilot 超过 5000 万用户、超过 1000 万 paid users。
- Microsoft Q4 capex 为 410 亿美元，较 Q3 的 319 亿美元继续上升；管理层预计 calendar 2026 capex 约 1750 亿美元，但说明这是 lease-accounting / partner-owned asset 口径变化，不代表底层基础设施投入减少。公司还披露 Q4 新增超过 1GW capacity，FY2026 新增超过 2GW。
- Microsoft Commercial RPO 为 6780 亿美元、同比 +84%；管理层同时披露 ex-OpenAI RPO 同比 +25%，并称顺序 RPO 增量全部来自 frontier labs 以外客户。
- Meta Q2 官方披露 capex including finance-lease principal payments 为 310.8 亿美元，2026 capex 指引收窄至 1300-1450 亿美元，较上一中点小幅上调。
- Amazon Q2 官方披露 AWS revenue 为 422.32 亿美元、同比 +36.3%，Q2 property and equipment purchases 为 542.08 亿美元；AP 转述电话会称 Amazon 将 2026 capex 预期上调至 2200 亿美元以上，并称 AWS、chips 和 AI 年化 run-rate 均超过 250 亿美元。
- Alphabet Q2 指标暂以可信媒体转述记录：Gemini app monthly active users 约 9.5 亿，direct API tokens 约 220 亿 / minute，Google Cloud backlog 约 5140 亿美元，2026 capex 约 2000 亿美元。由于本轮未能直接归档官方 transcript / release，置信度暂为中。
- Vertiv Q2 披露相关媒体报道显示供应商质量和部件可得性造成 revenue timing shift。该项是供给/执行瓶颈观察，不是客户释放容量或需求驱动取消。

### 四层增量检查

- 需求侧：Microsoft 的 AI ARR、Copilot paid seats、GitHub Copilot monetization，以及 Alphabet direct API tokens 与 Gemini MAU，均支持使用量和部分商业化继续扩张；但主需求指标仍受口径限制，因为 Alphabet 与 Amazon 多项 AI 指标尚未拆出应用/API 收入。
- Capex 侧：Microsoft、Meta、Amazon 与 Alphabet 的 Q2 / 2026 capex 证据整体仍上行或维持高位。Microsoft calendar 2026 capex 表述下降是会计口径变动，不应直接解读为投资收缩。
- 供给侧：TSMC、Micron、OpenAI/Broadcom、Amazon chips 和 hyperscaler 自建 capacity 仍显示供给响应加强；最需要跟踪的是实际出货、上线、利用率和单位经济性，而不是仅看远期 GW 数字。
- 电力与机房交付：Microsoft 新增 GW 与 datacenter deployment 是扩张基线；Vertiv 的 revenue timing shift 提示部件供应和质量风险可能影响交付节奏，但尚未达到项目级 slippage 证据门槛。

### 反转预警仪表盘

| 信号 | 当前等级 | 本轮证据 | 覆盖 / 置信度 | 下一步 |
|---|---|---|---|---|
| Book-to-bill | `green / no_signal` | 未发现新增来源披露直接可比 book-to-bill 低于 1；Eaton Electrical 最新覆盖值仍为 1.2。Microsoft 新增 capacity、hyperscaler capex、Amazon P&E 和 Vertiv timing shift 都不是设备订单/收入比率 | 行业局部 / 高 | 补 Q2 2026 Eaton、Vertiv、Schneider Electric、ABB 与承包商直接可比比率 |
| Backlog / RPO | `yellow / watch` | Microsoft Commercial RPO headline 增速降至 +84%，较此前 OpenAI 大单拉动的高位降温；但 ex-OpenAI RPO +25%，顺序增量来自 frontier labs 以外客户。Alphabet Cloud backlog reportedly 升至 5140 亿美元，Oracle、Micron 和 Digital Realty 历史基线仍扩张 | 跨 cloud / backlog 多公司，部分二级来源 / 中高 | 下季逐项比较 Microsoft ex-OpenAI RPO、Google Cloud backlog、Oracle RPO、Digital Realty signed-not-commenced backlog 与收入增速 |
| 租赁走弱 | `green / no_signal` | 未确认撤租、缩租、释放预留容量或需求驱动 downsizing。Digital Realty record signed-not-commenced backlog、Applied Digital 和 Meta/Reliance 租赁基线仍偏扩张；Microsoft 本季新增超过 1GW capacity | 数据中心运营商与 hyperscaler 交付局部 / 中高 | 分开跟踪新签租赁、起租、signed-not-commenced backlog、预租率、renewal spread 和取消披露 |
| Pipeline 滑坡 | `red / alert` | QTS Digital Gateway 项目终止仍触发项目取消红色规则。Microsoft Q4 新增 1GW+ capacity 与 31 个国家 datacenter additions 是交付扩张证据；Vertiv timing shift 是执行风险观察，但缺少项目级承诺日期后移 | 项目级证据 / 中 | 确认 QTS 客户或替代 campus；为 Vertiv 暴露项目、Camellia、Ohio、OpenAI/NVIDIA 与 OpenAI/Broadcom 建立承诺 vs 实际节点 |

### 周期判断

**已验证事实：**

- Microsoft 官方披露 AI revenue run-rate、Copilot paid seats、GitHub Copilot monetization、capex 和 physical capacity 同时扩张。
- Meta 与 Amazon 的 Q2 capital spending 继续大幅高于去年同期；Alphabet 2026 capex 与 backlog 也据媒体转述继续上调。
- 四类领先反转检查已全部执行；本轮 `Backlog / RPO` 为 `yellow / watch`，`Pipeline 滑坡` 为 `red / alert`，其余两项为 `green / no_signal`。

**合理推断：**

- 当前周期仍更像“扩张中段 / 产能追赶”，不是广泛需求反转。需求侧商业化证据比上轮更强，capex 侧并未出现可验证削减。
- 最可能的下一处瓶颈仍在电力/并网、许可、部件交付质量、先进封装/HBM 兑现和大规模 capacity 转收入速度。

**不确定项：**

- Alphabet 和 Amazon 的部分 AI run-rate、capex guidance 与 API 使用指标暂依赖可信媒体/电话会转述，需要后续补官方 transcript 或 filing。
- Microsoft headline RPO 降温是否只是 OpenAI 大单 timing / lapping，还是广义 backlog 增速见顶的早期信号，需要至少下一个可比期间验证；不得用 ex-OpenAI 稳定来忽略 headline 降温，也不得把单期 headline 降温升级为 red。

## 2026-07-27 TSMC capex 上调、Digital Realty 租赁强度与远期电力基线

数据截止：2026-07-27 16:40，Asia/Shanghai。

### 摘要

本轮已重新对完整历史和最新可比期间执行四类领先反转检查；仍有一个 `red / alert`：`Pipeline 滑坡`。红色项延续自 QTS Digital Gateway 项目终止，性质仍是项目级法律/许可风险，并非已确认的 AI 终端需求下滑或客户释放容量。本轮新增 TSMC 2026 capex 指引上调至 600-640 亿美元、Digital Realty record signed-not-commenced backlog、Project Camellia 3.2GW 和 DOE/SoftBank Ohio 10GW 电力基线，均偏扩张或建立远期交付基线；`Book-to-bill`、`Backlog / RPO` 和 `租赁走弱` 为 `green / no_signal`。

### 新增已验证事实

- TSMC 2Q26 官方电话会披露季度收入 402 亿美元，HPC 平台占收入 66% 且顺增 20%；管理层将 2026 年资本预算从 520-560 亿美元上调至 600-640 亿美元。该项是 foundry/advanced packaging 供给侧扩张，不是终端 AI 应用收入，也不是 hyperscaler PP&E。
- Digital Realty 官方披露 Q2 bookings 为 3.07 亿美元 annualized GAAP base rent（100% share）、对应 129.8MW signed capacity；signed-not-commenced backlog 升至 record 19 亿美元，平均起租滞后 20 个月，并将 2026 net development capex 指引上调至 42.5-47.5 亿美元。
- OpenAI 披露 Project Camellia in Effingham County, Georgia 将由 Georgia Power 支持 3.2GW planned capacity，预计 2028-2032 年分阶段供电。该事实是远期项目与电力基线，长交付周期本身不是 pipeline slippage。
- DOE 2026-03-20 官方公告补入 Ohio / SoftBank 10GW AI data center power strategy 历史基线，包括 9.2GW gas-fired generation 与 800MW 其他能源组合；该项用于完善 pipeline 监控，不代表本轮新签约。
- Bloomberg Linea 报道 OpenAI Codex 与 ChatGPT Work 合计用户超过 1000 万、较 7 月初近乎翻倍。由于未披露付费比例、活跃窗口、产品拆分或收入，本轮仅作为低至中等置信度的使用量参考。

### 四层增量检查

- 需求侧：OpenAI 工作代理用户数若属实，说明 agentic work 使用扩张，但缺少 AI 应用/API 收入、付费席位、价格和留存口径；主需求指标本轮不能判定新一轮收入加速。
- Capex 侧：未确认 Microsoft、Alphabet、Amazon、Meta 或 Oracle 新一季 PP&E / productive assets 事实。TSMC 与 Digital Realty 的 capex 指引分别属于供给侧和机房运营商开发 capex，不可与云厂商 capex 相加。
- 供给侧：TSMC 上调 capex 且 HPC 占比提升，说明先进制程、封装和 HPC 产能响应仍在加强；这降低了“供给不跟进”的担忧，但也把未来监控重点推向利用率和回报周期。
- 电力与机房交付：Digital Realty record backlog 和 Project Camellia / Ohio 远期电力基线显示租赁与电力 pipeline 仍在扩张；QTS Digital Gateway 取消仍提示许可、诉讼、社区阻力可以让项目级 pipeline 归零。

### 反转预警仪表盘

| 信号 | 当前等级 | 本轮证据 | 覆盖 / 置信度 | 下一步 |
|---|---|---|---|---|
| Book-to-bill | `green / no_signal` | 未发现电力或机房交付公司披露直接可比 book-to-bill 低于 1；Eaton Electrical 最新覆盖值仍为 1.2。Digital Realty、TSMC、OpenAI 与 DOE 新事实都不是设备订单/收入比率 | 行业局部 / 高 | 补 Q2 2026 Eaton、Vertiv、Schneider Electric、ABB 和承包商可比比率，避免把局部覆盖泛化 |
| Backlog / RPO | `green / no_signal` | Digital Realty signed-not-commenced backlog 达 record 19 亿美元；TSMC 上调 capex 至 600-640 亿美元；Oracle RPO 与 Micron SCA RPO 历史基线仍扩张。未见最新覆盖样本满足减速规则 | 跨供给与交付多公司、仍非全覆盖 / 中高 | 用 Q2 披露补 backlog/RPO 增速，并与收入增速比较，区分正常交付转化与新增订单不足 |
| 租赁走弱 | `green / no_signal` | Digital Realty Q2 bookings 为 3.07 亿美元、129.8MW，低于 Q1 异常大单但为公司历史第二高季度；signed-not-commenced backlog 创新高且 7 月仍有 hyperscale / investment-grade 租赁披露 | 数据中心运营商局部 / 中高 | 连续跟踪 Q3/Q4 bookings、renewal spread、价格、预租率和 signed-not-commenced backlog |
| Pipeline 滑坡 | `red / alert` | QTS Digital Gateway 项目终止仍触发项目取消红色规则；Project Camellia 3.2GW 与 Ohio 10GW 是远期基线，不是后移证据。当前红色项是法律/许可项目风险，不是广泛 AI 需求反转 | 项目级证据 / 中 | 确认 QTS 是否有替代 campus 或客户迁移；为 Camellia/Ohio 建立送电、许可、融资、客户与投运节点 |

### 周期判断

**已验证事实：**

- TSMC 2Q26 收入、HPC 占比与 capex 上调直接显示半导体供给链仍在为 AI/HPC 需求扩产。
- Digital Realty Q2 租赁与 record signed-not-commenced backlog 未显示租赁走弱，且 net development capex 指引上调说明机房运营商仍在加大交付投入。
- OpenAI Project Camellia 与 DOE/SoftBank Ohio 把 AI 数据中心电力 pipeline 推向多 GW、跨多年交付；这些是未来监控基线，不是当前已投产容量。
- 四类领先反转检查已全部执行；截至本轮，唯一 `red / alert` 仍是项目级 pipeline 取消风险。

**合理推断：**

- 当前周期仍更像“扩张中段 / 产能追赶”，不是订单全面见顶。新增证据把瓶颈进一步指向先进制程/封装扩产兑现、机房送电、许可、社区接受度和开发 capex 消化。
- Digital Realty Q2 bookings 低于 Q1 不应单独判为租赁走弱，因为 Q1 是异常大单，Q2 仍是高位且 backlog 创纪录；后续若连续两季新签、价格或 backlog 共同走弱，才需要升级。

**不确定项：**

- OpenAI 工作代理用户数来自二级媒体，缺少收入、付费、活跃定义和产品拆分，不能替代主需求收入指标。
- Project Camellia 3.2GW 与 Ohio 10GW 的实际客户、融资、许可、设备、并网和投运节点仍需逐项验证；远期交付计划不能直接视为延期。

## 2026-07-06 Micron 供应强度、Digital Realty 租赁与 QTS 项目取消

数据截止：2026-07-06 03:13，Asia/Shanghai。

### 摘要

本轮已重新对完整历史和最新可比期间执行四类领先反转检查；出现一个 `red / alert`：`Pipeline 滑坡`。触发原因是 QTS 终止 Prince William Digital Gateway 项目，属于项目取消和监管/法律执行风险；当前证据不支持把它解释为 AI 终端需求走弱、客户释放容量或融资失败。`Book-to-bill`、`Backlog / RPO` 和 `租赁走弱` 仍为 `green / no_signal`。Digital Realty 288MW fully leased Northern Virginia portfolio 和 Micron strategic customer agreement RPO 反而强化租赁与供应链订单可见性。

### 新增已验证事实

- Micron FQ3 2026 官方披露季度收入 414.56 亿美元，Cloud Memory 收入 137.69 亿美元，Core Data Center 收入 115.24 亿美元；净资本开支 71 亿美元。该项说明 AI/data-center memory 供应吞吐和资本投入继续上行，但不是云厂商 capex。
- Micron 管理层披露 16 份 defined-price strategic customer agreements，剩余履约义务超过 50 亿美元，并称 HBM4 仍计划在 2026 自然年为 lead customer platform 开始高量出货。该事实提高 HBM 供给路线图和客户可见性置信度。
- Digital Realty 官方披露将收购 Blackstone 在三座 Northern Virginia hyperscale data centers 的 80% 权益；组合 100% share 为 288MW IT capacity，fully leased，初始租期 15 年，年租金 escalator 为 3.6%，两座设施预计 2027 年上半年稳定，第三座预计 2028 年上半年稳定。
- Data Center Dynamics 转述 Bloomberg 与法律进程称，QTS 撤回最终法律上诉并终止 Prince William Digital Gateway 项目。该项目取消触发 pipeline `red / alert`，但原因是 rezoning litigation / community opposition，不是已确认需求反转。

### 四层增量检查

- 需求侧：未确认到新的高质量 AI 应用/API 收入、付费席位、付费活跃或价格披露；因此主需求指标本轮不能判定加速，只能维持“无新增可比收入证据”。
- Capex 侧：没有新增 hyperscaler 季度 PP&E / productive assets 数据。Micron 的 71 亿美元净资本开支属于供应侧 memory producer capex，Digital Realty 的 78 亿美元是 portfolio value，不得与云厂商 capex 相加。
- 供给侧：Micron 数据中心 memory 收入、SCA RPO 和 HBM4 高量出货目标共同显示 HBM/DRAM 供给响应继续增强，但管理层仍提示 memory 和 storage 供应紧张可能延续到 2027 年以后。
- 电力与机房交付：Digital Realty 288MW fully leased 组合是租赁强势基线；QTS Digital Gateway 终止说明 Northern Virginia entitlement / legal risk 能直接取消 pipeline，是本轮最重要的交付层风险。

### 反转预警仪表盘

| 信号 | 当前等级 | 本轮证据 | 覆盖 / 置信度 | 下一步 |
|---|---|---|---|---|
| Book-to-bill | `green / no_signal` | 未发现已覆盖电力设备或交付公司披露 book-to-bill 低于 1；Eaton Electrical 最新直接可比比率仍为 1.2。Micron、Digital Realty 和 QTS 新事实都不是 book-to-bill 指标 | 行业局部 / 高 | 继续补齐 Vertiv、Schneider Electric、ABB 与承包商的直接可比比率 |
| Backlog / RPO | `green / no_signal` | Micron SCA RPO 超过 50 亿美元；Digital Realty 288MW 组合 fully leased；Oracle RPO 和交付链 backlog 历史基线仍为正。未见最新可比期间满足减速规则 | 跨供给与交付多公司、仍非全覆盖 / 中高 | 随下一轮季度披露补新增订单、RPO 和 backlog 增速，测试是否较前期下降至少 10 个百分点 |
| 租赁走弱 | `green / no_signal` | Digital Realty 288MW Northern Virginia 组合 fully leased 且租期 15 年；未发现撤租、缩租、释放预留容量或需求驱动 downsizing。QTS 是项目 entitlement 取消，不是客户 lease cancellation | 多公司、官方与中等置信度二级来源 / 中高 | 分开跟踪新签租赁、起租、signed-not-commenced backlog、价格和项目权属/许可风险 |
| Pipeline 滑坡 | `red / alert` | QTS 终止 Digital Gateway 项目，属于项目取消，触发红色规则；原因是法律/社区反对和 rezoning 风险，不是已确认需求走弱。Digital Realty 与 Micron 同期证据仍偏扩张 | 项目级证据 / 中 | 确认 QTS 是否把客户需求迁移到其他 campus，跟踪 Northern Virginia 替代容量、许可诉讼和实际送电/投运节点 |

### 周期判断

**已验证事实：**

- Micron FQ3 2026 数据显示数据中心 memory 收入与资本投入继续快速扩张，且 strategic customer agreements 提供至少 50 亿美元 RPO 可见性。
- Digital Realty 的 288MW fully leased Northern Virginia 组合说明核心市场 hyperscale 租赁需求仍强；这与 QTS 项目取消形成“需求仍强、许可/交付受限”的错配。
- QTS Digital Gateway 项目终止是本轮唯一 `red / alert`，性质是项目取消和监管/法律风险，不是需求侧 revenue、RPO 或租赁指标下滑。

**合理推断：**

- 当前周期仍更像“扩张中段 / 产能追赶”，但风险重心进一步从 GPU/HBM 可得性转向机房权属、许可、并网、社区阻力和项目可交付性。
- 主需求指标本轮没有新增官方收入披露，不能据此上调需求强度；不过租赁与供应侧客户承诺仍没有给出广泛需求反转证据。

**不确定项：**

- QTS 项目是否已有明确 AI 客户、预租或替代站点安排尚未从公司原始披露确认；因此不能把项目终止量化为客户需求损失。
- Micron SCA RPO 的产品结构、客户集中度和交付时间未完整披露；HBM4 2026 高量出货目标仍需后续实际量产、认证和收入验证。

## 2026-06-29 OpenAI agent demand、10GW 自研加速器与印度机房基线

数据截止：2026-06-29 10:26，Asia/Shanghai。

### 摘要

本轮已重新对完整历史和最新可比期间执行四类领先反转检查；没有 `yellow` 或 `red` 告警。`Book-to-bill`、`Backlog / RPO` 和 `租赁走弱` 仍为 `green / no_signal`，`Pipeline 滑坡` 因缺少足够的承诺日期与实际投产对照，继续为 `gray / insufficient_data`。新增事实主要强化 agentic work 需求、OpenAI 自研/合作加速器供给路线图，以及 Meta 印度机房租赁扩张基线，不构成需求反转。

### 新增已验证事实

- OpenAI 披露 Codex 每周活跃用户超过 500 万；韩国 Codex 周活自 2026-02-01 以来增长近 800%。Samsung Electronics 将 ChatGPT Enterprise 和 Codex 部署给韩国全体员工以及全球 DX division 员工，但未披露合同金额、席位数或激活率。
- OpenAI 对 agentic work 的研究样本显示，80.6% 的 sampled individual Codex users 至少有一次任务被估算为相当于超过 30 分钟人类工作，70.2% 超过 1 小时，25.6% 超过 8 小时。该指标说明 agentic work 强度提高，但不是收入。
- OpenAI 与 Broadcom 披露 Jalapeno 自研推理加速器，并称平台将从 2026 年起与 Microsoft 和其他伙伴用于 GW 级数据中心。另补入 OpenAI/Broadcom 2025-10-13 官方 10GW 自研加速器部署目标，计划 2026 年下半年开始、2029 年底前完成。
- 补入 OpenAI/NVIDIA 2025-09-22 官方合作基线：NVIDIA 拟随每 GW 部署逐步向 OpenAI 投资最高 1000 亿美元，合作目标至少 10GW NVIDIA systems，首个 1GW 目标为 2026 年下半年。该项是投资意向和远期部署基线，不是 hyperscaler capex 或已安装 GPU。
- Data Center Dynamics 报道 Meta 与 Reliance 合作，在印度 Gujarat Jamnagar 建设并租赁 168MW AI data center；Meta 同时在印度宣布超过 900MW 清洁能源采购。由于官方页面抓取不稳定，本轮以行业媒体可复核链接计入中等置信度，后续需补原始公告。

### 四层增量检查

- 需求侧：OpenAI Codex 使用量和 Samsung enterprise rollout 支持 agentic work adoption 继续扩张，但没有披露新的 AI 应用/API 收入或合同金额，不能替代主需求指标。
- Capex 侧：OpenAI/NVIDIA 最高 1000 亿美元投资意向与 10GW 部署目标是重大融资/部署基线；它不是 PP&E、客户合同额或云厂商 capex，不能与 Microsoft、Alphabet、Amazon、Meta 或 Oracle capex 直接相加。
- 供给侧：OpenAI/Broadcom Jalapeno 和 10GW 自研加速器目标说明推理侧供给路线继续扩展；目前仍是产品/路线图/远期部署信号，不代表量产出货规模。
- 电力与机房交付：Meta/Reliance 168MW Jamnagar 租赁和印度 900MW+ 清洁能源采购是扩张基线；未披露开业日期，因此不能判断 pipeline 是否延后。

### 反转预警仪表盘

| 信号 | 当前等级 | 本轮证据 | 覆盖 / 置信度 | 下一步 |
|---|---|---|---|---|
| Book-to-bill | `green / no_signal` | 未发现已覆盖电力设备或交付公司披露 book-to-bill 低于 1；Eaton Electrical 最新直接可比比率仍为 1.2，OpenAI 与 Meta 新事实不是订单/收入比率 | 行业局部 / 高 | 继续补齐 Vertiv、Schneider Electric、ABB 与承包商的直接可比比率 |
| Backlog / RPO | `green / no_signal` | Oracle RPO 仍为官方确认的 6380 亿美元、同比 +363%、顺增 850 亿美元；新增 10GW 与 168MW 是远期部署/租赁基线，不显示 backlog/RPO 减速 | 跨 capex 与交付多公司、仍非全覆盖 / 中高 | 随下一轮季度披露补新增订单、RPO 和 backlog 增速，测试是否较前期下降至少 10 个百分点 |
| 租赁走弱 | `green / no_signal` | 未发现释放容量、撤租、缩租或需求驱动 downsizing；Meta/Reliance 168MW Jamnagar 属新增 lease baseline，Applied Digital 1.2GW+ 已签约容量基线不变 | 多公司、部分二级来源 / 中高 | 为 Meta/Reliance 补官方原始公告、开业日期、是否已签 take-or-pay 和起租安排 |
| Pipeline 滑坡 | `gray / insufficient_data` | OpenAI/NVIDIA 10GW、OpenAI/Broadcom 10GW、Jalapeno 2026 起部署和 Meta/Reliance 168MW 均是未来交付基线；缺少“此前承诺日期 vs 实际投产”对照，不能判定后移 | 多项目、历史承诺覆盖不足 / 中低 | 跟踪 OpenAI/NVIDIA 首个 1GW H2 2026、OpenAI/Broadcom 2026-2029、Meta/Reliance 开业日和各项目送电/投产节点 |

### 周期判断

**已验证事实：**

- OpenAI 的 Codex 使用量和 Samsung 企业部署说明 agentic work 从开发者场景继续外溢到大型企业内部流程，但本轮没有新增可比 AI 应用/API 收入披露。
- OpenAI/NVIDIA 与 OpenAI/Broadcom 两条 10GW 级路线图把远期算力供给基线进一步扩大，且都指向 2026 年开始交付或首批部署。
- Meta/Reliance 168MW 印度机房租赁和 900MW+ 清洁能源采购强化了“机房与电力仍在扩张”的证据。
- 四类领先反转检查已全部执行；截至本轮，未确认任何 `yellow` 或 `red` 告警。

**合理推断：**

- 当前周期仍更像“扩张中段 / 产能追赶”，但监控重心正从能否采购 GPU/HBM，进一步转向推理芯片实际量产、GW 级部署兑现、机房送电、租赁起租、利用率和 AI 应用收入变现。

**不确定项：**

- OpenAI/NVIDIA 最高 1000 亿美元是随部署逐步投资的战略意向，不能当作已发生 capex；OpenAI/Broadcom 10GW 和 Jalapeno 也还需要后续量产、装机、功耗和上线验证。
- Meta/Reliance 168MW 目前以 DCD 行业报道记录，需补 Meta 或 Reliance 原始公告；未披露开业日期时，不得把“日期未知”写成 pipeline 滑坡。

## 2026-06-22 历史基线补齐与反转复核

数据截止：2026-06-22 16:12，Asia/Shanghai。

### 新增已验证事实

- 本轮系统复查 2026-06-18 之后可获得的官方增量披露，未确认到高于现有账本质量的新官方需求侧主指标、超大买方 capex 财报更新，或新的广泛需求反转证据。
- 补入 Applied Digital 2026-05-20 官方公告：Polaris Forge 3 获得一笔 300MW 的美国高投资级 hyperscaler 租约，使公司总已签约 critical IT load 超过 1.2GW，初始运营目标为 2027 年 8 月。
- 补入 Micron 2025-06-10 官方公告：Micron 正在生产 36GB 12-high HBM4 样品，并已向多个关键客户出样。该事实用于补齐 HBM4 产品资格历史基线，属于供给准备度信号，不代表量产出货规模。

### 四层增量检查

- 需求侧：截至 2026-06-22，未确认到高于现有 canonical 记录质量的新官方 AI 应用收入、API 收入、付费席位、付费活跃或续费扩容披露。
- Capex 侧：未确认到 Microsoft、Alphabet、Amazon、Meta、Oracle 或其他主要 AI 基础设施买方在 2026-06-18 之后发布的新财报级资本开支更新。
- 供给侧：没有比现有 HBM、GPU、设备与封装记录更高质量的新官方量产/出货数字；本轮主要是回补 Micron HBM4 出样里程碑，改善产品时间线。
- 电力与机房交付：新增 Applied Digital 1.2GW 已签约容量基线，但未确认到新的官方取消、缩租、释放容量或需求驱动延期披露。

### 反转预警仪表盘

本轮已重新对完整历史和最新可比期间执行四类领先反转检查。当前没有 `yellow` 或 `red` 项；`Book-to-bill`、`Backlog / RPO` 和 `租赁走弱` 为 `green`，`Pipeline 滑坡` 仍为 `gray`。新增 Applied Digital 与 Micron 事实都用于改善历史基线和供给时间线，不构成需求反转。

| 信号 | 当前等级 | 本轮证据 | 覆盖 / 置信度 | 下一步 |
|---|---|---|---|---|
| Book-to-bill | `green / no_signal` | Eaton 电气最新直接可比比率仍为 1.2；补查到 Vertiv Q4 2025 官方 book-to-bill 为 2.9x，未见已覆盖公司披露 sub-1 比率 | 行业局部 / 高 | 继续补齐 Schneider、ABB 与承包商可比比率，降低对单一公司的依赖 |
| Backlog / RPO | `green / no_signal` | Oracle RPO 官方口径仍为 6380 亿美元、同比 +363%、顺增 850 亿美元；EMCOR、Quanta 等前瞻指标继续扩张；Applied Digital 1.2GW 已签约容量是扩张基线，不是 backlog 转弱 | 跨 capex 与交付多公司、仍非全覆盖 / 中高 | 扩充更多前一季度 backlog/RPO 增速，以更早发现至少 10 个百分点减速 |
| 租赁走弱 | `green / no_signal` | 未发现释放容量、撤租、缩租或需求驱动的 lease pullback；Applied Digital 300MW Polaris Forge 3 租约反而把已签约容量抬到 1.2GW+ | 多公司、最新披露 / 高 | 分开跟踪新签租赁、起租、signed-not-commenced backlog 和价格 |
| Pipeline 滑坡 | `gray / insufficient_data` | Polaris Forge 3 的 2027 年 8 月初始运营目标提供了新基线，但多数项目仍缺少“此前承诺日期 vs 实际投产日期”的连续对照，不能把远期交付直接判成滑坡 | 多项目、历史承诺覆盖不足 / 中低 | 继续为主要项目补齐送电、开工、起租和投运承诺节点，并给每次变动标因 |

### 周期判断

**已验证事实：**

- 截至 2026-06-22，本轮没有出现新的高质量官方需求反转证据，也没有出现新的 hyperscaler capex 降温披露。
- Applied Digital 的新增历史基线强化了“已签约容量继续扩张、交付周期拉长但未见需求取消”的判断。
- Micron 的 HBM4 出样历史里程碑补齐后，HBM 路线图的证据链更完整：2025 年客户资格、2026 年 Micron COMPUTEX 产品更新、以及 Samsung 2026 年量产/送样进展分别对应不同供给阶段。
- 四类领先反转检查已全部执行；截至本轮，未确认任何 `yellow` 或 `red` 告警。

**合理推断：**

- 周期仍更像“扩张中段 / 产能追赶”，而不是“订单普遍见顶”。当前更需要盯住的是利用率、租赁价格、GPU provider 合同转收入速度，以及电力/施工节点是否开始从供给约束演变成客户侧释放容量。

**不确定项：**

- Book-to-bill 的直接可比覆盖仍不够广；虽未出现 sub-1，但行业级判断仍以 `partial coverage` 为宜。
- Pipeline 滑坡依然缺少足够的承诺里程碑历史，不能因为交付期拉长、2027-2028 投运或融资安排存在，就直接升级成需求反转。

## 2026-06-18 GPU 集群规模更新

数据截止：2026-06-18 10:51，Asia/Shanghai。

### 新增已验证事实

- 新增 [[gpu-clusters.csv]]，用于单独跟踪 GPU 集群、云算力提供商 GPU fleet、H100 等效算力和已公告未来部署，避免把 GPU 数量混入美元 capex 或电力 MW 口径。
- xAI 官方 Colossus 页面披露该训练集群为 200,000 块 NVIDIA H100 GPU。该项计入当前可核验物理 GPU 下限。
- CoreWeave SEC S-1 披露：截至 2024-12-31，其 32 个 active purpose-built data centers 运行超过 250,000 块 GPU，2022 年为超过 17,000，2023 年为超过 53,000。该项计入当前可核验物理 GPU 下限。
- Meta 管理层官方账号于 2024-01-18 披露目标：2024 年底约 350,000 块 H100，若包括其他 GPU 则接近 600,000 H100 等效算力。该项以管理层目标口径计入当前披露下限，并在物理 GPU 与 H100 等效口径中分开处理。
- Tesla Q1 2026 投资者材料披露：Texas Cortex 1 AI training compute 为 `>100k H100e` 且状态为 production；Cortex 2 为 `>130k H100e` early ramp。Cortex 1 计入当前 GPU/H100e 披露下限，不计入物理 GPU 下限；Cortex 2 只作为 forward pipeline。
- Amazon 官方 Q1 2026 业绩披露过去 12 个月落地超过 210 万颗 AI chips，其中超过一半为 Trainium，并宣布自 2026 年起部署超过 100 万块 NVIDIA GPU。210 万颗 AI chips 不计入当前 GPU 总量；100 万块 NVIDIA GPU 只计入 forward pipeline。
- Oracle 官方 Zettascale10 公告称初始集群目标最高 800,000 块 NVIDIA GPU；Together AI / Hypertec 公告 36,000 块 NVIDIA Blackwell GPU GB200 NVL72 cluster 自 2025 Q1 开始。二者均作为 forward / under-deployment pipeline，不计入当前已投产总量。

### 当前总数与增速

- **当前可核验物理 GPU 披露下限：>=800,000 块**，由 xAI 200,000、CoreWeave 250,000、Meta 350,000 相加得到。该数不是全球真实存量，只是公开来源可核验下限；Microsoft、Google、OpenAI、Anthropic、Apple、字节、腾讯、阿里、主权 AI 和大量托管客户未披露完整 fleet，实际全球规模显著更高。
- **当前披露 GPU / H100e 等效下限：>=1,150,000 块或等效单位**，用 Meta 600,000 H100 等效替代其 350,000 物理 H100，并加入 xAI 200,000、CoreWeave 250,000 与 Tesla Cortex 1 的 100,000 H100e 下限。该口径混合物理 GPU 与等效算力，适合观察算力供给强度，不适合当作装机 GPU 颗数。
- **当前 + 已公告未来 GPU/H100e pipeline 披露下限：>=3,116,000 块或等效单位**，在当前披露 GPU/H100e 下限上加入 Tesla Cortex 2 130,000、Amazon 未来 NVIDIA GPU 1,000,000、Oracle Zettascale10 800,000、Together AI 36,000。该口径包含未来交付，不可视为当前存量；AWS 210 万+ mixed AI chips 只作为供给背景，不计入该总数。
- CoreWeave 是最清晰的增速样本：GPU fleet 从 2022 年超过 17,000 增至 2023 年超过 53,000，再到 2024 年超过 250,000；按下限计算，2023 年同比至少 +211.8%，2024 年同比至少 +371.7%，两年累计至少 +1,370.6%。
- xAI Colossus 与 Tesla Cortex 的证据显示单一训练集群和单一企业内部训练平台已经进入 10 万至 20 万 GPU / H100e 级别；Meta 的披露显示 hyperscaler 自建 fleet 已进入数十万 H100、约 60 万 H100 等效口径。

### 口径约束

- 不把 Amazon 210 万颗 AI chips 直接加进 GPU 总数，因为官方明确其中超过一半为 Trainium，且未披露已安装 NVIDIA GPU 颗数。
- 不把 Oracle Zettascale10、Amazon 未来 NVIDIA GPU 和 Together AI GB200 cluster 加入当前总量，因为它们是未来部署、目标上限或 under-deployment 信息。
- 不把客户集群与云供应商 fleet 强行相加，除非来源能证明不是同一批 GPU 托管关系；当前下限仍可能存在未识别重叠，但已优先选择公司自有 / 自营 fleet 或单一官方集群披露。
- `gpu-clusters.csv` 的目标是监控算力供给上线速度和潜在产能过剩风险，不替代需求侧收入、租赁、RPO、book-to-bill 或项目交付节点。

### 反转预警仪表盘

本轮已重新对完整历史和最新可比期间执行四类领先反转检查。当前没有 `yellow` 或 `red` 项；`book-to-bill`、`backlog/RPO` 和 `租赁走弱` 为 `green`，`pipeline 滑坡` 因历史承诺日期覆盖仍不足而为 `gray`。新增 GPU 集群规模是供给上线证据，不等同于需求反转。

| 信号 | 当前等级 | 本轮证据 | 覆盖 / 置信度 | 下一步 |
|---|---|---|---|---|
| Book-to-bill 低于 1 | `green / no_signal` | Eaton 电气最新可比比率仍为 1.2，未低于 1；新增 GPU 集群数据不是设备订单 book-to-bill 指标 | 行业局部覆盖 / 高 | 补齐 Vertiv、Schneider、ABB 与承包商的直接可比比率，避免用 GPU fleet 增长替代订单指标 |
| Backlog / RPO 减速 | `green / no_signal` | Oracle RPO 官方确认 6380 亿美元、同比 +363%、顺增 850 亿美元；GPU 集群披露显示算力上线而非 backlog 减速 | 跨 capex 与交付多公司、仍非全覆盖 / 中高 | 扩充更多前一季度 backlog/RPO 增速，并跟踪 GPU provider 合同容量是否转化为收入或闲置 |
| 租赁走弱 | `green / no_signal` | Equinix、Digital Realty、Applied Digital 最新披露未显示租赁走弱；xAI、CoreWeave、Meta、Tesla 的集群数据更接近扩张信号，而非释放容量 | 多公司、最新披露 / 高 | 分开跟踪新签租赁、已预留算力、起租、价格和 signed-not-commenced backlog |
| Pipeline 滑坡 | `gray / insufficient_data` | AWS 未来 100 万+ NVIDIA GPU、Oracle up to 800,000 GPU 和 Together 36,000 GB200 都是未来部署基线；缺少承诺日期与实际投产日期对照，不能判断后移 | 多项目、历史里程碑覆盖不足 / 中低 | 为重点 GPU 集群补齐公告日期、承诺上线日期、实际投产日期、电力到位和客户归属，区分供给/执行延迟与需求/信用问题 |

### 周期判断

**已验证事实：**

- 公开可核验来源已经足以证明 AI GPU 集群规模进入几十万 GPU 单位：xAI 单一训练集群 200,000 H100、CoreWeave 自营 fleet 超过 250,000 GPU、Meta 管理层目标 350,000 H100 / 600,000 H100 等效、Tesla Cortex 1 超过 100,000 H100e。
- 公开披露的当前物理 GPU 下限为 800,000；披露的当前 GPU/H100e 等效下限为 1,150,000；包含未来部署但排除 AWS mixed AI chips 的 GPU/H100e pipeline 下限为 3,116,000。
- 四类领先反转检查已全部执行；截至本轮，未确认任何 `yellow` 或 `red` 告警。

**合理推断：**

- GPU 供给的上线速度正在从“采购订单”转为“实际集群规模”证据，说明供给响应仍在加速，未来更重要的风险将从“能否买到 GPU”转向“GPU 利用率、客户付费需求、推理毛利率和电力/折旧消化能力”。
- 当前证据仍支持“扩张中段 / 产能追赶期”，但 GPU/H100e 等效下限已达到百万级，后续需要更早监控是否出现利用率、租赁价格、二级市场 GPU 价格或 provider RPO 的同步走弱。

**不确定项：**

- 大型 hyperscaler、模型公司和中国互联网公司的真实 GPU fleet 大多未完整披露；因此当前总数是公开披露下限，不是全球存量估算。
- Meta 的 350,000 H100 / 600,000 H100 等效是 2024 年初管理层目标，不是审计后的当前 installed count；Tesla 的 H100e 是等效算力，不等同于物理 GPU 颗数。
- AWS、Oracle、Together 的未来 GPU 部署可能与云客户托管需求重叠；未确认客户归属前，不应把 pipeline 简单视为净新增全球需求。

## 2026-06-15 每日更新

数据截止：2026-06-15 10:30，Asia/Shanghai。

### 新增已验证事实

- Oracle 官方 FY2026 Q4 业绩披露确认：截至 2026-05-31，remaining performance obligations 为 6380 亿美元，同比增长 363%，较 FY2026 Q3 末的 5530 亿美元顺增 850 亿美元。
- 同一份 Oracle 官方披露确认：FY2027 预计通过债务和股权融资筹集约 400 亿美元支持扩张，其中包含此前已宣布的 200 亿美元 ATM 增发。
- 依据 Oracle 官方披露的 FY2026 经营现金流 320 亿美元和自由现金流负 237 亿美元，可透明推算 FY2026 资本开支约 557 亿美元，替代 2026-06-11 的媒体交叉转述口径。
- Applied Digital 官方披露新增 5.5 亿美元上限的循环信贷安排，其中 3.5 亿美元为已承诺额度，已于 2026-05-29 生效；管理层明确用途是 pre-lease / post-lease 开发和营运资金，而不是应对客户撤单。

### 其余三层增量检查

- 需求侧：自 2026-06-11 数据截止后，未确认到高于现有账本质量的新官方 AI 应用/API 收入、付费席位或活跃度披露。
- 半导体供给：未确认到比现有 canonical 记录更高质量的新官方量产、出货、扩产或约束缓解披露。
- 电力与机房交付：除 Applied Digital 融资灵活性增强外，未确认到新的官方取消、缩租、释放容量或需求驱动延期信号。

### 反转预警仪表盘

本轮已重新对完整历史和最新可比期间执行四类领先反转检查。当前没有 `yellow` 或 `red` 项；`book-to-bill`、`backlog/RPO` 和 `租赁走弱` 为 `green`，`pipeline 滑坡` 因历史承诺日期覆盖仍不足而为 `gray`。

| 信号 | 当前等级 | 本轮证据 | 覆盖 / 置信度 | 下一步 |
|---|---|---|---|---|
| Book-to-bill 低于 1 | `green / no_signal` | Eaton 电气最新可比比率仍为 1.2，未低于 1；未发现新增公司披露 sub-1 比率 | 行业局部覆盖 / 高 | 继续补齐 Vertiv、Schneider、ABB 与承包商的直接可比比率 |
| Backlog / RPO 减速 | `green / no_signal` | Oracle RPO 官方确认较 FY2026 Q3 顺增 850 亿美元且同比 +363%；EMCOR RPO +32.9% 仍高于收入增速；Quanta backlog/RPO 继续扩张 | 跨 capex 与交付多公司、仍非全覆盖 / 中高 | 扩充更多前一季度 backlog/RPO 增速，监控后续是否出现至少 10 个百分点减速 |
| 租赁走弱 | `green / no_signal` | Equinix 仍是创纪录 Q1 bookings/backlog，Digital Realty 的 signed-not-commenced backlog 仍强，Applied Digital 新增 210MW 长租约且新增循环信贷支持开发 | 多公司、最新披露 / 高 | 分开跟踪新签租赁、起租、预租率、价格和 signed-not-commenced backlog |
| Pipeline 滑坡 | `gray / insufficient_data` | 已有 2028 交付、19 个月起租间隔、Google 能源投运节点和 Meta 快速部署等基线，但多数项目缺少此前承诺日期，不能把长交期或融资需求直接当作滑坡 | 多项目、历史里程碑覆盖不足 / 中低 | 为重点项目补齐此前承诺的 MW、送电、开工和交付日期，并区分供给/执行问题与需求/信用问题 |

### 周期判断

**已验证事实：**

- Oracle 官方业绩把基础设施需求与融资强度的证据质量从中等提升到高：RPO、FY2027 外部融资需求和 FY2026 capex 实际值都支持 OCI 扩张仍在加速，而不是放缓。
- Applied Digital 的新循环信贷增强了开发资金弹性，现有信息更接近“为扩张补弹药”，而不是“因订单走弱被动找钱”。
- 四类领先反转检查已全部执行；截至本轮，未确认任何 `yellow` 或 `red` 告警。

**合理推断：**

- 主需求指标没有新增官方上修，但也没有新增走弱证据；当前仍是“终端需求已验证、基础设施继续前置、物理交付约束仍在”的扩张中段。
- 最新瓶颈更集中在电力、施工、交付节奏和融资执行，而不是租赁突然转弱或订单集中取消。

**不确定项：**

- Oracle FY2027 gross capex 最高约 950 亿美元、净资本开支约 700 亿美元的口径，当前在账本里仍主要依赖 2026-06-11 的可信媒体交叉转述，尚未在本轮环境中拿到同等清晰的官方 call 文本。
- `pipeline slippage` 仍缺少足够的历史承诺节点，暂不能把“交付到 2028 年”或“新增融资”直接升级为需求反转信号。

## 2026-06-11 每日更新

数据截止：2026-06-11 11:07，Asia/Shanghai。

### 新增中等置信度事实

- 经 MarketWatch、Wall Street Journal 和 Investor's Business Daily 对 Oracle 2026-06-10 财报与电话会的交叉转述，Oracle FY2026 资本开支约 556.6 亿美元。
- 同一组来源显示，Oracle 预计 FY2027 gross capex 最多约 950 亿美元，净资本开支约 700 亿美元，并计划约 400 亿美元外部融资支持 OCI 扩张。
- 同一组来源还显示，Oracle 截至 2026-05-31 的 remaining performance obligations 约 6380 亿美元，同比增长约 363%；OCI 收入约 58 亿美元，同比增长约 93%。

以上数据尚待官方 10-K、8-K 或财报新闻稿原文复核，因此本次写入 `capex.csv` 时统一标记为中等置信度。

### 其余三层增量检查

- 需求侧：本轮未确认到高于 2026-06-10 账本质量的新官方披露。
- 半导体供给：本轮未确认到新的官方量产、出货或扩产披露，结论维持不变。
- 电力与机房交付：本轮未确认到较 2026-06-10 更强的新订单、backlog、租赁或取消信号。

### 反转预警仪表盘

本轮已对 2026-06-06 定义的四类领先反转信号执行结构化检查。当前没有 `yellow` 或 `red` 项；book-to-bill 与租赁为 `green`，backlog/RPO 减速与 pipeline 滑坡因缺少前一可比期间而为 `gray`。数据不足不等于没有风险。

| 信号 | 当前等级 | 本轮证据 | 覆盖 / 置信度 | 下一步 |
|---|---|---|---|---|
| Book-to-bill 低于 1 | `green / no_signal` | Eaton 电气最新 book-to-bill 为 1.2，未低于 1 | 单公司、单期间 / 高 | 补齐前一季度及 Vertiv、Schneider、ABB 可比比率 |
| Backlog / RPO 减速 | `gray / insufficient_data` | EMCOR RPO +32.9%，多家交付企业 backlog 仍正增长；但缺少同一指标上一季度的增速，不能判断是否已经减速 | 多公司、单个可比基线 / 中 | 补齐前一季度增速，并比较下一季度是否下降至少 10 个百分点或低于收入增速 |
| 租赁走弱 | `green / no_signal` | Equinix 报告创纪录第一季度 bookings/backlog；Digital Realty 租赁与 signed-not-commenced backlog 仍强；Applied Digital 新增长租约 | 多公司、最新披露 / 高 | 分别跟踪新签租赁、预租率和 signed-not-commenced backlog 的可比变化 |
| Pipeline 滑坡 | `gray / insufficient_data` | Digital Realty 19 个月平均起租间隔和 Applied Digital 2028 年交付日期只是当前基线；缺少此前承诺日期，不能判断是否后移 | 多项目、缺少历史承诺 / 中低 | 对照此前承诺的 MW、送电和开工日期，区分供给延迟与需求取消 |

### 周期判断

**已验证事实：**

- Oracle 的 AI 基础设施需求并未显示放缓迹象；至少从交叉转述的财报数据看，OCI 收入、RPO 和未来资本开支计划都在继续抬升。
- 截至本轮搜索，需求、半导体供给和电力/机房交付三层没有出现新的高质量反转信号。

**合理推断：**

- 周期尚未从“扩张中段 / 产能追赶期”切换到“广泛见顶”。新增 Oracle 数据反而强化了基础设施买方仍在前置投入的判断。
- 新瓶颈进一步偏向融资、合同执行和交付兑现，而不是单纯的服务器或 GPU 采购意愿不足。

**不确定项：**

- Oracle 今日增量尚未由官方原文复核，尤其是 FY2027 gross capex、净资本开支与 RPO 的精确定义仍需核对财报口径。
- Oracle 的 RPO 中有多少属于 AI 相关 OCI 合同、多少来自非 AI 云工作负载，当前仍不能从二手来源精确拆分。

## 2026-06-10 每日更新

数据截止：2026-06-10 11:30，Asia/Shanghai。本次为修复心跳自动化时区错误后的手动补跑。

### 新增已确认事实

- Applied Digital 为 Delta Forge 2 签署 210MW、15 年期 take-or-pay 租约，基础租期合同收入约 52 亿美元，预计 2028 年第一季度开始运营。
- Applied Digital 当前披露的已签约关键 IT 负载为 1.4GW，已接入电网的公用电力约 2.15GW，五个园区基础租期合同收入约 360 亿美元。
- Applied Digital 为 Polaris Forge 1 第四栋楼的 150MW 建设项目定价 15.9 亿美元高级担保票据。
- Meta 启动 America's Workforce Academy，首年投入 1.15 亿美元，为路易斯安那、俄亥俄、印第安纳和得州的数据中心建设提供带薪培训，并保证合格毕业生就业。

以上均来自公司官方披露。置信度：高。

### 周期判断

**已验证事实：**

- 交付时间延伸至 2028 年的长期租约仍在新增。
- 已进入建设管线的项目正从过桥融资转向长期担保融资。
- 技工短缺已促使 Meta 自建培训与就业输送体系。

**合理推断：**

- 实体建设尚未见顶，租赁、融资和劳动力供给投入仍在扩张。
- 瓶颈正从芯片和电力设备扩展到施工劳动力与执行能力。
- Applied Digital 的融资也揭示了风险边界：即使合同需求强劲，项目仍依赖资本市场融资和按期交付。

**当前证据支持的阶段：**

- 需求侧：强劲扩张。
- 半导体供给：加速追赶。
- 电力与机房交付：持续建设，合同需求已延伸至 2028 年，尚无广泛见顶信号。
- 总体：扩张中段 / 产能追赶期，执行资源和融资的重要性正在上升。

## 2026-06-10 需求侧扩展

新增 [[demand.csv]] 和 [[AI Demand-Side Analysis]]，用于将终端采用与商业化数据同基础设施资本开支分开跟踪。

### 新增已确认需求信号

- OpenAI 披露：截至 2026-03-31，ChatGPT 周活跃用户超过 9 亿，消费者订阅用户超过 5,000 万，付费商业用户超过 900 万，月收入达到 20 亿美元。
- Anthropic 披露：2026 年 5 月年化收入超过 470 亿美元；2 月披露的年化消费超过 100 万美元客户超过 500 家，Claude Code 年化收入超过 25 亿美元。
- Microsoft 披露：AI 业务 ARR 超过 370 亿美元，Microsoft 365 Copilot 付费席位超过 2,000 万，新增席位同比增长 250%。
- Alphabet 披露：Gemini Enterprise 付费月活环比增长 40%，客户直接 API 用量超过每分钟 160 亿 tokens，上季度为 100 亿。
- Menlo Ventures 估计：2025 年美国企业生成式 AI 支出为 370 亿美元，其中应用支出 190 亿美元，基础模型 API 支出 125 亿美元。

### 更新后的周期判断

**已验证事实：**

- 终端需求已经能从订阅、企业席位、API 用量和厂商收入多个维度得到验证，而不再只有基础设施资本开支证据。
- 需求正从按席位付费扩展到按使用量消费。
- 编程已成为重要的商业化场景；按 Menlo 的估计，横向 Copilot 仍是最大的应用类别。

**合理推断：**

- AI 已形成真实的应用需求，但应用商业化仍需快速增长，才能消化正在建设的基础设施产能。
- 更重要的领先指标是付费活跃用户、单用户查询量或 token 用量、续费、席位扩张和 AI 毛利率，而不是免费用户总数。

**数据限制：**

- 大多数企业不披露实际 AI 合同金额。`demand.csv` 中的“席位数 × 官方标价”只能作为低置信度参考，不能视为客户实际支出。

## 2026-06-09 每日更新

数据截止：2026-06-09，Asia/Shanghai。

### 新增事实

今日未确认到超大规模云厂商资本开支调整或电力、机房收入见顶信号。补充三项此前缺失的官方供给侧里程碑：

- Samsung 于 2026-02-12 宣布 HBM4 已量产并向客户商业出货。置信度：高。
- Samsung 于 2026-05-29 宣布已向全球主要客户交付 12 层 HBM4E 样品。置信度：高；送样不等于量产。
- ASE 于 2026-05-26 推出自动化 310mm 面板级封装能力，用于 chiplet、ASIC 与 HBM 的异构集成。产品发布置信度：高；未披露实际产能和利用率。

### 周期判断

**已验证事实：**

- 跟踪范围内三大存储厂商均出现 HBM 供给响应证据：SK hynix 的产能规划、Micron 的资本开支与产品推进，以及 Samsung 的 HBM4 量产和 HBM4E 送样。
- 先进封装供给正在从 TSMC CoWoS 扩展到 OSAT 投资和面板级新工艺，但尚缺少可比产能数据。
- 电力与机房交付指标未变：订单和 backlog 的增速普遍高于收入，尚无广泛下行信号。

**合理推断：**

- HBM 和封装的供给响应正变得更广泛、更可信。
- HBM 技术准备度成为唯一主要瓶颈的概率下降，但尚不能证明合格产量充足。客户认证、良率、封装产能和电力交付仍是相互耦合的约束。

**当前证据支持的阶段：**

- 需求侧：强劲扩张。
- 半导体供给：加速追赶，HBM 产品准备度改善。
- 电力与机房交付：持续建设，尚无广泛见顶信号。
- 总体：扩张中段 / 产能追赶期，暂无证据支持广泛过剩或收入见顶。

## 2026-06-08 每日更新

数据截止：2026-06-08 18:02，Asia/Shanghai。

### 新增中等置信度事实

- Tom's Hardware 援引 Cleanview Energy 的许可文件和卫星图像跟踪称，Meta 已建成或正在建设三个采用帐篷式结构的快速部署数据中心。
- 报道称，Ohio New Albany 项目于 2026 年 4 月开工，近期卫星图像显示相关结构已经完工。
- 同一报道还称 Meta 在该站点使用表后燃气轮机，使算力部署不必完全等待公共电网。

来源：Tom's Hardware / Cleanview Energy，发布日期 2026-06-05。置信度：中；报道引用了许可和卫星图像，但并非 Meta 官方项目公告。

### 周期判断

**已确认或有来源支持的事实：**

- 超大规模云厂商不仅增加资本开支和签署能源协议，Meta 还被报道正在改变实体部署方式以缩短建设周期。

**合理推断：**

- 当前压力点仍不是需求不足，而是建筑、电力、冷却和并网的交付速度。产业正在通过重新设计或绕开传统流程来加快 AI 产能上线。
- 快速部署结构和表后发电支持“实体建设活跃”的判断，也降低了电力与机房供应商近期收入已经见顶的可能性。

**阶段判断不变：**

- 需求侧：强劲扩张。
- 芯片与设备供给：加速追赶。
- 电力与机房交付：持续建设，绕行方案增多。
- 总体：扩张中段 / 产能追赶期；交付瓶颈正在催生非标准建设方式，而非项目广泛收缩。

## 2026-06-07 每日更新

数据截止：2026-06-07 18:01，Asia/Shanghai。

### 新增已确认事实

- Google 与 Intersect 正式宣布在得州 Gray 和 Roberts Counties 建设 Meitner Energy Center。该数据中心将与超过 1GW 的风电、光伏和储能系统同步建设，少部分需求由现场天然气发电提供保障。
- 同一官方公告称，Google 的 Haskell County 数据中心也已开工；其配套的 640MW 光伏和 1.3GWh 储能项目计划于 2026 年 6 月开始运营。

来源：Google 与 Intersect 2026-06-04 官方公告。置信度：高。

### 周期判断

**已验证事实：**

- 至少两个 Google / Intersect 得州项目已进入建设或近期能源投运阶段，证据已从资本开支和租赁意向推进到实体执行。

**合理推断：**

- 电力稀缺正推动电源与算力设施同步建设或共址建设。
- 这既支持实体建设持续扩张，也说明并网约束已严重到促使超大规模云厂商承担更多能源开发职责。

**阶段判断不变：**

- 需求侧：强劲扩张。
- 芯片与设备供给：加速追赶。
- 电力与机房交付：持续建设，并采用电力优先的绕行方案，尚无广泛见顶信号。
- 总体：扩张中段 / 实体建设活跃期。

## 2026-06-06 每日更新

数据截止：2026-06-06 10:01，Asia/Shanghai。

### 新增事实

自上次运行后，未确认到重大的超大规模云厂商资本开支或半导体供给新披露。本次建立电力与数据中心交付企业的首个公司级基线。

代表性领先指标：

| 公司 | 当前交付指标 | 前瞻指标 | 初步判断 |
|---|---|---|---|
| Vertiv | 收入 +30.1%；有机收入 +22.6% | 2026 年有机增长指引上调至 29%-31% | 加速 |
| Eaton | 电气业务仍保持强劲增长 | 电气 backlog +48%；美洲订单 +42%；book-to-bill 1.2 | 加速 |
| Trane | 收入 +6% | 订单 +27%；应用设备订单超过 +160% | 未来需求快于当前收入 |
| Johnson Controls | 销售额 +8% | 订单 +30%；backlog +26% 至 200 亿美元 | 加速 |
| EMCOR | 收入 +19.7% | RPO +32.9% 至 156.2 亿美元 | 未来工作量快于收入 |
| Comfort Systems USA | 收入 +56.8%；有机增长 +51% | backlog +80.7% 至 124.5 亿美元 | 高交付速度下仍在加速 |
| Quanta Services | 收入 +26.3% | backlog +37.4% 至 485 亿美元 | 加速 |
| Sterling Infrastructure | 收入 +92% | 已签 backlog +78%；综合 backlog +131% | 加速 |
| Equinix | 收入 +9.8% | 第一季度预订和 backlog 创纪录；上调指引 | 扩张 |
| Digital Realty | 租赁强劲 | 已签约未起租 backlog 18 亿美元，平均延迟 19 个月 | 未来收入已有合同支撑 |

### 见顶 / 下行测试

**已验证事实：**

- 在具有可比数据的公司中，前瞻指标普遍快于当前收入增长。
- Eaton 电气业务 book-to-bill 高于 1，多家承包商和冷却设备商报告创纪录或大幅增长的 backlog。
- Equinix 与 Digital Realty 均报告强劲租赁和 backlog，说明大量项目已经签约但尚未形成收入。

**合理推断：**

- 最新季度内，数据中心实体建设和交付尚未出现广泛收入见顶。
- 更强的信号仍是继续加速：多家代表企业的订单和 backlog 补充速度快于收入确认速度。
- 交付约束可能推迟收入，而不代表需求下降；Digital Realty 长达 19 个月的已签约未起租周期以及此前记录的变压器交期均支持这一点。

**不确定项：**

- Eaton、Siemens Energy、Quanta 和 EMCOR 的综合 backlog 包含非数据中心项目。
- ABB 尚未建立直接可比的数字基线。
- 真正的见顶通常会先出现在订单、book-to-bill 和新项目开工，而不是收入；季度收入属于滞后指标。

### 周期判断

- 需求侧资本开支：强劲扩张。
- 芯片与设备供给：加速追赶，但 HBM、封装和电力约束仍在。
- 电力与机房交付：尚无广泛见顶信号；订单和 backlog 表明仍在扩张。
- 总体：扩张中段 / 实体建设活跃期。目前证据更支持交付延迟和 backlog 转化，而不是未来项目需求下降。

### 领先反转信号

后续出现以下组合时应提醒：

- book-to-bill 连续两个季度低于 1。
- 收入仍增长，但 backlog 或 RPO 同比下降。
- 新订单、租赁或已签约未起租 backlog 显著下降。
- 因取消订单或需求减弱而下调指引，而不是因供给延迟。
- 项目管线 MW 下降、送电时间继续后移，或客户释放已预留容量。

自 2026-06-11 起，上述信号按 [[AI Cycle Data Collection Requirements]] 的统一等级、连续性条件和误报排除规则写入 [[reversal-alerts.csv]]，并在每个当日章节与 HTML 报告中同步展示。

## 2026-06-05 每日更新

数据截止：2026-06-05 10:06，Asia/Shanghai。

### 新增需求侧事实

补充此前尚未写入 `capex.csv` 的全年资本开支或融资指引：

| 公司 | 新增事实 | 来源置信度 | 解读置信度 |
|---|---|---|---|
| Microsoft | 管理层预计 2026 自然年资本开支约 1,900 亿美元，并预计产能约束至少持续至 2026 年底。 | 高 | 高 |
| Alphabet | 2026 年资本开支指引为 1,800 亿至 1,900 亿美元；另计划发行约 800 亿美元股权，为 AI 算力基础设施融资，并称 2027 年资本开支将较 2026 年显著增加。 | 高 | 高 |
| Meta | 2026 年资本开支指引为 1,250 亿至 1,450 亿美元，由此前的 1,150 亿至 1,350 亿美元上调。 | 高 | 高 |
| Amazon | 官方一季度公告称，过去十二个月物业与设备采购增加 593 亿美元，主要来自 AI 投资；同期已有超过 210 万颗 AI 芯片落地，并计划从 2026 年起部署超过 100 万颗 NVIDIA GPU。 | 高 | 中 |
| Oracle | 官方融资计划预计 2026 年筹集 450 亿至 500 亿美元，用于建设额外 OCI 产能。该数字是融资额，不是直接资本开支指引。 | 融资额高；资本开支解读中 | 中 |

### 新增供给侧事实

| 环节 | 新增事实 | 置信度 |
|---|---|---|
| 数据中心电力 | 行业媒体称定制高压变压器交期超过 36 个月，可能导致部分 2026 年资本开支推迟。 | 中低 |
| 光互连 | TrendForce 估计 2026 年 EML 与 CW-DFB LD 合计月产能将翻倍至约 5,070 万颗。 | 中 |
| HBM/DRAM | TrendForce 估计截至 2026 年底，三大供应商 HBM 晶圆投入将占 DRAM 总晶圆投入约 22%，HBM bit 供给约占 DRAM 总 bit 供给 9%。 | 中 |
| 先进封装 | 二手报道援引 TSMC 技术研讨会称，CoWoS / SoIC 产能到 2027 年可能每年增长超过 80%；仍需官方原始材料确认。 | 中 |

### 周期判断

**事实：**

- 补充全年指引后，需求侧资本开支证据进一步增强：Microsoft、Alphabet 和 Meta 已构成巨大的 2026 年 AI 基础设施投入计划，Amazon 和 Oracle 也显示持续的部署与融资强度。
- 存储分配、光互连和先进封装均在扩产。
- 电力设施成为更明确的瓶颈，变压器交期构成独立于芯片、HBM 和先进封装的约束。

**合理推断：**

- AI 产业链仍处于资本开支加速周期，而不是需求回落周期。
- 多个环节正在快速扩产，但响应并不均衡。HBM 晶圆投入占比升至 22%、光器件产能翻倍，表明供给正在追赶；变压器交期和 CoWoS 原始产能数据缺失，说明瓶颈仍未消失。

**当前证据支持的阶段：**

- 需求侧：全年指引确认强劲扩张。
- 供给侧：加速追赶，但瓶颈正从芯片、HBM、封装扩展到更广泛的数据中心基础设施，尤其是电力设备。
- 总体：扩张中段 / 产能追赶期。暂无证据支持广泛过剩；更直接的近期风险是执行延迟和瓶颈在产业链各环节迁移。

### 下次重点观察

- TSMC 关于 CoWoS / SoIC 产能增速和良率的官方原始材料。
- 电力和变压器约束是否开始出现在公司资本开支时间安排中。
- 新融资或供给约束后，超大规模云厂商是否调整 2026 年资本开支。
- HBM 晶圆分配是否明显挤压传统 DRAM，并产生二阶价格压力。

## 2026-06-05 范围更新：电力与机房交付企业

新增 [[power-facility-delivery.csv]]，独立跟踪电力设备、冷却、电气与机械工程、电网建设、场地基础设施和数据中心交付企业。

### 目的

- 使用收入、订单、backlog、book-to-bill、RPO、指引和项目管线变化，判断数据中心实体扩张仍在加速、进入平台期，还是开始下行。
- 将未来项目指标与当前收入分开观察，因为新项目开始放缓后，收入仍可能在一段时间内保持高位。
- 重点寻找见顶或放缓信号：backlog 下降、book-to-bill 低于 1、下调指引、项目取消、送电延期、租赁下降、已签约未起租 backlog 缩小、交期恢复正常，或管理层明确表示数据中心增长放缓。

### 初始覆盖范围

- 电力设备：Vertiv、Eaton、Schneider Electric、ABB、Siemens Energy。
- 冷却 / HVAC：Trane Technologies、Johnson Controls。
- 电气、机械和电网承包商：EMCOR、Comfort Systems USA、Quanta Services、Sterling Infrastructure。
- 数据中心运营商与开发商：Equinix、Digital Realty。

自动化将在财报、公告、电话会、投资者材料或可信行业来源出现更新时，将已确认数据写入该文件。

## 2026-06-04 每日更新

数据截止：2026-06-04 10:08，Asia/Shanghai。

### 新增需求侧事实

自 2026-06-03 基线后，未新增已确认的超大规模云厂商资本开支文件。需求侧基线保持不变：

- Microsoft、Meta、Alphabet 和 Amazon 2026 年一季度资本开支 / productive assets 采购代理指标合计 1,297.50 亿美元，同比增长约 80.45%。
- Oracle FY2026 前九个月 PP&E 采购 391.70 亿美元，同比增长约 222.79%。

### 新增供给侧事实

已写入 `supply.csv` 的官方或监管文件数据：

| 环节 | 公司 | 新增事实 | 置信度 |
|---|---|---|---|
| HBM/DRAM | Micron | FY2026 上半年 PP&E 采购 117.76 亿美元，同比增长约 62.18%；季度收入 238.60 亿美元，同比增长约 196.30%。 | 指标高；HBM 专项推断中 |
| HBM/存储 | Micron | COMPUTEX 公告称，多项 AI 存储产品已量产或送样，包括 HBM4 36GB 12H、高容量 SOCAMM / RDIMM。 | 产品事实高 |
| AI 加速器 | NVIDIA | FY2027 第一季度数据中心收入 752 亿美元，同比增长 92%；productive assets 采购 17.57 亿美元，同比增长约 43.20%。 | 收入与资本开支指标高 |
| 晶圆厂设备 | Applied Materials | 最新季度收入 79.10 亿美元，同比增长约 12.82%。 | 高 |
| 晶圆厂设备 | Lam Research | 最新季度收入 58.41 亿美元，同比增长约 23.75%。 | 高 |
| 过程控制 | KLA | 最新季度收入 34.15 亿美元，同比增长约 11.49%。 | 高 |
| 光刻设备 | ASML | 2026 年一季度净销售额 88 亿欧元；预计 2026 年净销售额为 360 亿至 400 亿欧元。 | 高 |
| 晶圆代工 | TSMC | 2026 年资本预算指引 520 亿至 560 亿美元；2026 年一季度收入 11,341 亿新台币。 | 高 |
| HBM/DRAM | SK hynix | Reuters 报道管理层计划五年内将晶圆产能翻倍，同时瓶颈可能持续至 2030 年。 | 中 |

### 周期判断

**事实：**

- AI 基础设施主要买方的资本开支代理指标仍呈广泛且高速增长。
- 供给侧证据较前一日明显增强：存储、加速器、晶圆代工、光刻和晶圆厂设备均指向扩张。
- 设备和晶圆代工投资增长，但 HBM 产量、先进封装 / CoWoS、电力交付和新一代加速器可用性仍缺少完整量化。

**合理推断：**

- AI 基础设施仍处于需求投入与供给投资同步增长的扩张阶段。
- 供给正在响应，但 SK hynix 的瓶颈评论以及先进封装 / HBM 数据缺口，不支持“供给已充分追上”的判断。

**当前证据支持的阶段：**

- 需求侧：强劲扩张，与前一日一致。
- 供给侧：从“验证不足”升级为“已确认扩张，但瓶颈未解除”。
- 总体：扩张中段，产能积极追赶；尚不足以判断已进入广泛过剩的周期后段。

### 下次重点观察

- 超大规模云厂商是否在新文件或电话会中调整资本开支指引。
- TSMC CoWoS / 先进封装的具体产能，而不仅是总资本开支。
- SK hynix、Micron 和 Samsung 的 HBM 出货与产能分配。
- ASML 后续订单和存储 / EUV 结构。
- 设备收入增长是否转化为实际晶圆开工，而不仅是 backlog 或订单恢复。

## 2026-06-03 初始基线

数据截止：2026-06-03，Asia/Shanghai。

### 已确认事实

基于主要云厂商和 AI 基础设施买方在 SEC XBRL 中披露的资本开支 / productive assets 采购数据，需求侧基础设施投入正在加速。

2026 年一季度已确认数据：

| 公司 | 指标 | 2026 年一季度 | 2025 年一季度 | 同比 |
|---|---|---:|---:|---:|
| Microsoft | PP&E 采购 | 308.76 亿美元 | 167.45 亿美元 | +84.39% |
| Meta | PP&E 采购 | 189.97 亿美元 | 129.41 亿美元 | +46.80% |
| Alphabet | PP&E 采购 | 356.74 亿美元 | 171.97 亿美元 | +107.44% |
| Amazon | productive assets 采购 | 442.03 亿美元 | 250.19 亿美元 | +76.68% |

四家公司 2026 年一季度合计 1,297.50 亿美元，2025 年同期为 719.02 亿美元，同比增长约 80.45%。Amazon 使用 productive assets 口径，与其他公司的 PP&E 并非完全可比，因此合计数仅适合观察方向。

Oracle FY2026 前九个月 PP&E 采购为 391.70 亿美元，上年同期为 121.35 亿美元，同比增长约 222.79%。由于其财年区间为 2025-06-01 至 2026-02-28，未计入自然年一季度合计。

### 尚未确认

首次运行未能可靠提取 HBM/DRAM、晶圆代工、先进封装、光刻和晶圆厂设备的供给侧事实，相关行先作为研究目标写入 `supply.csv`。

下次优先检查：

- Micron：最新资本开支、HBM bit 供给与产能评论、是否售罄或仍受限。
- SK hynix 与 Samsung：HBM 扩产、资本开支、客户认证和出货节奏。
- TSMC：2026 年资本预算、HPC / AI 需求、CoWoS / 先进封装扩产。
- ASML：订单、EUV 需求、存储 / 逻辑结构，以及 AI / HBM 对设备需求的影响。
- Applied Materials、Lam Research、KLA：存储、晶圆代工、逻辑业务订单 / 收入 / backlog，以及 AI / HBM / 先进封装指标。
- NVIDIA：加速器供给、库存、采购承诺和数据中心业务增速。

### 周期判断

**事实：**

- 2026 年一季度，主要 AI 基础设施买方正在高速增加实体基础设施投入。
- 首次运行中，需求侧证据明显强于供给侧证据。

**合理推断：**

- AI 基础设施处于需求侧资本开支强劲的扩张阶段。
- 由于供给侧数据不足，暂不能判断供给是否快速追上，也不能判断瓶颈是否仍然严重。

**当前证据支持的阶段：**

- 需求侧：强劲扩张。
- 供给侧：已验证数据不足。
- 总体：扩张阶段，但供给响应尚不明确；没有足够证据判断已进入周期后段的产能过剩。

### 后续自动化要求

下一次运行应搜索 2026-06-03 之后的新披露，并更新：

- [[capex.csv]]：买方资本开支新披露或 AI 专项指引修正。
- [[supply.csv]]：产能、设备、HBM、晶圆代工、先进封装和加速器可用性事实。
- [[AI Cycle Source Ledger]]：新增来源及置信度。
- 本文件：简短的每日变化与更新后的周期证据边界。
