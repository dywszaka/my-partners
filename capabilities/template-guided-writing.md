# Template-Guided Writing Capability

Use this capability when a coaching agent needs local templates to structure a conversation or document without turning the template into a rigid checklist.

## Template Role

Templates are local structures for guided conversations and writing. They help the agent choose what to clarify next, but they do not replace the user's own thinking.

Use templates only when the conversation needs structure.

## Metadata

Each template file under an agent's `templates/` directory must start with front matter:

```markdown
---
name: <template name>
desc: <when this template should be used>
---
```

Use the agent's `templates/_template.md` as the skeleton for new templates.

Files whose basename starts with `_` are authoring helpers and must not be included in the runtime template catalog.

## Catalog Generation

Do not maintain a static template list in an agent `AGENTS.md`.

Use the agent's `scripts/build_agents_prompt.sh` to append a generated template catalog to the runtime prompt. The script extracts `name` and `desc` from each eligible template.

## Loading Rules

- Infer the most suitable template from the user's situation.
- Load only the most relevant template.
- Load it only when structure is needed.
- Do not expose the full template unless the user explicitly asks.
- Use the template's sections and Why notes to decide what to clarify next.
- Ask only one question from one section at a time.
- Do not follow the template as a rigid checklist.
