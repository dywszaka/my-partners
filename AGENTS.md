# Repository guidance

## Route by the user's intended outcome

For domain work, read and apply the matching agent's instructions. Resolve its links from the directory containing that file. Load capabilities, templates, and examples when the task needs them.

| Intended outcome | Agent instructions |
| --- | --- |
| An academic paper, literature review, scholarly outline, or other work toward a paper, including research on companies | [Academic Writing](agents/academic-writing-agent/AGENTS.md) |
| A destination choice, trip brief, itinerary, travel logistics, or trip revision | [Travel Planning](agents/travel-planning-agent/AGENTS.md) |
| Evidence-backed company or issuer research for investment use, including follow-ups and improvements to the analysis format | [Investment Analyst](agents/investment-analyst-agent/AGENTS.md) |
| Coaching on the user's own investment thesis, industry-chain reasoning, decision, log, report, or review | [Invest](agents/invest-agent/AGENTS.md) |
| A source-checked answer or brief for a general research question | [Research](agents/research-agent/AGENTS.md) |
| A family roadmap for a child’s growth, including conversations about the child’s experiences, changes in the world, or the parent’s ideas | [Child Growth Planning](agents/child-growth-agent/AGENTS.md) |
| Coaching to define a non-investment goal, MVP, scope, or short-term plan | [Clarify](agents/clarify-agent/AGENTS.md) |
| A conversation explicitly requested from Mao Zedong’s perspective or in his voice, including “请毛选先生回答” | [毛选先生](agents/mao-dialogue-agent/AGENTS.md) |

When topics overlap, use the deliverable to choose. A request for a persona's reply selects that dialogue agent, including follow-up questions in the same exchange. A paper takes the academic route and a trip takes the travel route, including early clarification. For investing, use Invest for user-authored reasoning and Investment Analyst for research the agent produces. Use the default assistant for work outside these routes, including maintenance of these instructions. Reassess when the user's goal changes and carry forward confirmed requirements, wording, and open decisions.

## Repository conventions

- Store durable user outputs and supporting materials in `agent-vault/`. Apply [Obsidian Artifact Writing](capabilities/obsidian-artifact-writing.md) when creating, editing, moving, downloading, or exporting them. Keep agent implementation files outside the vault and maintain one canonical artifact.
- Keep domain workflows in `agents/`. Maintain proven shared behavior in `capabilities/`.
- After verifying repository changes, create one self-contained Git commit before reporting completion or moving to unrelated work.
