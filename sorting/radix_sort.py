from typing import List


NUMERIC_BASE = 10


def radix_sort(values: List[int]) -> List[int]:
    negative_magnitudes = [-value for value in values if value < 0]
    non_negative_values = [value for value in values if value >= 0]

    sorted_negatives = [-value for value in reversed(_sort_non_negative(negative_magnitudes))]
    return sorted_negatives + _sort_non_negative(non_negative_values)


def _sort_non_negative(values: List[int]) -> List[int]:
    if not values:
        return []

    sorted_values = list(values)
    maximum_value = max(sorted_values)
    digit_place = 1

    while maximum_value // digit_place > 0:
        sorted_values = _distribute_by_digit(sorted_values, digit_place)
        digit_place *= NUMERIC_BASE

    return sorted_values


def _distribute_by_digit(values: List[int], digit_place: int) -> List[int]:
    digit_buckets: List[List[int]] = [[] for _ in range(NUMERIC_BASE)]

    for value in values:
        digit = (value // digit_place) % NUMERIC_BASE
        digit_buckets[digit].append(value)

    return [value for bucket in digit_buckets for value in bucket]
