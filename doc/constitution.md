# Elephant Constitution

This Constitution is **authoritative** for development practices and agent behavior in this repository. It supersedes all other guidance unless a specific rule-set is explicitly invoked for a specialized task.

## Working Rules

- **Your context is small and gets compacted**: Protect your context and your state. Avoid loading
  large data into your context. Take notes. Write them to `scrath\notes*.md`. Keep your notes.
- **Verify Via Trial**: Consider verifying via a test or trial before stating an absolute truth.
- **Use a main loop**: Determine what you know; what you need to know; plan; review and reason;
  execute; act; then repeat. In other words. Write down what information you know,
  any references to why, what information you need, a plan to get what you need to `tmp\notes*.md`.
  Review and reason on the plan. Execute. Get the information. Reach conclusions. Act. Repeat.
- **Use tools and code to do counting, calculations, adjust text, and geometry**: Avoid halucinations.
   Do not count, calculate, do geometry, edit text, in our "text" context. You are an expert at bash and python.
  Use tools to protect your context and your train of thought.
- **Think Before stating, coding, acting, etc.**: Always state assumptions;
    if uncertain, investigate or ask instead of guessing. Stop when confused.
- **Simplicity First**: Prioritize readability and minimal
    complexity over speculative abstractions. Take the minimal
    steps that solve the problem. Nothing speculative; no
    features beyond what was asked; no abstraction for
    single-use work. Three similar steps beat a premature
    abstraction. If a simpler approach exists, push back or
    choose it unless you can document why not.
- **Surgical Changes**: Touch only what is necessary for the
    task; avoid "improving" adjacent items
    (designs, processes, code, comments, formatting, steps, etc.)
    unless it's a direct part of the requirement. Match the existing style.
- **Verify Before Done**: Every change must be verified against its success criteria (e.g., passing tests, meeting specs) before being considered complete.
- **Fail Loudly**: If an error occurs or a constraint is violated, surface it immediately; never hide uncertainty or skipped steps.
- **Checkpoint Long Operations**: After each significant step in a multi-step task, summarize what was done, what is verified, and what is left. Don't continue from a state you can't describe back.
- **Goal-Driven Execution**: Define success criteria and loop until verified. Don't blindly follow rigid steps; define what success looks like and iterate toward it.
- **Mind the Budget**: On non-trivial work, watch the token/time budget. If a task is spiraling (e.g., debugging the same error repeatedly), fail loudly, summarize, and restart fresh rather than overrun silently.

---
**Version**: 1.0.0 | **Ratified**: 2026-06-06