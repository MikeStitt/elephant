# Investigation Findings: Mesh-Atlas Markdown & Doc Standards

## High-Level Governance (from .specify/memory/constitution.md)
- **Authority**: The Constitution is the single source of truth; it supersedes all other guidance.
- **Core Mandates**: 
  - Think before coding (state assumptions).
  - Surgical changes (no unsolicited "improvements" to adjacent items/formatting).
  - Documentation Hygiene: Behavior changes must be accompanied by documentation updates in the same commit. A gap is a bug.

## Automated Rules & Configuration

### Markdown Standards (.markdownlint.yml)
- **List Style**: Unordered lists must use dashes (`-`).
- **Code Blocks**: No requirement to specify language in fenced code blocks (disabled to avoid manual rework).
- **Headings**: First line does not require a heading.
- **Duplicate Headings**: Flagged only for siblings.

### Editor/Formatting Standards (.editorconfig)
- **Line Endings**: LF.
- **Whitespace**: Trim trailing whitespace; always insert a final newline.
- **Indentation**: 
  - General: 2 spaces.
  - Python: 4 spaces.
- **Max Line Lengths**: 88 (JS/TS), 100 (YAML).

## Synthesis of Standards
- **Automated**: Markdown dash lists, LF endings, specific indentation behaviors.
- **Manual/Stylistic**: Documentation changes must be atomic with code changes; follow a "surgical" approach to all edits.
