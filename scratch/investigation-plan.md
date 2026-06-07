# Investigation Plan: Mesh-Atlas Markdown Standards

**Objective**: Extract documentation standards from `mesh-atlas` to inform our transition.

## Phase 1: Data Collection (The "What")
- **Analyze High-Level Governance**: Read `.specify/memory/constitution.md` from `mesh-atlas` to identify any documented guidelines for documentation/style.
- **Audit Configuration Files**: Scan the root of `mesh-atlas` for linter configs (e.g., `.markdownlint.yml`, `.editorconfig`, or pre-commit hooks) that define automated rules.
- **Visual Inspection**: Sample existing `.md` files in `mesh-atlas` to observe implicit conventions (line wraps, heading styles, list formatting).

## Phase 2: Synthesis & Process Monitoring (The "How")
- **Agentary Standards**: Every agent involved in this task—including any subagents spawned—must explicitly agree to follow the project's Constitution and state: *"I will follow the constitution, so help you 'bot."* Sub-agents must be prompted with this same requirement from their parent agent.
- **Progress & Loop Detection**: To prevent execution loops (e.g., tool call failures or logic cycles), supervising agents must record a `start_time` for each task phase and monitor progress against that clock. 
- **Categorization**: Separate findings into "Automated/Linter Rules" and "Manual/Stylistic Conventions".
- **Summary Generation**: Create a structured summary of the discovered standards to be returned for integration into `doc/constitution.md`.
