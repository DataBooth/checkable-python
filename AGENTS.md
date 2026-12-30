# Notes for coding agents

This repository demonstrates **machine-checkable Python practices** for analytics and AI code written with assistants.
Follow these rules on every change.

## Do

- Prefer editing plumbing (`io/`), tests, docs, and fixtures.
- Add tests that **strengthen** existing runtime rules and schemas.
- Keep decision functions small, pure, and typed.
- Run `uv run pytest`, `uv run ruff check .`, and `uv run ty check` before finishing.
- Prefer existing libraries for heavy data work; do not invent a dataframe engine here.

## Do not

- Weaken or delete `@require` / `@ensure` rules to make tests pass.
- Loosen Pydantic field constraints without an explicit human request.
- Skip CI checks or add `noqa` / type-ignore without a short justification comment.
- Rewrite the whole package layout in one PR.

## Human-owned surfaces

These need human review even if an agent drafts them:

1. Runtime rules on decision functions (`src/checkable_python/decisions/`).
2. Boundary schemas (`src/checkable_python/boundaries/`).
3. CI and hook configuration (`pyproject.toml` `[tool.prek]`, `.github/workflows/`).

## Suggested PR shape

One clear claim, for example: “Add Hypothesis coverage for `threshold_pass`” or
“Validate empty score list at the ScoreBatch boundary.”
