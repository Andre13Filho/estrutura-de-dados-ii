import random
import unittest

from sorting import SORT_METHODS


class SortMethodsTest(unittest.TestCase):
    def assert_every_method_sorts(self, values):
        for method_name, sort_method in SORT_METHODS.items():
            with self.subTest(method=method_name):
                self.assertEqual(sort_method(list(values)), sorted(values))

    def test_empty_list(self):
        self.assert_every_method_sorts([])

    def test_single_value(self):
        self.assert_every_method_sorts([42])

    def test_already_sorted(self):
        self.assert_every_method_sorts(list(range(200)))

    def test_reverse_order(self):
        self.assert_every_method_sorts(list(range(200, 0, -1)))

    def test_repeated_values(self):
        self.assert_every_method_sorts([5, 3, 5, 1, 3, 5, 1, 1])

    def test_all_values_equal(self):
        self.assert_every_method_sorts([7] * 50)

    def test_negative_values(self):
        self.assert_every_method_sorts([3, -10, 0, -1, 25, -10, 8])

    def test_random_values_like_the_database(self):
        random_generator = random.Random(2026)
        values = [random_generator.randint(1, 1_000_000) for _ in range(10_000)]
        self.assert_every_method_sorts(values)

    def test_input_list_is_not_modified(self):
        original_values = [9, 2, 7, 2, 1]
        for method_name, sort_method in SORT_METHODS.items():
            with self.subTest(method=method_name):
                values = list(original_values)
                sort_method(values)
                self.assertEqual(values, original_values)


if __name__ == "__main__":
    unittest.main()
