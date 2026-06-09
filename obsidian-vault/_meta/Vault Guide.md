---
title: Vault Guide
artifact: false
type: vault-guide
domain: meta
status: active
created: 2026-06-09
updated: 2026-06-09
tags:
  - vault/guide
---

# Vault Guide

## Boundary

This vault stores user-facing agent outputs. Agent implementation remains in the repository outside this directory.

## Writing Rules

- Start canonical Markdown artifacts with Properties.
- Use `[[Wikilinks]]` for files inside the vault.
- Use standard Markdown links for external URLs.
- Use `![[file]]` to embed supported files.
- Keep datasets and binary files in their native formats and document them in an adjacent note.
- Connect each artifact to the nearest map of content.
- Use ISO dates and update the `updated` Property after material changes.

## Discovery

- [[Home]] is the main entry point.
- [[All Artifacts.base]] provides a property-driven table of canonical artifacts.
- Domain maps organize academic, investment, project, data, and source material.
- Obsidian backlinks, outgoing links, tags, Graph view, Properties, Templates, Canvas, and Bases are enabled.

## Canonical Properties

| Property | Meaning |
| --- | --- |
| `artifact` | Whether the note is a canonical user-facing artifact |
| `type` | Artifact class, such as `literature-review`, `research-report`, or `dataset` |
| `domain` | Primary knowledge domain |
| `status` | Lifecycle state |
| `created` | Original creation date |
| `updated` | Last material update date |
| `agent` | Agent route that produced or maintained the artifact |
| `related` | Related vault notes |
| `source_notes` | Supporting source notes or ledgers |

The repository-level source of truth for agent writers is `capabilities/obsidian-artifact-writing.md`, outside this vault.
