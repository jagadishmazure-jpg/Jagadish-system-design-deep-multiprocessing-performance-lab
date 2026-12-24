import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from multiprocessing_perf.core import partition, simulate_makespan, amdahl_speedup, northharvest_jobs
assert [x for c in partition(list(range(10)), 3) for x in c] == list(range(10))
jobs = northharvest_jobs()
assert simulate_makespan(jobs, 4)["makespan_ms"] < simulate_makespan(jobs, 1)["makespan_ms"]
assert amdahl_speedup(0.5, 1000) < 2.0
print("PASS multiprocessing gate: partitioning, makespan simulation, Amdahl ceiling verified")
