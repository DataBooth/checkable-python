# Checkable Python

**Machine-checkable practices for analytics and AI code written with assistants** - still in Python, still boring on purpose.

Companion to the DataBooth series post
**[Making Python More Trusted (Without Leaving Python)](https://www.databooth.com.au/posts/making-python-more-trusted/)**.

“Checkable” here means claims a machine can fail loudly: types in CI, a few runtime rules on decision functions, property tests, and schema-checked edges. It is **not** full formal verification. Humans still own the specifications; agents draft plumbing and tests under those gates.

1. Separate **plumbing** (IO, wiring) from **decisions** (metric logic, scores, joins).
2. **Types in CI** with [ty](https://docs.astral.sh/ty/) (strict on decision packages).
3. A few **runtime rules** on decision functions ([icontract](https://icontract.readthedocs.io/)) - use judiciously.
4. **Property-based tests** ([Hypothesis](https://hypothesis.readthedocs.io/)) that attack those rules.
5. **Schema-checked boundaries** ([Pydantic](https://docs.pydantic.dev/)) on ingress/egress.
6. Deterministic tooling: [uv](https://docs.astral.sh/uv/), [Ruff](https://docs.astral.sh/ruff/), [prek](https://prek.j178.dev/).

Teaching repo, not a product. Prefer existing native libraries (Polars, DuckDB, …) for heavy compute; this project is about **structure and checkable claims**, not a new dataframe engine.

## Layout

```text
checkable-python/
├── README.md
├── pyproject.toml          # package + uv + ruff + ty + pytest
├── prek.toml               # git hooks (ruff, ty, pytest, builtins)
├── .python-version
├── justfile                # common recipes (macOS / Linux / Windows via just)
├── AGENTS.md               # short rules for coding agents
├── docs/caught-failures.md # how to see each gate fail on purpose
├── src/checkable_python/
│   ├── decisions/          # pure-ish decision logic + runtime rules
│   │   ├── metrics.py      # KPI helpers
│   │   ├── scores.py       # score combination / thresholds
│   │   └── joins.py        # pre-join key checks
│   ├── boundaries/         # Pydantic models at the edge
│   │   └── schemas.py
│   └── io/                 # load / save with schema validation
│       └── tables.py
├── tests/                  # unit + Hypothesis
├── data/fixtures/          # small known-good CSV / JSON
└── .github/workflows/ci.yml
```

## Quick start

Requires [uv](https://docs.astral.sh/uv/) and (optional) [just](https://github.com/casey/just) and [prek](https://prek.j178.dev/).

```bash
cd checkable-python
uv sync
uv run pytest
uv run ruff check .
uv run ty check
```

Or with just:

```bash
just setup
just check
```

Install git hooks (optional, local):

```bash
prek install
prek run --all-files
```

## What to look at first

| File | Why |
|------|-----|
| `src/checkable_python/decisions/metrics.py` | Runtime rules on a metric helper |
| `src/checkable_python/decisions/scores.py` | Bounded scores + mean with rules |
| `src/checkable_python/decisions/joins.py` | Unique keys before a merge |
| `src/checkable_python/boundaries/schemas.py` | Ingress/egress models |
| `src/checkable_python/io/tables.py` | Load CSV → validated rows |
| `tests/test_scores_hypothesis.py` | Property tests vs the same rules |
| `AGENTS.md` | What agents may change vs human-owned |

## Adoption order (mirror of the blog post)

1. Identify decision functions (here: `decisions/`).
2. Types + CI typecheck (`ty`).
3. Runtime rules on those functions only (`icontract`).
4. Hypothesis properties that encode the same ideas.
5. Schema validation at IO (`boundaries/` + `io/`).
6. Hooks/CI so agent PRs cannot skip the gates (`prek` + GitHub Actions).

## Agent-friendly contribution path

- **Human-owned:** runtime rules (`@require` / `@ensure`), Pydantic schemas, CI required checks.
- **Agent-ok:** plumbing, tests that strengthen (not weaken) rules, docs, fixture data.
- See `AGENTS.md` before opening an agent-driven PR.

## Related reading

- Series intro: [When AI Writes the Code, What Do We Trust?](https://www.databooth.com.au/posts/when-ai-writes-the-code/)
- This playbook: [Making Python More Trusted](https://www.databooth.com.au/posts/making-python-more-trusted/)
- Native libraries first: [Python Isn’t Always Enough](https://www.databooth.com.au/posts/python-isnt-always-enough/)
- Hooks layer: [Deterministic guardrails with prek](https://www.databooth.com.au/posts/deterministic-llm-guardrails-with-prek/)

## Licence

MIT (see `LICENSE`).
