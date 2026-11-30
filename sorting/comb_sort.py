from typing import List


SHRINK_FACTOR = 1.3


def comb_sort(values: List[int]) -> List[int]:
    sorted_values = list(values)
    gap = len(sorted_values)
    is_sorted = len(sorted_values) <= 1

    while not is_sorted:
        gap = _next_gap(gap)
        has_swapped = _swap_pairs_out_of_order(sorted_values, gap)
        is_sorted = gap == 1 and not has_swapped

    return sorted_values


def _next_gap(gap: int) -> int:
    return max(1, int(gap / SHRINK_FACTOR))


def _swap_pairs_out_of_order(values: List[int], gap: int) -> bool:
    has_swapped = False

    for current_position in range(len(values) - gap):
        compared_position = current_position + gap

        if values[current_position] > values[compared_position]:
            values[current_position], values[compared_position] = (
                values[compared_position],
                values[current_position],
            )
            has_swapped = True

    return has_swapped
