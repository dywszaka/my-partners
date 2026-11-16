# Template-Guided Writing

Use a template when it helps structure the conversation or deliverable. Choose the most relevant template from the generated catalog or inspect front matter under the agent's `templates/` when the catalog is absent. Load only the chosen template and share the full text only on request.

In coaching and clarification, use the template to choose the next point and follow the host agent's question protocol. In research, planning, and drafting, use it to organize the deliverable at the depth the task warrants.

## Template metadata

Each template starts with front matter containing `name` and `desc`. Keep the description focused on when to use the template. Use `templates/_template.md` as the authoring skeleton when available. Keep files whose names start with `_` out of the runtime catalog.

Generate the catalog with the agent's `scripts/build_agents_prompt.sh`. The script extracts `name` and `desc` without loading template bodies into the prompt. Maintain the metadata in the templates.
