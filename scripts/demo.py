import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from multiprocessing_perf.core import northharvest_jobs, simulate_makespan, timing_summary, amdahl_speedup, best_worker_count, partition, sum_squares
jobs = northharvest_jobs()
serial = sum(jobs)
print(f"fictional jobs={len(jobs)} serial_ms={serial}")
for workers in (1, 2, 4, 8, 12):
    r = simulate_makespan(jobs, workers, overhead_ms_per_worker=15, overhead_ms_per_job=2)
    s = timing_summary(serial, r["makespan_ms"], workers)
    print(f"workers={workers:2d} makespan={r['makespan_ms']:.0f}ms speedup={s['speedup']} efficiency={s['efficiency']}")
print("best worker count in simulation:", best_worker_count(jobs, 12, overhead_ms_per_worker=15, overhead_ms_per_job=2))
print(f"Amdahl ceiling at 90% parallel, 8 workers: speedup={amdahl_speedup(0.9, 8):.2f} (never above 10)")
numbers = list(range(1000))
chunks = partition(numbers, 4)
print(f"partitioned sum of squares matches whole: {sum(sum_squares(c) for c in chunks) == sum_squares(numbers)}")
print("Note: deterministic simulation; no wall-clock claims are made.")
