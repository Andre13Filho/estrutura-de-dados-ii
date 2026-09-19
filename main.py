from time import perf_counter
from typing import Callable, Dict, List, Tuple

from database import fetch_numbers, get_database_connection
from sorting_algorithms import SortingAlgorithms


SortMethod = Callable[[List[int]], List[int]]


def get_sort_methods() -> Dict[str, SortMethod]:
    return {
        "Bubble Sort": SortingAlgorithms.bubble_sort,
        "Selection Sort": SortingAlgorithms.selection_sort,
        "Insertion Sort": SortingAlgorithms.insertion_sort,
        "Merge Sort": SortingAlgorithms.merge_sort,
        "Quick Sort": SortingAlgorithms.quick_sort,
        "Heap Sort": SortingAlgorithms.heap_sort,
    }


def measure_sorting_time(sort_method: SortMethod, values: List[int]) -> Tuple[List[int], float]:
    start_time = perf_counter()
    sorted_values = sort_method(values)
    elapsed_time = perf_counter() - start_time
    return sorted_values, elapsed_time


def validate_sorted_values(original_values: List[int], sorted_values: List[int]) -> None:
    expected_values = sorted(original_values)

    if sorted_values != expected_values:
        raise ValueError("A sorting method returned an incorrect result.")


def print_benchmark_results(benchmark_results: List[Tuple[str, float]]) -> None:
    print("Sorting algorithm benchmark")
    print("-" * 38)
    print(f"{'Algorithm':<22} {'Time (seconds)':>15}")
    print("-" * 38)

    for algorithm_name, elapsed_time in benchmark_results:
        print(f"{algorithm_name:<22} {elapsed_time:>15.6f}")


def benchmark_sorting_methods(values: List[int]) -> List[Tuple[str, float]]:
    benchmark_results = []

    for algorithm_name, sort_method in get_sort_methods().items():
        sorted_values, elapsed_time = measure_sorting_time(sort_method, values)
        validate_sorted_values(values, sorted_values)
        benchmark_results.append((algorithm_name, elapsed_time))

    return benchmark_results


def run_benchmark() -> None:
    connection = get_database_connection()

    try:
        values = fetch_numbers(connection)
    finally:
        connection.close()

    if not values:
        raise ValueError("The random_numbers table does not contain any values.")

    benchmark_results = benchmark_sorting_methods(values)
    print_benchmark_results(benchmark_results)


if __name__ == "__main__":
    run_benchmark()
