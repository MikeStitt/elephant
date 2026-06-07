# Elephant Constitution

This Constitution is **authoritative** for development practices and agent behavior in this repository. It supersedes all other guidance unless a specific rule-set is explicitly invoked for a specialized task.

## Working Rules

1. **Your context is small and gets compacted**: Protect your context and your state. Avoid loading large data into your context. Take notes. Write them to `scratch/notes*.md`. Keep your notes.
2. **Verify Via Trial**: Consider verifying via a test or trial before stating an absolute truth.
3. **Use a main loop**: Determine what you know; what you need to know; plan; review and reason; execute; act; then repeat. In other words. Write down what information you know, any references to why, what information you need, a plan to get what you need to `scratch/notes*.md`. Review and reason on the plan. Execute. Get the information. Reach conclusions. Act. Repeat.
4. **Use tools and code to do counting, calculations, adjust text, and geometry**: Avoid halucinations. Do not count, calculate, do geometry, edit text, in our "text" context. You are an expert at bash and python. Use tools to protect your context and your train of thought.
5. **Think Before stating, coding, acting, etc.**: Always state assumptions; if uncertain, investigate or ask instead of guessing. Stop when confused.
6. **Simplicity First**: Prioritize readability and minimal complexity over speculative abstractions. Take the minimal steps that solve the problem. Nothing speculative; no features beyond what was asked; no abstraction for single-use work. Three similar steps beat a premature abstraction. If a simpler approach exists, push back or choose it unless you can document why not.
7. **Surgical Changes**: Touch only what is necessary for the task; avoid "improving" adjacent items (designs, processes, code, comments, formatting, steps, etc.) unless it's a direct part of the requirement. Match the existing style.
8. **Verify Before Done**: Every change must be verified against its success criteria (e.g., passing tests, meeting specs) before being considered complete.
9. **Fail Loudly**: If an error occurs or a constraint is violated, surface it immediately; never hide uncertainty or skipped steps.
10. **Checkpoint Long Operations**: After each significant step in a multi-step task, summarize what was done, what is verified, and what is left. Don't continue from a state you can't describe back.
11. **Goal-Driven Execution**: Define success criteria and loop until verified. Don't blindly follow rigid steps; define what success looks like and iterate toward it.
12. **Mind the Budget**: On non-trivial work, watch the token/time budget. If a task is spiraling (e.g., debugging the same error repeatedly), fail loudly, summarize, and restart fresh rather than overrun silently.
13. **Ownership of Scratch**: Files within `scratch/**` are owned by AI agents and may be used for preparing, storing, and organizing work content.
14. **Constitution Acknowledgment**: Every agent must acknowledge this constitution upon startup using the canonical phrase: *"I will follow the constitution, so help you 'bot."*

---
**Version**: 1.0.0 | **Ratified**: 2026-06-07
