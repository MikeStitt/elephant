# PR/MR Platform Instructions — elephant

This document defines how agents interact with the Git hosting platform for this project.

## Platform Configuration

- **Platform:** GitHub
- **Access Method:** `gh` CLI (recommended) or GitHub MCP tools.

## Operations Reference

| Operation | Command / Action | Target |
| :--- | :--- | :--- |
| **Create Pull Request** | `gh pr create --base <branch> --title "<title>" --body "..."` | Connects work to issue (e.g., references `PDEV-1`) |
| **Run Tests** | `pytest` | Verify all quality gates pass locally before PR creation |
| **Check Status** | `gh pr status` or `gh pr list` | Check current open pull requests |

## Workflow Guidelines

### Branch Naming Convention
All work must occur on a feature branch following the pattern:
- `feat/<issue-id>-<description>` (e.g., `feat/PDEV-1-add-core-logic`)
- `fix/<issue-id>-<description>` (e.g., `fix/PDEV-2-numpy-error`)
- `docs/<issue-id>-<description>`
- `test/<issue-id>-<description>`

### Pull Request Preparation
Before submitting a Pull Request for review, the agent must ensure:
1. **Tests Pass**: Run all relevant tests using `pytest`. Failure to pass tests is a blocking quality gate.
2. **Contextual Linkage**: The PR body should explicitly reference the relevant issue (e.s., "Closes PDEV-1").
3. **Code Formatting**: Ensure code follows project style guidelines (Python/PEP8).
4. **Documentation Update**: If the change impacts existing structure or requirements, update corresponding documentation in `doc/`.

### Review & Merging
- All Pull Requests require a review from a designated agent (`Reviewer`).
- Once all quality gates are passed and reviews are complete, the work item can be moved to the `done` state.
