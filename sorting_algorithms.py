from typing import List


class SortingAlgorithms:
    @staticmethod
    def bubble_sort(values: List[int]) -> List[int]:
        sorted_values = list(values)

        for current_position in range(len(sorted_values)):
            has_changed_value = False

            for comparison_position in range(0, len(sorted_values) - current_position - 1):
                next_position = comparison_position + 1

                if sorted_values[comparison_position] > sorted_values[next_position]:
                    sorted_values[comparison_position], sorted_values[next_position] = (
                        sorted_values[next_position],
                        sorted_values[comparison_position],
                    )
                    has_changed_value = True

            if not has_changed_value:
                break

        return sorted_values

    @staticmethod
    def selection_sort(values: List[int]) -> List[int]:
        sorted_values = list(values)

        for current_position in range(len(sorted_values)):
            smallest_value_position = current_position

            for comparison_position in range(current_position + 1, len(sorted_values)):
                if sorted_values[comparison_position] < sorted_values[smallest_value_position]:
                    smallest_value_position = comparison_position

            sorted_values[current_position], sorted_values[smallest_value_position] = (
                sorted_values[smallest_value_position],
                sorted_values[current_position],
            )

        return sorted_values

    @staticmethod
    def insertion_sort(values: List[int]) -> List[int]:
        sorted_values = list(values)

        for current_position in range(1, len(sorted_values)):
            current_value = sorted_values[current_position]
            comparison_position = current_position - 1

            while comparison_position >= 0 and sorted_values[comparison_position] > current_value:
                sorted_values[comparison_position + 1] = sorted_values[comparison_position]
                comparison_position -= 1

            sorted_values[comparison_position + 1] = current_value

        return sorted_values

    @staticmethod
    def merge_sort(values: List[int]) -> List[int]:
        return SortingAlgorithms._merge_sort_values(list(values))

    @staticmethod
    def _merge_sort_values(values: List[int]) -> List[int]:
        if len(values) <= 1:
            return values

        middle_position = len(values) // 2
        left_values = SortingAlgorithms._merge_sort_values(values[:middle_position])
        right_values = SortingAlgorithms._merge_sort_values(values[middle_position:])

        return SortingAlgorithms._merge_sorted_values(left_values, right_values)

    @staticmethod
    def _merge_sorted_values(left_values: List[int], right_values: List[int]) -> List[int]:
        merged_values = []
        left_position = 0
        right_position = 0

        while left_position < len(left_values) and right_position < len(right_values):
            if left_values[left_position] <= right_values[right_position]:
                merged_values.append(left_values[left_position])
                left_position += 1
            else:
                merged_values.append(right_values[right_position])
                right_position += 1

        merged_values.extend(left_values[left_position:])
        merged_values.extend(right_values[right_position:])

        return merged_values

    @staticmethod
    def quick_sort(values: List[int]) -> List[int]:
        sorted_values = list(values)
        SortingAlgorithms._quick_sort_range(sorted_values, 0, len(sorted_values) - 1)
        return sorted_values

    @staticmethod
    def _quick_sort_range(values: List[int], first_position: int, last_position: int) -> None:
        if first_position >= last_position:
            return

        pivot_position = SortingAlgorithms._partition_values(values, first_position, last_position)
        SortingAlgorithms._quick_sort_range(values, first_position, pivot_position - 1)
        SortingAlgorithms._quick_sort_range(values, pivot_position + 1, last_position)

    @staticmethod
    def _partition_values(values: List[int], first_position: int, last_position: int) -> int:
        pivot_value = values[last_position]
        smaller_value_position = first_position

        for current_position in range(first_position, last_position):
            if values[current_position] <= pivot_value:
                values[smaller_value_position], values[current_position] = (
                    values[current_position],
                    values[smaller_value_position],
                )
                smaller_value_position += 1

        values[smaller_value_position], values[last_position] = (
            values[last_position],
            values[smaller_value_position],
        )

        return smaller_value_position

    @staticmethod
    def heap_sort(values: List[int]) -> List[int]:
        sorted_values = list(values)
        value_count = len(sorted_values)

        for root_position in range(value_count // 2 - 1, -1, -1):
            SortingAlgorithms._heapify_values(sorted_values, value_count, root_position)

        for last_position in range(value_count - 1, 0, -1):
            sorted_values[0], sorted_values[last_position] = (
                sorted_values[last_position],
                sorted_values[0],
            )
            SortingAlgorithms._heapify_values(sorted_values, last_position, 0)

        return sorted_values

    @staticmethod
    def _heapify_values(values: List[int], heap_size: int, root_position: int) -> None:
        largest_value_position = root_position
        left_child_position = 2 * root_position + 1
        right_child_position = 2 * root_position + 2

        if left_child_position < heap_size and values[left_child_position] > values[largest_value_position]:
            largest_value_position = left_child_position

        if right_child_position < heap_size and values[right_child_position] > values[largest_value_position]:
            largest_value_position = right_child_position

        if largest_value_position == root_position:
            return

        values[root_position], values[largest_value_position] = (
            values[largest_value_position],
            values[root_position],
        )
        SortingAlgorithms._heapify_values(values, heap_size, largest_value_position)
