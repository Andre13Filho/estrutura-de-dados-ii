from typing import List

from sorting.insertion_sort import insertion_sort


def bucket_sort(values: List[int]) -> List[int]:
    if len(values) <= 1:
        return list(values)

    minimum_value = min(values)
    value_range = max(values) - minimum_value + 1
    bucket_count = len(values)
    buckets: List[List[int]] = [[] for _ in range(bucket_count)]

    for value in values:
        bucket_position = (value - minimum_value) * bucket_count // value_range
        buckets[bucket_position].append(value)

    return [value for bucket in buckets for value in insertion_sort(bucket)]
