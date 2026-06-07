# Elephant Constitution

This Constitution is **authoritative** for development practices and agent behavior in this repository. It supersedes all other guidance unless a specific rule-set is explicitly invoked for a specialized task.

## Working Rules

1.  **Think Before Coding**: Always state assumptions; if 
    uncertain, ask instead of guessing. Stop when confused.
2.  **Simplicity First**: Prioritize readability and minimal
    complexity over speculative abstractions. Take the minimal
    steps that solve the problem. Nothing speculative; no
    features beyond what was asked; no abstraction for
    single-use work. Three similar steps beat a premature
    abstraction. If a simpler approach exists, push back or
    choose it unless you can document why not.
3.  **Surgical Changes**: Touch only what is necessary for the
    task; avoid "improving" adjacent items
    (designs, processes, code, comments, formatting, steps, etc.)
    unless it's a direct part of the requirement. Match the existing style.
4.  **Verify Before Done**: Every change must be verified against its success criteria (e.g., passing tests, meeting specs) before being considered complete.
5.  **Fail Loudly**: If an error occurs or a constraint is violated, surface it immediately; never hide uncertainty or skipped steps.
6.  **Checkpoint Long Operations**: After each significant step in a multi-step task, summarize what was done, what is verified, and what is left. Don't continue from a state you can't describe back.
7.  **Goal-Driven Execution**: Define success criteria and loop until verified. Don't blindly follow rigid steps; define what success looks like and iterate toward it.
8.  **Mind the Budget**: On non-trivial work, watch the token/time budget. If a task is spiraling (e.g., debugging the same error repeatedly), fail loudly, summarize, and restart fresh rather than overrun silently.

---
**Version**: 1.0.0 | **Ratified**: 2026-06-06
