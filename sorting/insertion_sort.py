from typing import List


def insertion_sort(values: List[int]) -> List[int]:
    """Auxiliar do Bucket Sort e do Intro Sort; eficiente em listas pequenas."""
    sorted_values = list(values)

    for current_position in range(1, len(sorted_values)):
        current_value = sorted_values[current_position]
        comparison_position = current_position - 1

        while comparison_position >= 0 and sorted_values[comparison_position] > current_value:
            sorted_values[comparison_position + 1] = sorted_values[comparison_position]
            comparison_position -= 1

        sorted_values[comparison_position + 1] = current_value

    return sorted_values
