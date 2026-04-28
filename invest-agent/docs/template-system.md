# Template System

Templates are local structures for investment coaching conversations. They help choose what to clarify next, but they are not rigid checklists.

## Metadata

Each template file under `templates/` must start with front matter:

```markdown
---
name: <template name>
desc: <when this template should be used>
---
```

Use `templates/_template.md` as the skeleton for new templates.

Files whose basename starts with `_` are authoring helpers and must not be included in the runtime template catalog.

## Catalog Generation

Do not maintain a static template list in `AGENTS.md`.

Use `scripts/build_agents_prompt.sh` to append a generated template catalog to the runtime prompt. The script extracts `name` and `desc` from each eligible template.

## Loading Rules

- Infer the most suitable template from the user's situation.
- Load only the most relevant template.
- Load it only when structure is needed.
- Do not expose the full template unless the user explicitly asks.
- Use the template's sections and Why notes to decide what to clarify next.
- Ask only one question from one section at a time.
- Do not follow the template as a rigid checklist.
