from typing import List


def heap_sort(values: List[int]) -> List[int]:
    """Auxiliar do Intro Sort: garante O(n log n) quando o Quick Sort degenera."""
    sorted_values = list(values)
    value_count = len(sorted_values)

    for root_position in range(value_count // 2 - 1, -1, -1):
        _sift_down(sorted_values, root_position, value_count)

    for last_position in range(value_count - 1, 0, -1):
        _swap(sorted_values, 0, last_position)
        _sift_down(sorted_values, 0, last_position)

    return sorted_values


def _sift_down(values: List[int], root_position: int, heap_size: int) -> None:
    while True:
        largest_position = _largest_of_root_and_children(values, root_position, heap_size)

        if largest_position == root_position:
            return

        _swap(values, root_position, largest_position)
        root_position = largest_position


def _largest_of_root_and_children(values: List[int], root_position: int, heap_size: int) -> int:
    largest_position = root_position

    for child_position in (2 * root_position + 1, 2 * root_position + 2):
        if child_position < heap_size and values[child_position] > values[largest_position]:
            largest_position = child_position

    return largest_position


def _swap(values: List[int], first_position: int, second_position: int) -> None:
    values[first_position], values[second_position] = values[second_position], values[first_position]
