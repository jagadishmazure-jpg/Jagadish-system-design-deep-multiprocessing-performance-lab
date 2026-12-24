import pytest
from multiprocessing_perf.core import (partition, partition_round_robin,
    simulate_makespan, speedup, efficiency, amdahl_speedup,
    best_worker_count, timing_summary, sum_squares, northharvest_jobs)

def test_partition_covers_all_items():
    chunks = partition(list(range(10)), 3)
    assert [x for c in chunks for x in c] == list(range(10))

def test_partition_sizes_differ_by_at_most_one():
    sizes = [len(c) for c in partition(list(range(10)), 3)]
    assert sizes == [4, 3, 3]

def test_partition_more_workers_than_items():
    chunks = partition([1, 2], 4)
    assert chunks == [[1], [2], [], []]

def test_partition_rejects_zero_workers():
    with pytest.raises(ValueError):
        partition([1], 0)

def test_round_robin_deals_evenly():
    assert partition_round_robin(list(range(6)), 3) == [[0, 3], [1, 4], [2, 5]]

def test_round_robin_covers_all():
    chunks = partition_round_robin(list(range(11)), 4)
    assert sorted(x for c in chunks for x in c) == list(range(11))

def test_simulate_single_worker():
    r = simulate_makespan([100, 50, 25], 1)
    assert r["makespan_ms"] == 175

def test_simulate_balanced_jobs():
    r = simulate_makespan([100, 100, 100, 100], 2)
    assert r["worker_finish_ms"] == [200, 200]
    assert r["makespan_ms"] == 200

def test_simulate_overhead_can_hurt():
    jobs = northharvest_jobs()
    plain = simulate_makespan(jobs, 4)["makespan_ms"]
    heavy = simulate_makespan(jobs, 4, overhead_ms_per_worker=500)["makespan_ms"]
    assert heavy > plain

def test_simulate_per_job_overhead():
    r = simulate_makespan([10, 10], 2, overhead_ms_per_job=5)
    assert r["makespan_ms"] == 15

def test_speedup_basic():
    assert speedup(400, 100) == 4.0

def test_speedup_rejects_zero_parallel():
    with pytest.raises(ValueError):
        speedup(400, 0)

def test_efficiency_basic():
    assert efficiency(400, 125, 4) == pytest.approx(0.8)

def test_amdahl_all_parallel():
    assert amdahl_speedup(1.0, 4) == pytest.approx(4.0)

def test_amdahl_half_parallel_ceiling():
    # Even with infinite workers, 50% serial caps speedup at 2.
    assert amdahl_speedup(0.5, 1000) < 2.0
    assert amdahl_speedup(0.5, 1000) == pytest.approx(1.998, abs=0.01)

def test_amdahl_all_serial():
    assert amdahl_speedup(0.0, 8) == pytest.approx(1.0)

def test_amdahl_rejects_bad_fraction():
    with pytest.raises(ValueError):
        amdahl_speedup(1.5, 4)

def test_best_worker_count_without_overhead_uses_many():
    workers, makespan = best_worker_count([100] * 8, max_workers=8)
    assert workers == 8 and makespan == 100

def test_best_worker_count_with_overhead_stops_early():
    workers, _ = best_worker_count([100] * 8, max_workers=8,
                                  overhead_ms_per_worker=300)
    assert workers < 8

def test_timing_summary_fields():
    s = timing_summary(800, 250, 4)
    assert s["speedup"] == pytest.approx(3.2)
    assert s["efficiency"] == pytest.approx(0.8)
    assert s["saved_ms"] == 550

def test_sum_squares():
    assert sum_squares([1, 2, 3, 4]) == 30

def test_partitioned_sum_matches_whole():
    numbers = list(range(100))
    chunks = partition(numbers, 4)
    assert sum(sum_squares(c) for c in chunks) == sum_squares(numbers)
