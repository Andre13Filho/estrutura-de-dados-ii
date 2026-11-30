from typing import Callable, Dict, List

from sorting.bucket_sort import bucket_sort
from sorting.comb_sort import comb_sort
from sorting.counting_sort import counting_sort
from sorting.intro_sort import intro_sort
from sorting.radix_sort import radix_sort
from sorting.tree_sort import tree_sort


SortMethod = Callable[[List[int]], List[int]]

SORT_METHODS: Dict[str, SortMethod] = {
    "Bucket Sort": bucket_sort,
    "Comb Sort": comb_sort,
    "Counting Sort": counting_sort,
    "Intro Sort": intro_sort,
    "Radix Sort": radix_sort,
    "Tree Sort": tree_sort,
}
