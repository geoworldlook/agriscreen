"""pytest entry point for the AgriScreen self-tests.

The checks live in `agriscreen/selftest.py` so that `python -m agriscreen selftest` works without pytest.
Here the same offline end-to-end run on synthetic data (no network, no keys) is split into separate tests.
They share one run of the pipeline and execute in file order, as in `selftest.main`.
"""

from pathlib import Path
from typing import Any, Dict, Tuple

import pytest

from agriscreen import selftest


@pytest.fixture(scope="module")
def run(tmp_path_factory: pytest.TempPathFactory) -> Tuple[Dict[str, Any], Dict[str, Any], Path]:
    out = tmp_path_factory.mktemp("agriscreen_selftest")
    rt, cfg, fakes = selftest.make_inputs(str(out))
    selftest.run_tasks(rt, cfg, fakes)
    return rt, cfg, out


def test_repeat_run_is_stable(run) -> None:
    rt, cfg, _ = run
    selftest.check_repeat(rt, cfg)


def test_w3b(run) -> None:
    rt, cfg, _ = run
    selftest.check_w3b(rt, cfg)


def test_water_and_weather(run) -> None:
    _, cfg, _ = run
    selftest.check_water_and_weather(cfg)


def test_experiments(run) -> None:
    rt, cfg, _ = run
    selftest.check_experiments(rt, cfg)


def test_panel(run) -> None:
    _, cfg, _ = run
    selftest.check_panel(cfg)


def test_units(run) -> None:
    _, cfg, out = run
    selftest.unit_tests(cfg, str(out))
