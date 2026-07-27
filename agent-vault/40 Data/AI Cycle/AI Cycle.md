---
title: AI 周期
aliases:
  - AI Cycle
  - AI Infrastructure Cycle Dataset
artifact: true
type: dataset
domain: data
status: ongoing
created: 2026-06-03
updated: 2026-07-27
agent: investment-analyst-agent
tags:
  - dataset/ai-cycle
  - topic/ai-infrastructure
related:
  - "[[AI Cycle Daily Notes]]"
  - "[[reversal-alerts.csv]]"
  - "[[gpu-clusters.csv]]"
  - "[[AI Demand-Side Analysis]]"
  - "[[AI Cycle Research Report.html]]"
  - "[[AI Cycle Data Collection Requirements]]"
source_notes:
  - "[[AI Cycle Source Ledger]]"
---

# AI 周期

跟踪 AI 基础设施产业链的需求、供给、资本开支和实体基础设施交付信号。

## 文件

| 文件 | 作用 |
| --- | --- |
| [[AI Cycle Data Collection Requirements]] | 自动化数据收集、分析和报告更新的唯一任务规范 |
| [[demand.csv]] | 消费者订阅、企业席位、API 使用量和 AI 收入 |
| [[capex.csv]] | 买方与基础设施资本开支 |
| [[supply.csv]] | 半导体、存储、设备和加速器供给 |
| [[power-facility-delivery.csv]] | 电力、冷却、建设和机房交付 |
| [[gpu-clusters.csv]] | GPU 集群、云算力提供商 GPU fleet、H100 等效算力与已公告未来部署 |
| [[reversal-alerts.csv]] | 每次运行对 book-to-bill、backlog/RPO、租赁和 pipeline 的结构化预警判断 |
| [[AI Cycle Daily Notes]] | 按日期倒序排列的研究记录和周期阶段判断 |
| [[AI Cycle Source Ledger]] | 来源记录与置信度 |
| [[AI Cycle Research Report.html]] | Investment Analyst Agent 生成并持续更新的 HTML 研究报告 |

> [!warning] 可比性
> 不同公司的指标可能采用不同财年、货币和会计定义。汇总数据前应核对来源账本及逐行口径。

## 反转预警

自动化每次运行都必须更新 [[reversal-alerts.csv]]，并在 [[AI Cycle Daily Notes]] 与 [[AI Cycle Research Report.html]] 同步展示结果。预警分为 `green / no_signal`、`yellow / watch`、`red / alert` 和 `gray / insufficient_data`；具体阈值、连续性条件和误报排除规则以 [[AI Cycle Data Collection Requirements]] 为准。
