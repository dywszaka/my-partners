# AI Cycle Reverse Chronology Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the newest AI Cycle daily update appear first and keep future automated updates in reverse chronological order.

**Architecture:** Preserve the YAML frontmatter and H1, parse each date-based H2 section as one block, then sort blocks by date descending. Update the heartbeat automation prompt so future runs insert new sections at the top instead of appending.

**Tech Stack:** Markdown, Python standard library for a one-time deterministic reorder, Codex automation configuration.

---

### Task 1: Reorder Existing Daily Notes

**Files:**
- Modify: `agent-vault/40 Data/AI Cycle/AI Cycle Daily Notes.md`

- [x] Preserve YAML frontmatter and the H1 heading.
- [x] Split the body on date-based H2 headings.
- [x] Sort dates descending, with `Daily Update` before `Scope Update` on the same date.
- [x] Verify the headings run from 2026-06-10 down to 2026-06-03.

### Task 2: Preserve Reverse Chronology In Automation

**Files:**
- Update automation: `ai-capex`

- [x] Require new daily sections to be inserted immediately after the H1.
- [x] Prohibit appending new daily sections to the end of the file.
- [x] Preserve the verified 11:00 Asia/Shanghai-equivalent UTC schedule.

### Task 3: Verify And Commit

**Files:**
- Verify: `agent-vault/40 Data/AI Cycle/AI Cycle Daily Notes.md`
- Verify: automation database state

- [x] Confirm date headings are descending.
- [x] Confirm all original date sections remain present.
- [x] Confirm the next automation run remains at 11:00 Asia/Shanghai.
- [x] Commit only the plan and AI Cycle daily-notes change.
