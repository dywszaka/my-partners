# Obsidian Artifact Writing

Use this capability whenever an agent creates, edits, moves, downloads, exports, or otherwise persists a user-facing artifact.

## Storage Boundary

`../agent-vault/` is the only repository location for durable agent outputs.

Store these in the vault:
- Papers, literature reviews, outlines, research maps, reports, plans, logs, and notes.
- Source ledgers, datasets, CSV/JSON files, spreadsheets, PDFs, images, and other supporting material.
- Exported or generated deliverables intended for the user.

Keep these outside the vault:
- Agent `AGENTS.md` files, prompts, capabilities, operating templates, scripts, docs, tests, and runtime catalogs.
- Temporary files, caches, build output, and tool state.

Do not create `reports/`, `reviews/`, `artifacts/`, or `data/` output folders inside agent directories. Do not keep duplicate canonical copies outside the vault.

## Folder Routing

- `00 Inbox/`: artifacts whose final category is not yet clear.
- `10 Academic/`: papers, literature reviews, scholarly outlines, research maps, and academic source notes.
- `20 Investment/`: company research, investment notes, decision logs, and reviews.
- `30 Projects/`: project plans, specifications, experiments, and implementation research.
- `40 Data/`: datasets, collection logs, data dictionaries, and source ledgers.
- `50 Travel/`: travel briefs, itineraries, destination research, budget plans, booking checklists, and trip reviews.
- `80 Sources/`: reusable source notes not owned by one project or dataset.
- `90 Attachments/`: PDFs, images, audio, video, and other binary attachments.
- `99 Templates/`: templates for vault artifacts, not agent operating templates.
- `_meta/`: vault documentation and maintenance notes.

Prefer a stable subject folder over an agent-named folder. The artifact belongs to the user's knowledge base, not to the agent that produced it.

## Markdown Contract

Every new canonical Markdown artifact must begin with YAML Properties:

```yaml
---
title: Clear human-readable title
aliases: []
artifact: true
type: research-report
domain: project
status: draft
created: YYYY-MM-DD
updated: YYYY-MM-DD
agent: agent-route-name
tags: []
related: []
source_notes: []
---
```

Rules:
- Use ISO dates.
- Use lowercase kebab-case for `type`, `domain`, `status`, and tags.
- Set `agent` to the route that produced the artifact, or `default` for unrouted work.
- Use quoted Wikilinks in link-list Properties, for example `related: ["[[AI Cycle]]"]`.
- Update `updated` whenever the artifact changes materially.
- Use one H1 title, then normal Markdown heading hierarchy.
- Use `[[Wikilinks]]` for vault files and `[label](https://example.com)` for external sources.
- Use `![[file]]` for supported embeds and `[[file.ext]]` for downloadable or unsupported files.
- Use callouts such as `> [!note]`, `> [!warning]`, and `> [!todo]` when they clarify evidence, uncertainty, or required follow-up.
- Preserve fenced code blocks, tables, footnotes, equations, block references, and heading links when useful.
- Avoid filenames containing `:`, `#`, `|`, `^`, `[`, or `]`.

## Non-Markdown Files

Keep structured and binary data in its native format. Do not convert a CSV, spreadsheet, PDF, image, or archive into Markdown merely to satisfy vault storage.

Create or update an adjacent Markdown note when context is needed. The note should:
- describe provenance, schema, units, time range, and update cadence;
- link to each file with a Wikilink;
- identify the canonical file and any derived files;
- record source and confidence limitations.

## Indexing

- Link each artifact from the nearest subject or domain map of content.
- Add meaningful `related` and `source_notes` links rather than relying only on folders.
- Keep `Home.md` and `All Artifacts.base` as the top-level discovery surfaces.
- When moving or renaming an artifact, update affected Wikilinks and indexes in the same change.

## Completion Check

Before reporting a persisted artifact as complete:
- confirm it is inside `agent-vault/`;
- confirm required Properties exist;
- confirm internal links resolve;
- confirm non-Markdown dependencies are linked from a note;
- confirm no agent implementation file was placed in the vault;
- link the final vault file in the response.
