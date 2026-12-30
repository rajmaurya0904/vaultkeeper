"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import vaultkeeper


def test_version_is_set() -> None:
    assert vaultkeeper.__version__
