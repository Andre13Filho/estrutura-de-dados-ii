from dataclasses import dataclass
from time import perf_counter
from typing import Dict, List

from sorting import SortMethod


MILLISECONDS_PER_SECOND = 1000


@dataclass(frozen=True)
class BenchmarkResult:
    method_name: str
    sorted_values: List[int]
    elapsed_milliseconds: float
    is_correct: bool


def benchmark_sort_methods(
    sort_methods: Dict[str, SortMethod],
    values: List[int],
) -> List[BenchmarkResult]:
    expected_values = sorted(values)
    return [
        measure_sort_method(method_name, sort_method, values, expected_values)
        for method_name, sort_method in sort_methods.items()
    ]


def measure_sort_method(
    method_name: str,
    sort_method: SortMethod,
    values: List[int],
    expected_values: List[int],
) -> BenchmarkResult:
    values_copy = list(values)

    start_time = perf_counter()
    sorted_values = sort_method(values_copy)
    elapsed_seconds = perf_counter() - start_time

    return BenchmarkResult(
        method_name=method_name,
        sorted_values=sorted_values,
        elapsed_milliseconds=elapsed_seconds * MILLISECONDS_PER_SECOND,
        is_correct=sorted_values == expected_values,
    )
