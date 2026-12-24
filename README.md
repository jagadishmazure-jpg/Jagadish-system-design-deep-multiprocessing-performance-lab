# Jagadish-system-design-deep-multiprocessing-performance-lab

By Aventure Cloud

## Multiprocessing and Performance Modelling

Partitioning fictional NorthHarvest compute work across workers, simulating makespan with overhead, and the timing-summary maths: speedup, efficiency, and Amdahl's law ceiling. A small real multiprocessing pool run is included in the demo only.

All data is fictional (NorthHarvest) and offline. Standard library only;
no keys, no live services.

## Run it

```bash
python3 scripts/demo.py
python3 scripts/eval_gate.py
uv run --with pytest python -m pytest -q
```

The demo prints the real behaviour of the code. The evaluation gate checks
that behaviour and prints PASS only when every check holds.

## Layout

- `multiprocessing_perf/core.py` — the implementation
- `tests/test_core.py` — the test suite
- `scripts/demo.py` — runnable demonstration
- `scripts/eval_gate.py` — evaluation gate

## Honest limits

Tests use the deterministic simulation and exact arithmetic, never wall-clock assertions, so they cannot flake on a loaded machine. Real pool timing varies by machine and is shown in the demo as an observation, not a claim.
