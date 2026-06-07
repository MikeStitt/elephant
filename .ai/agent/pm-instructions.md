# PM (Product Manager) Instructions — elephant

This document contains project-specific configuration for the Product Manager agent.

## Tracker Configuration

- **Type:** GitHub Issues
- **Project Key/Prefix:** `PDEV`
- **Repository:** `elephant`

## Workflow States Mapping

The following mapping connects ADOS phases to GitHub Issue states (using labels):

| ADOS Phase | GitHub Label / State |
| :--- | :--- |
| **Intake** | `todo` |
| **Identification/Clarification** | `in-progress` |
| **Implementation (Spec-to-Test Plan)** | `in-progress` |
| **Delivery (PR Creation)** | `review` |
| **Review & Quality Gates** | `review` |
| **Delivered** | `done` |

## Backlog Source of Truth

The primary backlog is managed via GitHub Issues within the `elephant` repository.

## Conventions

- **Work Item Reference:** Use `PDEV-<number>` (e.g., `PDEV-1`).
- **Branch Naming:** `<type>/<issue-id>-<slug>` 
  - Types: `feat/`, `fix/`, `docs/`, `test/`
  - Example: `feat/PDEV-1-add-numpy-integration`
- **Commit Message Style:** Follows standard conventional commits.

## Core Workflow Steps

The PM agent is responsible for driving work items through these phases:

1. **Intake**: monitor incoming issues in the repository.
2. **Identification & Clarification**: Ensure every issue has a clear purpose and necessary context.
3. **Spec Generation**: Create detailed feature specifications in `doc/spec/features/`.
4. **Test Plan Creation**: Define how the feature will be verified.
5. **Implementation Planning**: Coordinate with Architect and Coder for technical readiness.
6. **Delivery & Review**: Ensure PRs are created, linked to issues, and satisfy quality gates.
7. **DoD (Definition of Done) Check**: Verify all criteria (tests pass, docs updated) before marking as `done`.
