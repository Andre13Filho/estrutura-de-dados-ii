import unittest

from benchmark import benchmark_sort_methods
from report import format_preview, format_report


def broken_sort(values):
    return list(values)


class BenchmarkTest(unittest.TestCase):
    def test_marks_correct_method_as_correct(self):
        results = benchmark_sort_methods({"Python": sorted}, [3, 1, 2])
        self.assertTrue(results[0].is_correct)

    def test_marks_wrong_method_as_incorrect(self):
        results = benchmark_sort_methods({"Quebrado": broken_sort}, [3, 1, 2])
        self.assertFalse(results[0].is_correct)

    def test_each_method_receives_its_own_copy(self):
        received_lists = []
        record_and_sort = lambda values: received_lists.append(values) or sorted(values)
        original_values = [3, 1, 2]

        benchmark_sort_methods({"A": record_and_sort, "B": record_and_sort}, original_values)

        self.assertIsNot(received_lists[0], received_lists[1])
        self.assertIsNot(received_lists[0], original_values)


class ReportTest(unittest.TestCase):
    def test_report_shows_ok_and_erro(self):
        results = benchmark_sort_methods({"Certo": sorted, "Quebrado": broken_sort}, [2, 1])
        report = format_report(results, value_count=2)
        self.assertIn("OK", report)
        self.assertIn("ERRO", report)

    def test_long_preview_shows_first_and_last_values(self):
        self.assertEqual(format_preview(list(range(20))), "0, 1, 2, 3, 4 ... 15, 16, 17, 18, 19")


if __name__ == "__main__":
    unittest.main()
