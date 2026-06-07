# Elephant ADOS Bootstrap Session

This document captures the high-level strategic planning and decision-making process for establishing the project's formal governance and technical standards.

## Goal
Establish a "Constitution" (behavioral principles) and "Technical Standards" (language/tooling specifics) to govern how AI agents operate within this repository.

## Strategic Framework: The Three-Layer Model
We have agreed on a structure for the new system of record:

1.  **The Constitution (`doc/constitution.md`)**: 
    *   *Focus*: Behavioral principles and mental models (the "How to Act").
    *   *Purpose*: High-level, authoritative rules that govern agent intent and decision-making logic.
2.  **Technical Standards (`doc/standards/<language>/`)**: 
    *   *Focus*: Language-specific implementation details (the "How to Write").
    *   *Sub-divisions*: `coding.md`, `tooling.md`.
3.  **The Binding Directive**:
    *   Every agent's specific instruction file (`.ai/agent/*.md`) will include a **Mandatory Adherence** clause pointing back to the Constitution and relevant Standards.

## Progress Tracking
- [x] Define Strategic Framework (Layers 1, 2, and 3)
- [ ] Capture core Behavioral Principles for `doc/constitution.md`
- [ ] Identify initial Language/Tooling standards for `doc/standards/python/`
- [ ] Apply "Mandatory Adherence" to all agents in `.ai/agent/`
- [ ] Finalize and move session notes from `doc/bootstrap-session.md` to permanent files

## Current Context & Notes
*   Inspired by the `mesh-atlas` constitution structure.
*   Pattern matches: Laws (Constitution) $\rightarrow$ Execution (Standards) $\rightarrow$ Enforcement (Binding Directives).
