# Failures this repo is designed to catch

Dogfooding tip: break something on purpose, run the matching command, confirm it fails loudly, then revert.

## Already covered by tests (happy path = green)

| Failure mode | Example | How it is caught |
|--------------|---------|------------------|
| Negative / impossible metric inputs | `conversion_rate(5, 3)` | `icontract` `ViolationError` in unit tests |
| Empty or out-of-range scores | `mean_score([])`, `mean_score([1.5])` | runtime rules + unit tests |
| Duplicate join keys | `assert_unique_keys(["a", "a"])` | `ValueError` in unit tests |
| Bad ingress schema | `ScoreBatch(scores=[2.0])` | Pydantic `ValidationError` |
| Property drift | mean outside input range | Hypothesis in `test_scores_hypothesis.py` |

Run:

```bash
uv run pytest -q
```

## Layer A hooks (`prek.toml`)

After `prek install` (once per clone):

```bash
prek run --all-files
# or
just hooks
```

| Hook | Catches |
|------|---------|
| trailing-whitespace / end-of-file-fixer | noisy diffs agents leave behind |
| check-toml / check-yaml | broken config |
| ruff check / format | lint and style drift |
| ty check | type errors on decision packages |
| pytest | logic / rule / schema regressions |

CI (`.github/workflows/ci.yml`) runs the same ruff + ty + pytest gates on every PR.

## Try-it: deliberate breaks (revert after)

**Runtime rule**

```bash
uv run python -c "from checkable_python.decisions.metrics import conversion_rate; conversion_rate(3, 1)"
# icontract.errors.ViolationError: conversions <= trials
```

**Schema**

```bash
uv run python -c "from checkable_python.boundaries.schemas import ScoreBatch; ScoreBatch(label='x', scores=[1.2])"
# pydantic.ValidationError
```

**Types** (temporary edit)

```bash
# In decisions/metrics.py change return type hint to -> str, then:
uv run ty check
```

**Lint**

```bash
echo 'x=1' >> src/checkable_python/decisions/metrics.py   # missing spaces; bad style
uv run ruff check src/checkable_python/decisions/metrics.py
git checkout -- src/checkable_python/decisions/metrics.py
```

## What is *not* covered yet (optional next examples)

- Train/test leakage helper with a rule that forbids label columns in features
- Pandera (or similar) table schema on a small Polars/pandas frame
- A “weakened contract” regression test that fails CI if someone deletes `@require`
- Agent simulation: a branch that “fixes” a test by loosening a rule (should be rejected in review)

Enough exists to dogfood the core loop; those items deepen the teaching story.
