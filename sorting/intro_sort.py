from typing import List

from sorting.heap_sort import heap_sort
from sorting.insertion_sort import insertion_sort


INSERTION_SORT_THRESHOLD = 16


def intro_sort(values: List[int]) -> List[int]:
    sorted_values = list(values)
    _IntroSorter(sorted_values).sort()
    return sorted_values


class _IntroSorter:
    """Quick Sort que troca para Heap Sort quando a recursão fica profunda demais."""

    def __init__(self, values: List[int]) -> None:
        self._values = values

    def sort(self) -> None:
        depth_limit = 2 * max(1, len(self._values)).bit_length()
        self._sort_range(0, len(self._values), depth_limit)

    def _sort_range(self, start: int, end: int, depth_limit: int) -> None:
        if end - start <= INSERTION_SORT_THRESHOLD:
            self._values[start:end] = insertion_sort(self._values[start:end])
        elif depth_limit == 0:
            self._values[start:end] = heap_sort(self._values[start:end])
        else:
            pivot_position = self._partition(start, end)
            self._sort_range(start, pivot_position, depth_limit - 1)
            self._sort_range(pivot_position + 1, end, depth_limit - 1)

    def _partition(self, start: int, end: int) -> int:
        last_position = end - 1
        self._move_median_of_three_to(start, last_position)
        pivot_value = self._values[last_position]
        smaller_value_position = start

        for current_position in range(start, last_position):
            if self._values[current_position] < pivot_value:
                self._swap(current_position, smaller_value_position)
                smaller_value_position += 1

        self._swap(smaller_value_position, last_position)
        return smaller_value_position

    def _move_median_of_three_to(self, start: int, last_position: int) -> None:
        middle_position = (start + last_position) // 2
        candidate_positions = sorted(
            (start, middle_position, last_position),
            key=lambda position: self._values[position],
        )
        self._swap(candidate_positions[1], last_position)

    def _swap(self, first_position: int, second_position: int) -> None:
        self._values[first_position], self._values[second_position] = (
            self._values[second_position],
            self._values[first_position],
        )
