---
id: PDEV-TBD
status: Draft
created: 2026-06-06
last_updated: 2026-06-07
owners: ["engineering"]
summary: "Adopt mesh-atlas markdown standards and mandate constitution agreement for all agents."
---

# Ticket Draft: Adopt Markdown Standards & Mandate Constitution Agreement

## Problem

The elephant repository has no formalized markdown documentation standards. Agents that create or edit markdown documentation have no enforceable style guide to follow, leading to inconsistent formatting across docs, specs, decision records, and change artifacts. Additionally, agents boot up without acknowledging the project constitution, so there's no guarantee they follow our working rules.

## Goals

1. Establish actionable markdown documentation standards derived from the mesh-atlas investigation findings.
2. Place those standards where agents read them at startup (agent config / prompts).
3. Require every agent (including sub-agents) to acknowledge the constitution upon initialization.

## Non-Goals

1. Writing the automated linting tooling (markdownlint, editorconfig, pre-commit hooks) — that may be a follow-on ticket once standards are documented and agreed upon.
2. Modifying mesh-atlas or any other repository.

## Scope

- **Repos affected:** `elephant` only
- **Components affected:**
  - `doc/constitution.md` — **Refactor existing rules into a numbered list (Rule #1 onwards) for precision, AND** add:
    - A rule stating that all files in `scratch/**` are owned by AI agents and can be used as work preparation areas.
    - A mandate section requiring agents to acknowledge the constitution.
  - `doc/guides/` — new guide: `markdown-style-guide.md` with all formatting standards
  - `.opencode/agent/` — update agent prompts to include constitution acknowledgment language
  - `AGENTS.md` — reference the constitution agreement requirement
  - `doc/00-index.md` — link to the new markdown style guide
- **Work item prefix:** `PDEV-<number>` (to be assigned by tracker)

## Acceptance Criteria

1. **Constitution refactor and mandate completion:**
   - `doc/constitution.md` is converted from a bulleted list to a numbered list (Rule #1 through Rule #12).
   - `doc/constitution.md` includes a new **Rule #13**: *Files within `scratch/**` are owned by AI agents and may be used for preparing, storing, and organizing work content.*
   - `doc/constitution.md` includes a new **Rule #14**: *Every agent must acknowledge this constitution upon startup using the canonical phrase: "I will follow the constitution, so help you 'bot."*
   - All agent prompts under `.opencode/agent/` include instructions requiring this acknowledgment.

2. **Markdown style guide exists and is comprehensive:**
   - New file: `doc/guides/markdown-style-guide.md` contains ALL standards discovered from the mesh-atlas investigation, organized into two sections:
     - **Automated/Linter Rules** — rules suitable for enforcement via markdownlint, prettier, editorconfig
     - **Manual/Stylistic Conventions** — formatting conventions agents should follow manually
   - The guide references the constitution as the authoritative source.
   - The guide is written for humans AND agents (per ADOS documentation handbook conventions).

3. **Agents are aware of the style guide:**
   - Each agent prompt under `.opencode/agent/` references `doc/guides/markdown-style-guide.md` as the canonical markdown style reference.
   - `AGENTS.md` includes a reference to the markdown style guide.
   - `doc/00-index.md` links to the new guide under the Guides section.

4. **Agent startup protocol updated:**
   - Agent prompts include explicit instructions that upon startup, the agent must:
     a. Read `doc/constitution.md`
     b. Agree to follow it using the canonical acknowledgment phrase
     c. Note the existence of `doc/guides/markdown-style-guide.md` for markdown output
   - Sub-agent spawning instructions cascade this same requirement.

5. **No breaking changes to existing docs:**
   - Existing documentation under `doc/` is NOT retroactively reformatted (surgical change discipline).
   - Standards apply to new or modified content going forward.

## Risks & Dependencies

- **Risk:** Adding constitution acknowledgment to every agent prompt increases token consumption on each agent invocation.
  - **Mitigation:** Keep the acknowledgment phrase minimal (one line).
- **Risk:** Standards from mesh-atlas may not fully apply to elephant's workflow.
  - **Mitigation:** The style guide documents standards as recommendations; the PM can refine after initial adoption.
- **Dependency:** None — this is self-contained documentation work.

## Investigation Findings Reference

Standards sourced from mesh-atlas investigation (see `/scratch/mesh-atlas-standards-findings.md` and the investigation results returned by the explorer agent on 2026-06-06), including:

**Automated/Linter Rules:**
- markdownlint with all rules default on
- Unordered lists use dashes (`-`)
- No first-line heading required
- No line-length enforcement
- Prettier formats markdown (88-char print width)
- LF line endings, trailing whitespace trimmed, final newline required
- No fenced code language tag required (disabled explicitly)
- Duplicate headings flagged only for siblings
- Conventional commits enforced via gitlint
- `.docs/` directory excluded from linting (verbatim artifacts)

**Manual/Stylistic Conventions:**
- ATX headings only (# ## etc., no setext-style)
- Top-level `#` heading as title on every file
- Bold for key terms and defined concepts
- Backtick-wrapped commands, file paths, CLI args, JSON keys
- Blockquotes for callouts, warnings, philosophy notes
- Numbered lists for enumerated rules/requirements
- Relative paths only for internal links
- Documentation versioning footers (`Version: X.Y.Z | Ratified: date`)
- "A documentation gap is a bug" principle
