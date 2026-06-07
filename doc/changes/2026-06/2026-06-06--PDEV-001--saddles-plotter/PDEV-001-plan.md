---
id: chg-PDEV-001-saddles-plotter
status: Proposed
created: 2026-06-06T00:00:00Z
last_updated: 2026-06-06T00:00:00Z
owners: [mikestitt]
service: math-tools
labels: [math, visualization, cli]
links:
  change_spec: ./chg-PDEV-001-spec.md
summary: >
  The `saddles-plotter` is a standalone Python module designed to calculate and visualize parameterized saddle surfaces (e.g., $z = ax^2 - by^2$). It provides a CLI for users to specify coefficients and output file paths, ensuring reproducible mathematical visualizations as high-quality image files.
version_impact: minor
---

# IMPLEMENTATION PLAN — PDEV-001: Create parameterized saddles plotter module

## Context and Goals

This plan outlines the implementation of the `saddles-plotter` tool, a Python-based CLI utility for generating 3D saddle surface visualizations. The goal is to provide a reproducible tool that accepts coefficients via command line and outputs high-resolution plots.

**Open questions**:
- **OQ-1**: Preferred image format? (Should the CLI default to PNG or allow specifying extension?) -> Decision needed: consult `@architect`

## Scope

### In Scope

- Implementation of the saddle surface mathematical function (F-1).
- CLI argument handling for coefficients and output paths (F-2).
- Integration with `matplotlib` for plotting (F-3).
- `uv`-based project configuration.
- Unit tests using `pytest`.

### Out of Scope

- Generating other shapes (e.g., spheres, tori) (NG-1).
- Interactive UI/GUI components (NG-2).

### Constraints

- Must use `uv` for dependency management and environment workflow.
- Output must be a static image file.

### Risks

- **RSK-1**: Invalid coefficient input (e.g., non-numeric). Mitigated by robust CLI argument validation and error messaging.
- **RSK-2**: Output directory not writable. Mitigated by checking permissions/existence of path before rendering.

### Success Metrics

- Test Coverage: > 90% statement coverage via `pytest`.
- Performance: Plot generation must complete in under 2 seconds on standard hardware.

## Phases

### Phase 1: Environment Setup

**Goal**: Initialize the project structure, dependency management with `uv`, and scaffolding for source/tests.

**Tasks**:

- [x] **1.1** Initialize Python project using `uv init` inside an appropriate directory structure. (created src/ and pypyproject.toml)
- [x] **1.2** Add required dependencies: `numpy` and `matplotlib` as project dependencies; `pytest` as a development dependency. (added to pyproject.toml)
- [x] **1.3** Configure `pyproject.toml` for the tool. (done)

**Acceptance Criteria**:

- [x] Must: Have a valid `pyproject.toml` managed by `uv`.
- [x] Should: Include a basic `src/` directory structure.

**Files and modules**:

- `pyproject.toml` (new)
- `.python-version` (new)

**Tests**:

- [x] Verify environment can be installed via `uv sync`.

**Completion signal**: `docs(plan): add Environment Setup for PDEV-001`[x]

---

---

### Phase 1: Environment Setup

**Goal**: Initialize the project structure, dependency management with `uv`, and scaffolding for source/tests.

**Tasks**:

- [x] **1.1** Initialize Python project using `uv init` inside an appropriate directory structure. (created src/ and pyproject.toml)
- [x] **1.2** Add required dependencies: `numpy` and `matplotlib` as project dependencies; `pytest` as a development dependency. (added to pyproject.toml)
- [x] **1.3** Configure `pyproject.toml` for the tool. (done)

**Acceptance Criteria**:

- [x] Must: Have a valid `pyproject.toml` managed by `uv`.
- [x] Should: Include a basic `src/` directory structure.

**Files and modules**:

- `pyproject.toml` (new)
- `.python-version` (new)

**Tests**:

- [x] Verify environment can be installed via `uv sync`.

**Completion signal**: `docs(plan): add Environment Setup for PDEV-001`[x]

---

[x]

---

### Phase 2: Core Engine Implementation

**Goal**: Implement the mathematical functions to calculate the $z = ax^2 - by^2$ surface.

**Tasks**:

- [x] **2.1** Implement the math engine that generates coordinate grids and calculates $z$ values based on coefficients $a$ and $b$. (implemented generate_saddle_data)
- [x] **2.2** Integrate `matplotlib` logic to generate 3D surface plots from calculated data. (implemented create_saddle_plot)

**Acceptance Criteria**:

- [x] Must: Return a correct mathematical grid of $z$ values (AC-F1-1).
- [x] Must: Generate a plot object capable of being saved as an image.

**Files and modules**:

- `src/saddles_plotter/engine.py` (new)

**Tests**:

- [x] Unit tests for the math engine logic.

**Completion signal**: `docs(plan): add Core Engine Implementation for PDEV-001`[x]

---

### Phase 2: Core Engine Implementation

**Goal**: Implement the mathematical functions to calculate the $z = ax^2 - by^2$ surface.

**Tasks**:

- [x] **2.1** Implement the math engine that generates coordinate grids and calculates $z$ values based on coefficients $a$ and $b$. (implemented generate_saddle_data)
- [x] **2.2** Integrate `matplotlib` logic to generate 3D surface plots from calculated data. (implemented create_saddle_plot)

**Acceptance Criteria**:

- [x] Must: Return a correct mathematical grid of $z$ values (AC-F1-1).
- [x] Must: Generate a plot object capable of being saved as an image.

**Files and modules**:

- `src/saddles_plotter/engine.py` (new)

**Tests**:

- [x] Unit tests for the math engine logic.

**Completion signal**: `docs(plan): add Core Engine Implementation for PDEV-001`[x]

---

[x]

---

### Phase 3: CLI Interface Integration

**Goal**: Implement a command-line interface that utilizes the core engine and handles user arguments.

**Tasks**:

- [x] **3.1** Implement `parse_args` in `cli.py` (done)
- [x] **3.2** Implement `run_cli` in `cli.py` (done)
- [x] **3.3** Create entry point in `__main__.py` (done)

**Acceptance Criteria**:

- [x] Must: Parse $a$, $b$, and output path without error (AC-F2-1).
- [x] Must: Save the resulting plot to the specified destination (AC-F3-1).

**Files and modules**:

- `src/saddles_plotter/__main__.py` (new)
- `src/saddles_plotter/cli.py` (new)

**Tests**:

- [x] Integration tests for CLI argument parsing.

**Completion signal**: `docs(plan): add CLI Interface Integration for PDEV-001`[x]

---

### Phase 4: Test Suite Development & Verification

**Goal**: Complete the automated test suite to ensure high coverage and reliability.

**Tasks**:

- [ ] **4.1** Write unit tests for all modules (engine, CLI).
- [ ] **4.2** Implement edge case testing (e0, negative coefficients, invalid paths).
- [ ] **4.3** Run `pytest` with coverage reporting to ensure > 90% coverage.

**Acceptance Criteria**:

- Must: Achieve $> 90\%$ statement coverage (AC-NFR1-1).
- Should: Pass all tests under different coefficient scenarios.

**Files and modules**:

- `tests/test_engine.py` (new)
- `tests/test_cli.py` (new)

**Tests**:

- `pytest --cov=src`

**Completion signal**: `docs(plan): add Test Suite Development for PDEV-001`[x]

---

### Phase 5: Finalize and Release

**Goal**: Prepare the module for distribution/use.

**Tasks**:

- [ ] **5.1** Perform final documentation check (ensure README/Spec alignment).
- [ ] **5.2** Bump version in `pyproject.toml`.
- [ ] **5.3** Reconcile with the change specification.

**Acceptance Criteria**:

- Must: Version bump is complete as per repo conventions.
- Must: Spec reconciliation performed.

**Files and modules**:

- `pyproject.toml` (updated)

**Tests**:

- Final end-to-end execution test.

**Completion signal**: `docs(plan): finalize and release P001`[x]

---

### Phase 4: Test Suite Development & Verification

**Goal**: Complete the automated test suite to ensure high coverage and reliability.

**Tasks**:

- [ ] **4.1** Write unit tests for all modules (engine, CLI).
- [ ] **4.2** Implement edge case testing (e0, negative coefficients, invalid paths).
- [ ] **4.3** Run `pytest` with coverage reporting to ensure > 90% coverage.

**Acceptance Criteria**:

- Must: Achieve $> 90\%$ statement coverage (AC-NFR1-1).
- Should: Pass all tests under different coefficient scenarios.

**Files and modules**:

- `tests/test_engine.py` (new)
- `tests/test_cli.py` (new)

**Tests**:

- `pytest --cov=src`

**Completion signal**: `docs(plan): add Test Suite Development for PDEV-001`[x]

---

### Phase 5: Finalize and Release

**Goal**: Prepare the module for distribution/use.

**Tasks**:

- [ ] **5.1** Perform final documentation check (ensure README/Spec alignment).
- [- [ ] **5.2** Bump version in `pyproject.toml`.
- [ ] **5.3** Reconcile with the change specification.

**Acceptance Criteria**:- Must: Version bump is complete as per repo conventions.
- Must: Spec reconciliation performed.

**Files and modules**:

- `pyproject.toml` (updated)

**Tests**:

- Final end-to-end execution test.

**Completion signal**: `docs(plan): finalize and release PDEV-001`[x]

---

### Phase 4: Test Suite Development & Verification

**Goal**: Complete the automated test suite to ensure high coverage and reliability.

**Tasks**:

- [ ] **4.1** Write unit tests for all modules (engine, CLI).
- [ ] **4.2** Implement edge case testing (e0, negative coefficients, invalid paths).
- [ ] **4.3** Run `pytest` with coverage reporting to ensure > 90% coverage.

**Acceptance Criteria**:

- Must: Achieve $> 90\%$ statement coverage (AC-NFR1-1).
- Should: Pass all tests under different coefficient scenarios.

**Files and modules**:

- `tests/test_engine.py` (new)
- `tests/test_cli.py` (new)

**Tests**:

- `pytest --cov=src`

**Completion signal**: `docs(plan): add Test Suite Development for PDEV-001`[x]

---

### Phase 5: Finalize and Release

**Goal**: Prepare the module for distribution/use.

**Tasks**:

- [ ] **5.1** Perform final documentation check (ensure README/Spec alignment).
- [- [ ] **5.2** Bump version in `pyproject.toml`.
- [ ] **5.3** Reconcile with the change specification.

**Acceptance Criteria**:

- Must: Version bump is complete as per repo conventions.
- Must: Spec reconciliation performed.

**Files and modules**:

- `pyproject.toml` (updated)

**Tests**:

- Final end-to-end execution test.

**Completion signal**: `docs(plan): finalize and release PDEV-001`[x]

---

### Phase 3: CLI Interface Integration

**Goal**: Implement a command-line interface that utilizes the core engine and handles user arguments.

**Tasks**:

- [ ] **3.1** Use `argparse` (or similar) to implement `--a`, `--b`, and `--output` arguments.
- [ ] **3.2** Implement the CLI entry point to connect argument parsing, math execution, and file saving.

**Acceptance Criteria**:

- Must: Parse $a$, $b$, and output path without error (AC-F2-1).
- Must: Save the resulting plot to the specified destination (AC-F3-1).

**Files and modules**:

- `src/saddles_plotter/__main__.py` (new)
- `src/saddles_plotter/cli.py` (new)

**Tests**:

- Integration tests for CLI argument parsing.

**Completion signal**: `docs(plan): add CLI Interface Integration for PDEV-001`

---

### Phase 4: Test Suite Development & Verification

**Goal**: Complete the automated test suite to ensure high coverage and reliability.

**Tasks**:

- [ ] **4.1** Write unit tests for all modules (engine, CLI).
- [ ] **4.2** Implement edge case testing (e.g., zero coefficients, negative coefficients, invalid paths).
- [ ] **4.3** Run `pytest` with coverage reporting to ensure > 90% coverage.

**Acceptance Criteria**:

- Must: Achieve $> 90\%$ statement coverage (AC-NFR1-1).
- Should: Pass all tests under different coefficient scenarios.

**Files and modules**:

- `tests/test_engine.py` (new)
- `tests/test_cli.py` (new)

**Tests**:

- `pytest --cov=src`

**Completion signal**: `docs(plan): add Test Suite Development for PDEV-001`

---

### Phase 5: Finalize and Release

**Goal**: Prepare the module for distribution/use.

**Tasks**:

- [ ] **5.1** Perform final documentation check (ensure README/Spec alignment).
- [ ] **5.2** Bump version in `pyproject.toml`.
- [ ] **5.3** Reconcile with the change specification.

**Acceptance Criteria**:

- Must: Version bump is complete as per repo conventions.
- Must: Spec reconciliation performed.

**Files and modules**:

- `pyproject.toml` (updated)

**Tests**:

- Final end-to-end execution test.

**Completion signal**: `docs(plan): finalize and release PDEV-001`

---

## Test Scenarios

| ID | Scenario | Phases | AC |
|----|----------|--------|----|
| TS-1 | Valid coefficients produce a saved plot | 2, 3 | AC-F1-1, AC-F3-1 |
| TS-2 | Invalid CLI arguments raise error | 3 | AC-F2-1 |
| TS-3 | High coverage threshold check | 4 | AC-NFR1-1 |

## Artifacts and Links

| Artifact | Location | Type |
|----------|----------|------|
| Change specification | ./chg-PDEV-001-spec.md | Spec |
| Implementation Plan | ./PDEV-001-plan.md | Plan |

## Plan Revision Log

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-06-06 | plan-writer | Initial plan |

## Execution Log

| Phase | Status | Started | Completed | Commit | Notes |
|-------|--------|---------|-----------|--------|-------|
