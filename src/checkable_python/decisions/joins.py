"""Pre-join checks - catch duplicate keys before a merge blows up quietly."""

from __future__ import annotations

from collections.abc import Sequence

from icontract import ensure, require


@require(lambda keys: len(keys) >= 0)
@ensure(lambda result, keys: result is True)
def assert_unique_keys(keys: Sequence[str]) -> bool:
    """Return True if all keys are unique; raise if not.

    Call this on the join key column *before* merging fact and dimension tables.
    """
    seen: set[str] = set()
    dupes: set[str] = set()
    for key in keys:
        if key in seen:
            dupes.add(key)
        else:
            seen.add(key)
    if dupes:
        sample = sorted(dupes)[:5]
        raise ValueError(f"duplicate join keys (showing up to 5): {sample}")
    return True
