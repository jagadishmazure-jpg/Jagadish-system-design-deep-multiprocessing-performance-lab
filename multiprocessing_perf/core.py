"""Work partitioning, overhead-aware makespan simulation, speedup maths.

Fictional NorthHarvest compute jobs, offline, standard library only.
"""
import math


def partition(items, workers):
    """Split items into `workers` contiguous chunks, sizes differ by <= 1."""
    if workers < 1:
        raise ValueError("workers must be at least 1")
    items = list(items)
    base, extra = divmod(len(items), workers)
    chunks, start = [], 0
    for i in range(workers):
        size = base + (1 if i < extra else 0)
        chunks.append(items[start:start + size])
        start += size
    return chunks


def partition_round_robin(items, workers):
    """Deal items to workers one by one; balances uneven item costs better."""
    if workers < 1:
        raise ValueError("workers must be at least 1")
    chunks = [[] for _ in range(workers)]
    for i, item in enumerate(items):
        chunks[i % workers].append(item)
    return chunks


def simulate_makespan(job_ms, workers, overhead_ms_per_worker=0,
                      overhead_ms_per_job=0):
    """Simulation: jobs are dealt round-robin; each worker pays overhead.

    Returns per-worker finish times and the makespan (slowest worker).
    """
    if workers < 1:
        raise ValueError("workers must be at least 1")
    # Spawning workers is serial work on the main process, so the start
    # delay grows with the worker count; that is what eventually makes
    # adding workers stop paying off.
    loads = [float(overhead_ms_per_worker) * workers] * workers
    for i, ms in enumerate(job_ms):
        loads[i % workers] += ms + overhead_ms_per_job
    return {"worker_finish_ms": loads,
            "makespan_ms": max(loads) if loads else 0.0}


def speedup(serial_ms, parallel_ms):
    if parallel_ms <= 0:
        raise ValueError("parallel time must be positive")
    return serial_ms / parallel_ms


def efficiency(serial_ms, parallel_ms, workers):
    if workers < 1:
        raise ValueError("workers must be at least 1")
    return speedup(serial_ms, parallel_ms) / workers


def amdahl_speedup(parallel_fraction, workers):
    """Ceiling on speedup when part of the work stays serial."""
    if not 0 <= parallel_fraction <= 1:
        raise ValueError("parallel_fraction must be in [0, 1]")
    if workers < 1:
        raise ValueError("workers must be at least 1")
    serial = 1 - parallel_fraction
    return 1.0 / (serial + parallel_fraction / workers)


def best_worker_count(job_ms, max_workers, overhead_ms_per_worker=0,
                      overhead_ms_per_job=0):
    """Try 1..max_workers in the simulation; return (workers, makespan)."""
    best = None
    for w in range(1, max_workers + 1):
        m = simulate_makespan(job_ms, w, overhead_ms_per_worker,
                              overhead_ms_per_job)["makespan_ms"]
        if best is None or m < best[1]:
            best = (w, m)
    return best


def timing_summary(serial_ms, parallel_ms, workers):
    return {
        "serial_ms": serial_ms,
        "parallel_ms": parallel_ms,
        "workers": workers,
        "speedup": round(speedup(serial_ms, parallel_ms), 3),
        "efficiency": round(efficiency(serial_ms, parallel_ms, workers), 3),
        "saved_ms": serial_ms - parallel_ms,
    }


def sum_squares(numbers):
    """A small pure compute job, safe to send to a worker process."""
    return sum(n * n for n in numbers)


def northharvest_jobs():
    # Fictional nightly pricing-recompute jobs, durations in ms.
    return [120, 95, 140, 80, 110, 130, 90, 105, 125, 85, 115, 100]
