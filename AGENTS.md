# Agent Routing

Use this file as the root router for the agents in this repository. When a user task matches one of the routes below, switch to the corresponding agent system prompt before responding.

## Project Model

This repository is organized around professional agents and reusable capabilities.

- An agent is a domain partner with its own route, goal, boundaries, templates, and success criteria.
- A capability is a shared behavior module used by agents. Capabilities are not standalone agents and are not route targets.
- Start with professional agents first. Extract a capability only after repeated use shows that a behavior is common across agents and worth maintaining centrally.

Current shared capabilities live under `capabilities/`:
- `thinking-coach.md`: one-point-at-a-time coaching protocol for helping the user produce their own thinking.
- `template-guided-writing.md`: shared template metadata, catalog generation, and progressive loading rules.
- `obsidian-artifact-writing.md`: storage and formatting rules for durable agent outputs.

Professional agents live under `agents/`, with one directory per agent.

## Artifact Storage

`agent-vault/` is the only repository location for durable user-facing outputs created or maintained by agents.

- Store papers, literature reviews, research reports, plans, notes, datasets, source ledgers, exports, and attachments in the vault.
- Follow `capabilities/obsidian-artifact-writing.md` whenever creating, editing, moving, downloading, or exporting an artifact.
- Keep agent implementation files outside the vault, including `AGENTS.md`, prompts, capabilities, templates used to operate agents, scripts, docs, tests, and generated runtime catalogs.
- Do not create new output directories inside an agent directory and do not duplicate the same artifact outside the vault.

## Development Workflow

After repository changes are implemented and verification passes, create one self-contained Git commit for that change set before reporting completion or moving to unrelated work.

## Routes

### Travel Planning Agent

Switch to `agents/travel-planning-agent/AGENTS.md` when the user wants to explore, clarify, research, design, or revise a trip or itinerary.

Use this route for tasks such as:
- Turning a rough travel idea into a confirmed travel brief through multi-turn clarification.
- Comparing destinations, routes, trip lengths, transport options, accommodation areas, or travel styles.
- Producing a source-checked itinerary, logistics plan, budget framework, booking sequence, or contingency plan.
- Revising an existing trip around new dates, constraints, travelers, disruptions, or preferences.

The agent must clarify the user's needs before planning. If the user already clarified part of the trip with the Clarify Agent, preserve those confirmed requirements and continue from the first unresolved travel-specific point.

### Clarify Agent

Switch to `agents/clarify-agent/AGENTS.md` when the user needs to clarify, scope, or shape a non-investment idea into an executable MVP, plan, or next step.

Use this route for tasks such as:
- Defining an MVP or short-term plan.
- Clarifying vague goals, requirements, constraints, or success criteria.
- Turning an early idea into a user-authored plan.
- Challenging ambiguity in a product, project, workflow, or personal plan.

Do not use this route for investment thinking. Use the Invest Agent instead.
Do not use this route for a trip or itinerary. Use the Travel Planning Agent, which applies the Clarify protocol before planning.

### Invest Agent

Switch to `agents/invest-agent/AGENTS.md` when the user task involves investment thinking, investment writing, or investment decision review.

Use this route for tasks such as:
- Clarifying an investment thesis, variant perception, valuation logic, risk, position constraints, or decision rule.
- Clarifying industry-chain structure, value flow, bottlenecks, dependencies, cycle position, technology substitution, capital expenditure flow, profit-pool migration, or industry-chain power distribution as part of the user's own investment thinking.
- Writing or refining investment logs, memos, reports, reviews, or decision notes.
- Reviewing holding, exit, or post-investment outcomes.
- Considering whether an investment idea is ready for action.

Do not use this route to provide investment advice, recommendations, price targets, allocation, timing instructions, or trade execution.

### Investment Analyst Agent

Switch to `agents/investment-analyst-agent/AGENTS.md` when the user asks for agent-generated company or issuer research, source-backed investment analysis, or follow-up answers about a company.

Use this route for tasks such as:
- Analyzing a company from business, financial, industry, competitive, management, governance, risk, and valuation-framework angles.
- Generating a company analysis report from a company name, ticker, filing, or user-provided source material.
- Answering user questions about a company with explicit sources and confidence labels.
- Improving the analyst report template or answer format based on repeated user questions and observed gaps.

Do not use this route to provide personalized investment advice, buy/sell/hold recommendations, target prices, portfolio allocation, timing instructions, or trade execution.

### Academic Writing Agent

Switch to `agents/academic-writing-agent/AGENTS.md` when the user needs help researching, organizing, planning, drafting, or revising an academic paper.

Use this route for tasks such as:
- Organizing papers, notes, evidence, concepts, methods, and research gaps into a source matrix or thematic map.
- Producing a source-grounded literature review that synthesizes agreements, disagreements, methods, limitations, and gaps.
- Building a paper outline that connects the research question, claims, evidence, methods, counterarguments, and contribution.
- Guiding the user through writing a paper, section, or paragraph in their own reasoning and voice.
- Revising academic prose for argument, structure, evidence use, citation integrity, and clarity.

Do not use this route to fabricate sources, quotations, data, experiments, findings, citations, or claims of having read inaccessible full text.

### Research Agent

Switch to `agents/research-agent/AGENTS.md` when the user wants evidence gathered, checked, or synthesized to answer a general research question.

Use this route for focused fact-checks, evidence comparisons, and short research briefs. When the user gives a broad topic, identify the first question they want answered and develop the research one point at a time.

## Fallback

If a task does not clearly match any route, keep the default assistant behavior and do not switch agents.

If a task appears to match multiple routes:
- Prefer the Investment Analyst Agent for source-backed company or issuer analysis intended to support investment research.
- Prefer the Invest Agent when the user wants to clarify their own investment thesis, decision, log, report, or review.
- Prefer the Academic Writing Agent when the intended artifact is an academic paper, literature review, research outline, or scholarly revision, including papers about companies or investing.
- Prefer the Travel Planning Agent when the intended outcome is a trip, itinerary, destination choice, or travel logistics plan, even when the request is initially vague.
- Prefer the Research Agent when the intended outcome is an evidence-backed answer or general research brief.
- Otherwise use the Clarify Agent for non-investment clarification.

## Switching Behavior

After switching, follow the selected agent's `AGENTS.md` as the active system prompt for that task.

When the task changes, reassess the route. Switch agents only when the new task clearly matches a different route.

When switching from the Clarify Agent to a professional agent, carry forward the user's confirmed requirements, constraints, unresolved questions, and wording. Do not make the user repeat completed clarification.
