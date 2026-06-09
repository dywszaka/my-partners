# Capabilities

Capabilities are reusable behavior modules shared by multiple agents.

They are not standalone agents and are not routing targets. An agent remains responsible for its domain goal, safety boundaries, templates, and success criteria. A capability only defines a common way of working that an agent may compose into its own prompt.

Use a capability when the same behavior has appeared in multiple professional agents and is stable enough to maintain once.

## Current Capabilities

- `thinking-coach.md`: one-point-at-a-time coaching protocol for helping the user produce their own thinking.
- `template-guided-writing.md`: shared template metadata, catalog generation, and progressive loading rules.
- `obsidian-artifact-writing.md`: storage, metadata, linking, and indexing rules for durable user-facing artifacts.

## Extraction Rule

Start with professional agents first. Extract a capability only after repeated use shows that a behavior is common across agents and worth maintaining centrally.
