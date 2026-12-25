import pytest
from src.linear_search import linear_search
from src.binary_search import binary_search, UnsortedDataError

class TestLinearSearch:
    def test_unsorted_array_found(self):
        data = [42, 7, 19, 3, 88, 15]
        idx, comps = linear_search(data, 88)
        assert idx == 4
        assert comps == 5

    def test_best_case_first_element(self):
        data = [10, 20, 30, 40]
        idx, comps = linear_search(data, 10)
        assert idx == 0
        assert comps == 1

    def test_worst_case_not_found(self):
        data = [5, 1, 9, 2, 8]
        idx, comps = linear_search(data, 99)
        assert idx == -1
        assert comps == len(data)

    def test_empty_array(self):
        idx, comps = linear_search([], 10)
        assert idx == -1
        assert comps == 0


class TestBinarySearch:
    def test_sorted_array_found_middle(self):
        data = [10, 20, 30, 40, 50, 60, 70]
        idx, comps = binary_search(data, 40)
        assert idx == 3
        assert comps == 1  # Best case: exact midpoint on first check

    def test_sorted_array_boundaries(self):
        data = [2, 4, 6, 8, 10, 12, 14, 16]
        assert binary_search(data, 2)[0] == 0
        assert binary_search(data, 16)[0] == 7

    def test_worst_case_logarithmic_bound(self):
        # For n = 10,000, max comparisons must be <= floor(log2(10000)) + 1 = 14
        data = list(range(10000))
        idx, comps = binary_search(data, -5)
        assert idx == -1
        assert comps <= 14

    def test_unsorted_array_raises_error(self):
        unsorted_data = [10, 5, 20, 15, 30]
        with pytest.raises(UnsortedDataError):
            binary_search(unsorted_data, 20, verify_sorted=True)

    def test_empty_array(self):
        idx, comps = binary_search([], 42)
        assert idx == -1
        assert comps == 0

    def test_single_element_array(self):
        assert binary_search([99], 99) == (0, 1)
        assert binary_search([99], 10) == (-1, 1)
