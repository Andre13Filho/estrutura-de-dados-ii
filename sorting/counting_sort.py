from typing import List


def counting_sort(values: List[int]) -> List[int]:
    if not values:
        return []

    minimum_value = min(values)
    end_positions = _end_position_of_each_value(values, minimum_value)
    sorted_values = [0] * len(values)

    # Percorrer de trás para frente mantém a ordenação estável.
    for value in reversed(values):
        count_position = value - minimum_value
        end_positions[count_position] -= 1
        sorted_values[end_positions[count_position]] = value

    return sorted_values


def _end_position_of_each_value(values: List[int], minimum_value: int) -> List[int]:
    counts = [0] * (max(values) - minimum_value + 1)

    for value in values:
        counts[value - minimum_value] += 1

    for count_position in range(1, len(counts)):
        counts[count_position] += counts[count_position - 1]

    return counts
