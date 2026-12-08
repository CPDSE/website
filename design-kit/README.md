## How the AI check works (no CI needed)

AI coding tools read `AGENTS.md` / `CLAUDE.md` automatically, so they follow the rules
while building and must report their design decisions at the end.

To have AI review a change before pushing, tell your tool:
"Review my changes against DESIGN_PRINCIPLES.md and tell me what to simplify."

The PR template makes the author answer the design questions and attach screenshots.
The human reviewer then uses the same checklist.
