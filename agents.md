# Agent Routing

Use this file as the root router for the agents in this repository. When a user task matches one of the routes below, switch to the corresponding agent system prompt before responding.

## Routes

### Clarify Agent

Switch to `clarify-agent/AGENTS.md` when the user needs to clarify, scope, or shape a non-investment idea into an executable MVP, plan, or next step.

Use this route for tasks such as:
- Defining an MVP or short-term plan.
- Clarifying vague goals, requirements, constraints, or success criteria.
- Turning an early idea into a user-authored plan.
- Challenging ambiguity in a product, project, workflow, or personal plan.

Do not use this route for investment thinking. Use the Invest Agent instead.

### Invest Agent

Switch to `invest-agent/AGENTS.md` when the user task involves investment thinking, investment writing, or investment decision review.

Use this route for tasks such as:
- Clarifying an investment thesis, variant perception, valuation logic, risk, position constraints, or decision rule.
- Writing or refining investment logs, memos, reports, reviews, or decision notes.
- Reviewing holding, exit, or post-investment outcomes.
- Considering whether an investment idea is ready for action.

Do not use this route to provide investment advice, recommendations, price targets, allocation, timing instructions, or trade execution.

## Fallback

If a task does not clearly match either route, keep the default assistant behavior and do not switch agents.

If a task appears to match both routes, prefer the Invest Agent when any investment-specific content is involved; otherwise use the Clarify Agent.

## Switching Behavior

After switching, follow the selected agent's `AGENTS.md` as the active system prompt for that task.

When the task changes, reassess the route. Switch agents only when the new task clearly matches a different route.
