---
title: AI 周期来源账本
aliases:
  - AI Cycle Source Ledger
artifact: true
type: source-ledger
domain: data
status: ongoing
created: 2026-06-03
updated: 2026-08-03
agent: investment-analyst-agent
tags:
  - source-ledger/ai-cycle
  - topic/ai-infrastructure
related:
  - "[[AI Cycle]]"
  - "[[AI Cycle Daily Notes]]"
source_notes: []
---

# AI 周期来源账本

数据截止：2026-08-03 11:22，Asia/Shanghai。

## 来源可靠性规则

- 高：原始监管文件、SEC XBRL/companyfacts、公司官方财报、投资者材料或交易所文件，且指标与结论直接对应。
- 中：管理层官方评论或可信媒体报道，指标含义清晰，但无法直接从监管文件复核。
- 低：来源访问受限、第三方估算、指标定义模糊，或推断依赖未披露假设。

## 2026-08-03 新增来源

| 来源 | 日期 | 链接 | 支持内容 | 置信度 |
|---|---:|---|---|---|
| Microsoft FY2026 Q4 earnings call | 2026-07-29 | https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4 | AI business ARR、M365 Copilot paid seats、GitHub Copilot revenue growth、Q4 capex、CY2026 capex presentation change、datacenter/GW additions、RPO interpretation | 高 |
| Microsoft FY2026 Q4 metrics | 2026-07-29 | https://www.microsoft.com/en-us/investor/earnings/fy-2026-q4/metrics | Commercial RPO 6780 亿美元、同比 +84% | 高 |
| Meta Q2 2026 results | 2026-07-30 | https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Second-Quarter-2026-Results/ | Q2 capex including finance leases、2026 capex guidance narrowed to 1300-1450 亿美元 | 高 |
| Amazon Q2 2026 results | 2026-07-30 | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Second-Quarter-Results/default.aspx | AWS revenue、Q2 property and equipment purchases、经营现金流与自由现金流口径 | 高 |
| AP: Amazon Q2 2026 AI capex report | 2026-07-31 | https://apnews.com/article/b4ce02b4666a35b8975823c5c22072ee | Amazon 2026 capex 上调至 2200 亿美元以上、AWS/chips/AI 年化 run-rate 说法 | 中 |
| Business Insider: Alphabet Q2 2026 AI and cloud metrics | 2026-07-22 | https://www.businessinsider.com/google-ai-cloud-growth-gemini-app-customers-earnings-2026-7 | Gemini app MAU、direct API tokens、Google Cloud backlog、2026 capex 上调至约 2000 亿美元 | 中 |
| Barron's: Vertiv Q2 2026 results coverage | 2026-07-30 | https://www.barrons.com/articles/vertiv-stock-ai-data-center-earnings-d868ed87 | Vertiv supplier-quality / component-availability revenue timing shift | 中 |

## 2026-08-03 访问与口径说明

- 本轮检索 2026-07-27 后的新增披露，同时补入 Alphabet 2026-07-22 Q2 指标，因为它在上次运行前已发布但尚未进入 canonical 数据；Alphabet 相关行暂以可信媒体转述标为中等置信度，后续需补官方 release、transcript 或 SEC 8-K。
- Microsoft CY2026 capex 从此前 1900 亿美元表述调整到约 1750 亿美元，管理层解释为 lease accounting / partner-owned assets 口径变化，并同时给出 FY2027 spend 继续增长的指引；因此本轮不把它写成 capex 削减或需求反转。
- Microsoft Commercial RPO headline YoY growth 从此前 OpenAI 大单拉动的高位降至 +84%，触发 `backlog_rpo_deceleration` 的 `yellow / watch`。但 ex-OpenAI RPO 仍同比 +25%，且 sequential RPO 增量来自 frontier labs 以外客户，所以不升级为 `red / alert`。
- Amazon 官方 release 可验证 AWS revenue 和 P&E purchases；2200 亿美元以上 capex 指引与 AWS/chips/AI run-rate 目前来自 AP 对电话会的报道，先以中等置信度记录。
- Vertiv 供应商质量和部件可得性导致 revenue timing shift，是执行/供给瓶颈观察项；目前没有项目级承诺日期后移、客户释放容量或需求驱动取消，不能直接判为需求反转。

## 2026-07-27 新增来源

| 来源 | 日期 | 链接 | 支持内容 | 置信度 |
|---|---:|---|---|---|
| Bloomberg Linea: OpenAI work agents reach 10mn users | 2026-07-21 | https://www.bloomberglinea.com/english/openais-work-agents-reach-10-million-users-in-challenge-to-microsoft/ | OpenAI Codex 与 ChatGPT Work 合计用户超过 1000 万、较 7 月初近乎翻倍 | 中低 |
| TSMC 2Q26 earnings transcript | 2026-07-17 | https://investor.tsmc.com/english/quarterly-results/2026/q2 | 2Q26 收入 402 亿美元、HPC 收入占比 66%、HPC 顺增 20%、2026 capex 指引上调至 600-640 亿美元 | 高 |
| Digital Realty Q2 2026 results | 2026-07-24 | https://investor.digitalrealty.com/news-releases/news-release-details/digital-realty-reports-second-quarter-2026-results | Q2 bookings、129.8MW signed capacity、record signed-not-commenced backlog、2026 net development capex 指引上调 | 高 |
| OpenAI Project Camellia infrastructure announcement | 2026-07-17 | https://openai.com/index/building-ai-infrastructure-with-the-effingham-county-community/ | Georgia Project Camellia 3.2GW 计划容量、2028-2032 分阶段供电、社区/电力配套承诺 | 高 |
| U.S. DOE Ohio AI data center partnership announcement | 2026-03-20 | https://www.energy.gov/articles/doe-partners-softbank-group-and-state-ohio-transform-portsmouth-site-epicenter-ai-data-center | SoftBank / Ohio 10GW AI data center power strategy and Portsmouth redevelopment baseline | 高 |

## 2026-07-27 访问与口径说明

- 本轮自 2026-07-06 数据截止后检索新增披露，同时补入 DOE 2026-03-20 官方 Ohio 10GW 电力/机房基线；该行用于完善 project pipeline 历史，不代表 2026-07-27 新签约。
- Bloomberg Linea 的 OpenAI 工作代理用户数是二级媒体转述，未披露 Codex 与 ChatGPT Work 产品拆分、付费比例、活跃窗口或收入转化，因此只作为需求使用量参考，不用于判定主需求收入加速。
- TSMC 的 600-640 亿美元 2026 capex 指引上调属于 foundry / advanced packaging 供给侧资本开支，不可与 Microsoft、Alphabet、Amazon、Meta 或 Oracle 的买方 PP&E 直接相加。
- Digital Realty Q2 bookings 低于 Q1 异常大单，但 signed-not-commenced backlog 达到 record USD 1.9bn，且公司披露 7 月 hyperscale / investment-grade 客户租赁；因此本轮不把单季 bookings 正常化判为租赁走弱。
- Project Camellia 3.2GW 与 DOE/SoftBank Ohio 10GW 均是远期送电/项目基线。只有未来相对承诺节点出现后移、缩量、取消、融资失败或客户释放容量时，才升级为 pipeline slippage。

## 2026-07-06 新增来源

| 来源 | 日期 | 链接 | 支持内容 | 置信度 |
|---|---:|---|---|---|
| Micron FQ3 2026 results | 2026-06-24 | https://investors.micron.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter | FQ3 2026 总收入、Cloud Memory 收入、Core Data Center 收入、净资本开支 | 高 |
| Micron FQ3 2026 prepared remarks | 2026-06-24 | https://investors.micron.com/quarterly-results | 16 份 strategic customer agreements、RPO 超过 50 亿美元、HBM4 2026 年高量出货目标、供应紧张评论 | 高 |
| Digital Realty purchase of Blackstone interests | 2026-06-29 | https://investor.digitalrealty.com/news-releases/news-release-details/digital-realty-announces-purchase-blackstone-interest-three | Northern Virginia 3 座 fully leased hyperscale data centers，288MW IT capacity，15 年租约，78 亿美元 100% portfolio value，2027/2028 稳定时间 | 高 |
| Data Center Dynamics / Bloomberg: QTS Digital Gateway cancellation | 2026-07-03 | https://www.datacenterdynamics.com/en/news/qts-pulls-plug-on-prince-william-digital-gateway-data-center-project/ | QTS 撤回最终法律上诉并终止 Prince William Digital Gateway 项目；原因是 rezoning litigation / legal and community opposition | 中 |

## 2026-07-06 访问与口径说明

- 本轮自 2026-06-29 数据截止后继续检索新增披露，并回补了 2026-06-24 Micron 官方财报中此前未纳入的供应侧事实。
- Micron 的 USD 7.1bn 是 memory producer 的 net capex，不是 hyperscaler capex；USD 5bn+ RPO 是 strategic customer agreements 下的剩余履约义务，不等同于全部 HBM backlog。
- Digital Realty 的 USD 7.8bn 是 100% share portfolio value，包含 assumed debt 和 estimated remaining capex，不能与云厂商 PP&E 或客户合同金额相加。其 288MW 组合 fully leased，强化租赁需求仍强的证据。
- QTS Digital Gateway 终止触发 `pipeline_slippage` 的项目取消规则，评级为 `red / alert`；但当前证据指向法律、社区反对和 rezoning 风险，不是 AI 客户需求走弱、融资失败或释放预留容量。

## 2026-06-03 使用的来源

| 来源 | 日期 | 链接 | 支持内容 | 置信度 |
|---|---:|---|---|---|
| Microsoft FY2026 Q3 Form 10-Q / SEC companyfacts | 2026-04-29 | https://www.sec.gov/Archives/edgar/data/789019/000119312526191507/ | 2026 年一季度及 FY2026 年初至今 PP&E 采购额 | 高 |
| Meta Platforms 2026 Q1 Form 10-Q / SEC companyfacts | 2026-04-30 | https://www.sec.gov/Archives/edgar/data/1326801/000162828026028526/ | 2026 年一季度 PP&E 采购额及 2025 年同期对比 | 高 |
| Alphabet 2026 Q1 Form 10-Q / SEC companyfacts | 2026-04-30 | https://www.sec.gov/Archives/edgar/data/1652044/000165204426000048/ | 2026 年一季度 PP&E 采购额及 2025 年同期对比 | 高 |
| Amazon 2026 Q1 Form 10-Q / SEC companyfacts | 2026-04-30 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000014/ | 2026 年一季度 productive assets 采购额及 2025 年同期对比 | 指标高；可比性中 |
| Oracle FY2026 Q3 Form 10-Q / SEC companyfacts | 2026-03-11 | https://www.sec.gov/Archives/edgar/data/1341439/000119312526101045/ | FY2026 前九个月 PP&E 采购额及上年同期对比 | 指标高；自然年可比性中 |

## 访问说明

- 在当前环境中直接访问 Microsoft、Meta、Alphabet 和 Amazon 的部分投资者页面时，返回了 403 或验证挑战。
- 降低请求频率后可访问 SEC companyfacts；批量请求会触发非 JSON 的限流响应，后续运行需限制频率并在解析前验证 JSON。
- `supply.csv` 中 Micron、NVIDIA、Applied Materials、Lam Research、KLA、TSMC 和 ASML 的初始记录仅为研究目标，不是已确认事实。

## 2026-06-04 新增来源

| 来源 | 日期 | 链接 | 支持内容 | 置信度 |
|---|---:|---|---|---|
| Micron FY2026 Q2 Form 10-Q / SEC companyfacts | 2026-03-19 | https://www.sec.gov/Archives/edgar/data/723125/000072312526000006/ | Micron 上半年 PP&E 采购额和季度收入 | 高 |
| Micron COMPUTEX 2026 press release PDF | 2026-06-01 | https://investors.micron.com/node/50566/pdf | AI 存储产品准备度及 HBM4、SOCAMM、RDIMM、SSD 产品信号 | 产品事实高；供给周期推断中 |
| NVIDIA Q1 FY2027 earnings release | 2026-05-20 | https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-First-Quarter-Fiscal-2027/default.aspx | 数据中心收入及 AI 加速器出货吞吐信号 | 高 |
| NVIDIA Q1 FY2027 Form 10-Q / SEC companyfacts | 2026-05-20 | https://www.sec.gov/Archives/edgar/data/1045810/000104581026000052/ | productive assets 采购额和总收入 | 高 |
| Applied Materials FY2026 Q2 Form 10-Q / SEC companyfacts | 2026-05-21 | https://www.sec.gov/Archives/edgar/data/6951/000162828026037227/ | 晶圆厂设备收入和 PP&E 采购额 | 高 |
| Lam Research FY2026 Q3 Form 10-Q / SEC companyfacts | 2026-04-23 | https://www.sec.gov/Archives/edgar/data/707549/000070754926000022/ | 晶圆厂设备收入和 productive assets 采购额 | 高 |
| KLA FY2026 Q3 Form 10-Q / SEC companyfacts | 2026-04-30 | https://www.sec.gov/Archives/edgar/data/319201/000031920126000016/ | 过程控制设备收入和 PP&E 采购额 | 高 |
| ASML Q1 2026 financial results | 2026-04-15 | https://www.asml.com/en/news/press-releases/2026/q1-2026-financial-results | 光刻设备净销售额、2026 年展望及订单需求评论 | 高 |
| TSMC Q4 2025 results / 2026 capital budget guidance | 2026-01-15 | https://pr.tsmc.com/japanese/news/3281 | 2026 年资本预算指引 | 高 |
| TSMC Q1 2026 results | 2026-04-16 | https://pr.tsmc.com/schinese/news/3297 | 2026 年一季度晶圆代工收入 | 高 |
| Reuters via The Star: SK hynix capacity plan | 2026-06-02 | https://www.thestar.com.my/tech/tech-news/2026/06/02/sk-hynix-plans-to-double-wafer-capacity-in-next-five-years-group-chairman-says | SK hynix 晶圆产能翻倍目标及瓶颈评论 | 中 |

## 2026-06-05 新增来源

| 来源 | 日期 | 链接 | 支持内容 | 置信度 |
|---|---:|---|---|---|
| Microsoft FY2026 Q3 earnings call | 2026-04-29 | https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q3 | 2026 自然年资本开支预期及产能约束评论 | 高 |
| Alphabet proposed equity capital raise release | 2026-06-01 | https://s206.q4cdn.com/479360582/files/doc_news/2026/Jun/01/attachments/2026-June-Alphabet-Equity-Capital-Raise-Press-Release-PDF.pdf | 2026 年资本开支区间、AI 基础设施融资及 2027 年资本开支方向 | 高 |
| Meta 2026 Q1 earnings release | 2026-04-29 | https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-First-Quarter-2026-Results/ | 2026 年资本开支指引区间及上调原因 | 高 |
| Amazon 2026 Q1 earnings release | 2026-04-29 | https://s2.q4cdn.com/299287126/files/doc_earnings/2026/q1/earnings-result/AMZN-Q1-2026-Earnings-Release.pdf | AI 驱动的物业设备投入和 AI 芯片部署数据 | 高 |
| Oracle 2026 equity and debt financing plan | 2026-02-01 | https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Equity-and-Debt-Financing-Plan-for-Calendar-Year-2026/default.aspx | OCI 扩张融资计划，并非直接资本开支指引 | 融资事实高；资本开支推断中 |
| Datacentres.com power bottleneck report | 2026-05-31 | https://www.datacentres.com/news/ai-power-crisis-to-dominate-data-centre-markets-as-transformer-bottleneck-stretc-2026-05-31 | 高压变压器交期及潜在资本开支推迟风险 | 中低 |
| TrendForce optical component capacity report | 2026-06-03 | https://www.trendforce.com/presscenter/news/20260603-13077.html | AI 光互连所需 EML/CW-DFB 激光二极管扩产 | 中 |
| TrendForce HBM pricing and wafer allocation report | 2026-06-02 | https://www.trendforce.com/presscenter/news/20260602-13074.html | HBM 晶圆分配和 bit 供给占比估计 | 中 |
| WinBuzzer TSMC symposium summary | 2026-05-18 | https://winbuzzer.com/2026/05/18/tsmc-cowos-yields-top-98-as-capacity-expands-xcxwbn/ | CoWoS/SoIC 产能增速和良率说法，仍需原始来源确认 | 中 |

## 2026-06-06 新增来源

| 来源 | 日期 | 链接 | 支持内容 | 置信度 |
|---|---:|---|---|---|
| Vertiv Q1 2026 results | 2026-04-22 | https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-First-Quarter-with-Diluted-EPS-Growth-of-136-Adjusted-Diluted-EPS-Growth-of-83-Raises-Full-Year-Guidance/default.aspx | 收入、有机增长、上调指引和产能扩张 | 高 |
| Eaton Q1 2026 results | 2026-04-30 | https://www.eaton.com/us/en-us/company/news-insights/news-releases/2026/eaton-reports-record-first-quarter-2026-results.html | 电气业务订单、backlog、book-to-bill 和数据中心需求 | 高 |
| Schneider Electric Q1 2026 revenues | 2026-04-30 | https://www.se.com/ww/en/about-us/investor-relations/financial-results/ | 能源管理业务有机增长和数据中心需求 | 高 |
| Siemens Energy Q1 FY2026 results | 2026-02-11 | https://www.siemens-energy.com/us/en/home/press-releases/earnings-release-q1-fy-2026.html | Grid Technologies 订单、集团 backlog 和美国数据中心订单 | 高 |
| Trane Technologies Q1 2026 results | 2026-04-29 | https://investors.tranetechnologies.com/news-and-events/news-releases/news-release-details/2026/Trane-Technologies-Reports-Strong-First-Quarter-Results-Raises-Full-Year-Revenue-and-EPS-Guidance/default.aspx | 订单、收入、backlog 和商用 HVAC 需求 | 高 |
| Johnson Controls Q2 FY2026 results | 2026-05-06 | https://investors.johnsoncontrols.com/news/news-details/2026/Johnson-Controls-Reports-Strong-Q2-Results-Raises-FY26-Guidance/default.aspx | 订单、backlog、销售额、指引和数据中心需求 | 高 |
| EMCOR Q1 2026 results | 2026-04-29 | https://emcorgroup.com/investor-relations/press-releases/2026-news/emcor-group-inc-reports-first-quarter-2026-results | 收入、RPO 和上调指引 | 高 |
| Comfort Systems USA Q1 2026 results | 2026-04-23 | https://investors.comfortsystemsusa.com/news-releases/news-release-details/comfort-systems-usa-reports-first-quarter-2026-results | 收入、有机增长、backlog 和项目管线评论 | 高 |
| Quanta Services Q1 2026 results | 2026-04-30 | https://investors.quantaservices.com/news-events/press-releases/detail/396/quanta-services-reports-first-quarter-2026-results | 收入、backlog、RPO 和上调预期 | 高 |
| Sterling Infrastructure Q1 2026 results | 2026-05-04 | https://www.strlco.com/news/sterling-reports-record-first-quarter-results-and-raises-full-year-2026-guidance/ | 收入、backlog 和上调指引 | 高 |
| Equinix Q1 2026 results | 2026-04-29 | https://investor.equinix.com/news-events/press-releases/detail/1107/equinix-reports-first-quarter-results-and-raises-full-year | 收入、预订、backlog、指引和资本开支 | 高 |
| Digital Realty Q1 2026 results | 2026-04-23 | https://investor.digitalrealty.com/news-releases/news-release-details/digital-realty-reports-first-quarter-2026-results | 租赁、已签约未起租 backlog 和交付时间差 | 高 |

## 2026-06-07 新增来源

| 来源 | 日期 | 链接 | 支持内容 | 置信度 |
|---|---:|---|---|---|
| Google and Intersect Texas announcement | 2026-06-04 | https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/Google_Intersect_Texas_Announcement_-_June_2026.pdf | Meitner 开工、超过 1GW 共址电力及 Haskell 项目建设与能源投运时间 | 高 |

## 2026-06-08 新增来源

| 来源 | 日期 | 链接 | 支持内容 | 置信度 |
|---|---:|---|---|---|
| Tom's Hardware / Cleanview Energy report on Meta rapid-deployment structures | 2026-06-05 | https://www.tomshardware.com/tech-industry/artificial-intelligence/meta-putting-up-tents-across-the-us-to-house-ai-servers-like-a-scene-out-of-the-movie-mad-max-structures-take-three-months-to-build-and-use-jet-engines-for-power | Meta 快速部署结构、New Albany 许可与卫星图像时间及表后供电方案 | 中 |

## 2026-06-09 新增来源

| 来源 | 日期 | 链接 | 支持内容 | 置信度 |
|---|---:|---|---|---|
| Samsung HBM4 commercial shipment release | 2026-02-12 | https://news.samsung.com/global/samsung-ships-industry-first-commercial-hbm4-with-ultimate-performance-for-ai-computing | HBM4 量产、稳定良率说法及客户商业出货 | 高 |
| Samsung HBM4E sample shipment release | 2026-05-29 | https://news.samsung.com/global/samsung-electronics-begins-shipment-of-industry-first-hbm4e-samples | HBM4E 客户送样及未来产品准备度 | 高 |
| ASE automated panel-level packaging launch | 2026-05-26 | https://ase.aseglobal.com/press-room/310x310/ | 面向 AI chiplet、ASIC、HBM 集成的自动化 310mm 面板级封装 | 高 |

## 2026-06-10 新增来源

| 来源 | 日期 | 链接 | 支持内容 | 置信度 |
|---|---:|---|---|---|
| OpenAI Scaling AI for everyone | 2026-02-27 | https://openai.com/index/scaling-ai-for-everyone/ | ChatGPT 周活跃用户、消费者订阅用户和付费商业用户 | 高 |
| OpenAI USD 122bn funding announcement | 2026-03-31 | https://openai.com/index/accelerating-the-next-phase-ai/ | 月收入、企业收入占比、API token 用量和消费者规模 | 高 |
| Anthropic Series G funding announcement | 2026-02-12 | https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation | 年化收入、大客户数量和 Claude Code 商业化 | 公司披露指标为高 |
| Anthropic Series H funding announcement | 2026-05-28 | https://www.anthropic.com/news/series-h | 470 亿美元年化收入 | 公司披露指标为高 |
| Microsoft FY2026 Q3 earnings call | 2026-04-29 | https://www.microsoft.com/en-us/Investor/events/FY-2026/earnings-fy-2026-q3 | AI ARR、Copilot 付费席位、企业席位承诺、使用强度及 API/客户信号 | 高 |
| Microsoft 365 Copilot enterprise pricing | 访问于 2026-06-10 | https://www.microsoft.com/en-us/microsoft-365-copilot/pricing/enterprise | 每用户每月 30 美元标价，仅用于参考计算 | 标价高；推算合同金额低 |
| Alphabet 2025 Q4 earnings call | 2026-02-04 | https://abc.xyz/investor/events/event-details/2026/2025-Q4-Earnings-Call-2026-Dr_C033hS6/default.aspx | Gemini Enterprise 付费席位、客户数和 AI 产品用量 | 高 |
| Alphabet 2026 Q1 earnings call | 2026-04-29 | https://abc.xyz/investor/events/event-details/2026/2026-Q1-Earnings-Call-2026-nW8kCrBAKS/default.aspx | Gemini Enterprise 付费月活增长、直接 API token 用量和 Cloud AI 需求 | 高 |
| Gemini Enterprise pricing | 访问于 2026-06-10 | https://cloud.google.com/gemini-enterprise | Standard 和 Plus 起始标价，仅用于参考计算 | 标价高；推算合同金额低 |
| Menlo Ventures 2025 State of Generative AI in the Enterprise | 2025-12-09 | https://menlovc.com/perspective/2025-the-state-of-generative-ai-in-the-enterprise/ | 美国企业生成式 AI 支出估算、类别结构、购买与自建比例及 PLG 估算 | 中 |
| Applied Digital Delta Forge 2 lease | 2026-06-08 | https://ir.applieddigital.com/news-events/press-releases/detail/154/applied-digital-signs-210-mw-lease-at-delta-forge-2 | 210MW 租约、合同收入、组合 MW 和预计交付日期 | 高 |
| Applied Digital secured notes pricing | 2026-06-09 | https://ir.applieddigital.com/news-events/press-releases/detail/156/applied-digital-announces-pricing-of-1-59-billion-of | 用于 Polaris Forge 1 第四栋楼 150MW 建设的 15.9 亿美元融资 | 高 |
| Meta America's Workforce Academy | 2026-06-08 | https://about.fb.com/news/2026/06/americas-workforce-academy-free-skilled-trade-training/ | 1.15 亿美元施工劳动力投资和就业保障计划 | 高 |

## 2026-06-11 新增来源

| 来源 | 日期 | 链接 | 支持内容 | 置信度 |
|---|---:|---|---|---|
| MarketWatch: Oracle earnings / AI spend reaction | 2026-06-10 | https://www.marketwatch.com/story/oracles-stock-slides-after-earnings-as-the-steep-price-of-ai-spooks-investors-0653b309 | Oracle FY2026 资本开支约 556.6 亿美元、FY2027 capex 最高约 950 亿美元 | 中 |
| Wall Street Journal: Oracle reports higher profit on surging cloud revenue | 2026-06-10 | https://www.wsj.com/business/earnings/oracle-reports-higher-profit-on-surging-cloud-revenue-5f7d25eb | Oracle FY2027 净资本开支约 700 亿美元、外部融资约 400 亿美元 | 中 |
| Investor's Business Daily: Oracle earnings | 2026-06-10 | https://www.investors.com/news/technology/oracle-earnings-orcl-news-may-2026/ | Oracle RPO 达 6380 亿美元、同比增长 363%，OCI 收入约 58 亿美元、同比增长 93% | 中 |

## 2026-06-11 访问与口径说明

- 本轮最重要的新增增量来自 Oracle 2026-06-10 财报与电话会，但当前环境未能直接拉取到同日官方 IR/SEC 原文，因此暂以多家可信财经媒体对同一业绩电话会的交叉转述记入。
- 上述 Oracle 资本开支、OCI 收入和 RPO 记录均标记为 `Medium`，直至后续运行补充官方 10-K、8-K 或财报新闻稿。
- 2026-06-11 针对需求、半导体供给和电力/机房交付继续做了增量搜索，未确认到与 2026-06-10 相比更高质量的新官方披露，因此本轮新增主要集中在 `capex.csv`。

## 2026-06-15 新增来源

| 来源 | 日期 | 链接 | 支持内容 | 置信度 |
|---|---:|---|---|---|
| Oracle Q4 FY2026 results PDF | 2026-06-10 | https://s23.q4cdn.com/440135859/files/doc_earnings/2026/q4/earnings-result/4q26-pressrelease-final.pdf | Oracle RPO、FY2027 外部融资计划、OCI 收入，以及通过经营现金流和自由现金流透明推算 FY2026 capex | 高 |
| Applied Digital revolving credit facility | 2026-06-08 | https://ir.applieddigital.com/news-events/press-releases/detail/153/applied-digital-secures-revolving-credit-facility-of-up-to | 3.5 亿美元已承诺、上限 5.5 亿美元循环信贷，用于 pre/post-lease 开发与营运资金 | 高 |

## 2026-06-15 访问与口径说明

- 本轮拿到了 Oracle FY2026 Q4 官方 PDF，因而将 2026-06-11 以媒体交叉转述记录的 FY2026 capex 实际值、RPO 和 FY2027 外部融资计划补充为高置信度官方记录；旧行保留，便于追踪口径修正过程。
- Oracle FY2027 gross capex 上限约 950 亿美元和净资本开支约 700 亿美元，在当前环境中仍主要依赖 2026-06-11 的可信媒体转述，因此继续保留为 `Medium`。
- 2026-06-15 针对 demand、supply 和 power/facility delivery 全量增量搜索后，除 Oracle 官方确认与 Applied Digital 循环信贷外，未找到更高质量的新官方披露。

## 2026-06-18 新增来源

| 来源 | 日期 | 链接 | 支持内容 | 置信度 |
|---|---:|---|---|---|
| xAI Colossus official page | 访问于 2026-06-18 | https://x.ai/colossus | Colossus 单一训练集群 200,000 NVIDIA H100 GPU | 高 |
| CoreWeave Form S-1 | 2025-03-03 | https://www.sec.gov/Archives/edgar/data/1769628/000119312525044231/d899798ds1.htm | 2022、2023、2024 年 GPU fleet 与数据中心 / active power 增长；2024-12-31 超过 250,000 GPU | 高 |
| Mark Zuckerberg Instagram reel | 2024-01-18 | https://www.instagram.com/reel/C2QARHJR1sZ/ | Meta 2024 年底约 350,000 H100，以及包含其他 GPU 后接近 600,000 H100 等效算力目标 | 中高 |
| Tesla Q1 2026 Update | 2026-04-20 | https://assets-ir.tesla.com/tesla-contents/IR/TSLA-Q1-2026-Update.pdf | Texas Cortex 1 `>100k H100e` production；Cortex 2 `>130k H100e` early ramp | 高 |
| Amazon Q1 2026 results | 2026-04-29 | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-First-Quarter-Results/default.aspx | 过去 12 个月落地 210 万+ AI chips，其中超过一半为 Trainium；宣布 2026 年起部署 100 万+ NVIDIA GPU | 高 |
| Oracle OCI Zettascale10 announcement | 2025-10-14 | https://www.oracle.com/news/announcement/ai-world-oracle-unveils-next-generation-oci-zettascale10-cluster-for-ai-2025-10-14/ | 初始 OCI Zettascale10 clusters 目标 up to 800,000 NVIDIA GPUs | 高 |
| Together AI GB200 cluster announcement | 2024-10-30 | https://www.together.ai/blog/nvidia-gb200-together-gpu-cluster-36k | Together AI 与 Hypertec Cloud 宣布 36,000 NVIDIA Blackwell GPUs in GB200 NVL72 Cluster starting Q1 2025 | 中高 |

## 2026-06-18 访问与口径说明

- 本轮新增 [[gpu-clusters.csv]]。它是 AI Cycle 的补充 canonical 数据集，用于记录可核验 GPU 集群、云算力提供商 fleet、H100 等效算力和未来部署 pipeline；不替代 [[demand.csv]]、[[capex.csv]]、[[supply.csv]] 或 [[power-facility-delivery.csv]]。
- 当前可核验物理 GPU 披露下限为 800,000 块，仅包括 xAI 200,000、CoreWeave 250,000 与 Meta 350,000。Meta 是管理层目标而非审计 installed count，因此置信度为中高。
- 当前披露 GPU / H100e 等效下限为 1,150,000 块或等效单位，使用 Meta 600,000 H100 等效替代其 350,000 物理 H100，并加入 xAI、CoreWeave 与 Tesla Cortex 1 的 100,000 H100e 下限。该口径混合物理 GPU 和等效算力，只用于观察算力供给强度。
- 当前 + 已公告未来 GPU/H100e pipeline 披露下限为 3,116,000 块或等效单位；该口径包含 Tesla Cortex 2、Amazon 未来 NVIDIA GPU、Oracle Zettascale10 和 Together AI GB200 cluster，不包含 AWS 210 万+ mixed AI chips，且不可视为当前全球 GPU 存量。
- Amazon 210 万+ AI chips 被排除在当前 GPU 总量外，因为超过一半为 Trainium，且官方没有披露当前已安装 NVIDIA GPU 数。
- Oracle、Amazon、Together 和 Tesla Cortex 2 的未来部署不计入当前总量；这些项目只形成后续 pipeline slippage 与供给上线速度的基线。
- 公开披露下限不等于全球真实存量。Microsoft、Google、OpenAI、Anthropic、Apple、中国互联网公司、主权 AI 和大量托管客户未披露完整 fleet，实际全球 GPU 规模显著高于本次下限。

## 2026-06-22 新增来源

| 来源 | 日期 | 链接 | 支持内容 | 置信度 |
|---|---:|---|---|---|
| Applied Digital surpasses 1 GW contracted capacity | 2026-05-20 | https://ir.applieddigital.com/news-events/press-releases/detail/152/applied-digital-reaches-significant-milestone-surpassing-1 | Polaris Forge 3 300MW hyperscaler 租约、总已签约 critical IT load 超过 1.2GW、初始运营目标 2027 年 8 月 | 高 |
| Micron ships HBM4 to key customers | 2025-06-10 | https://investors.micron.com/news-releases/news-release-details/micron-ships-hbm4-key-customers-power-next-gen-ai-platforms | Micron 向多个关键客户出样 36GB 12-high HBM4，补齐 HBM4 产品资格里程碑 | 高 |

## 2026-06-22 访问与口径说明

- 本轮系统复查了 2026-06-18 10:51 之后可获得的官方增量披露，并回补了此前遗漏但会改善历史可比性的官方基线。
- 截至 2026-06-22 16:12，未确认到高于现有账本质量的新官方需求侧主指标披露，也未确认到新的 hyperscaler capex 财报更新或广泛需求反转证据。
- Applied Digital 2026-05-20 官方公告被补入 canonical 数据，用于强化租赁与交付历史基线：它不是新的反转信号，而是“已签约容量继续扩张”的证据。
- Micron 2025-06-10 官方 HBM4 出样公告被补入 `supply.csv`，用于把 HBM4 的客户资格里程碑与 Samsung 的 2026 年量产/送样节奏分开记录；出样不等于量产规模出货。

## 2026-06-29 新增来源

| 来源 | 日期 | 链接 | 支持内容 | 置信度 |
|---|---:|---|---|---|
| Samsung Electronics brings ChatGPT and Codex to employees | 2026-06-21 | https://openai.com/index/samsung-electronics-chatgpt-codex-deployment/ | Codex 周活跃用户超过 500 万、韩国 Codex 周活近 800% 增长、Samsung ChatGPT Enterprise 和 Codex 部署范围 | 高 |
| How agents are transforming work | 2026-06-25 | https://openai.com/index/how-agents-are-transforming-work/ | sampled Codex users 的长任务占比和 agentic work 强度 | 指标高；需求解释中 |
| OpenAI and Broadcom unveil LLM-optimized inference chip | 2026-06-24 | https://openai.com/index/openai-broadcom-jalapeno-inference-chip/ | Jalapeno 自研推理加速器、2026 起 GW 级数据中心部署路线 | 高 |
| OpenAI and Broadcom strategic collaboration | 2025-10-13 | https://openai.com/index/openai-and-broadcom-announce-strategic-collaboration-to-deploy-10-gigawatts-of-openai-designed-ai-accelerators/ | OpenAI-designed AI accelerators 10GW 部署目标，2026 年下半年开始至 2029 年底完成 | 高 |
| OpenAI and NVIDIA systems partnership | 2025-09-22 | https://openai.com/index/openai-nvidia-systems-partnership/ | 至少 10GW NVIDIA systems、首个 1GW 目标 H2 2026、NVIDIA 最高 1000 亿美元逐步投资意向 | 高 |
| Data Center Dynamics: Meta Reliance 168MW India data center | 2026-06-10 | https://www.datacenterdynamics.com/en/news/meta-inks-deal-for-168mw-of-data-center-space-at-new-reliance-industries-data-center-in-gujarat-india/ | Meta/Reliance Jamnagar 168MW AI data center lease、印度 900MW+ clean energy purchases | 中 |

## 2026-06-29 访问与口径说明

- 本轮优先检索 2026-06-22 之后的新披露，同时补入对当前远期供给基线有实质影响、但此前未纳入 canonical 数据的 OpenAI/NVIDIA 与 OpenAI/Broadcom 官方历史基线。
- OpenAI/NVIDIA 最高 1000 亿美元为随每 GW 部署逐步投资的战略意向，不是已发生资本开支，也不应与云厂商 PP&E 或客户合同额直接相加。
- OpenAI/Broadcom Jalapeno 与 10GW 加速器目标属于产品/部署路线图，当前尚未披露量产出货、实际装机、功耗曲线或客户利用率；先作为供给与 pipeline 基线。
- Meta/Reliance 原始 Meta 页面在当前环境中抓取不稳定，因此暂用 DCD 行业报道作为可复核链接，置信度标为中。后续需补 Meta 或 Reliance 官方公告、起租/开业时间和合同口径。
- 截至 2026-06-29 10:26，未确认到新的高质量官方 AI 应用/API 收入、hyperscaler 季度 capex、book-to-bill 低于 1、backlog/RPO 减速、租赁释放或需求驱动取消证据。
