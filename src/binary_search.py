from typing import Any, List, Tuple

class UnsortedDataError(ValueError):
    """Raised when binary search is invoked on an unsorted collection."""
    pass

def is_sorted(data: List[Any]) -> bool:
    """Verifies non-decreasing monotonicity in O(n) time."""
    return all(data[i] <= data[i + 1] for i in range(len(data) - 1))

def binary_search(data: List[Any], target: Any, verify_sorted: bool = True) -> Tuple[int, int]:
    """
    Performs an iterative binary search on a monotonically sorted list.
    Iterative approach guarantees O(1) auxiliary space over recursive O(log n) stack space.

    Time Complexity: O(log n) worst/average case, O(1) best case.
    Space Complexity: O(1) auxiliary space.

    Args:
        data: A sorted list of comparable elements.
        target: The value to locate.
        verify_sorted: Enforces sorted precondition if True.

    Returns:
        A tuple containing (index_of_target, comparison_count).
    """
    if verify_sorted and not is_sorted(data):
        raise UnsortedDataError("Binary search requires a monotonically sorted dataset.")

    low = 0
    high = len(data) - 1
    comparisons = 0

    while low <= high:
        # Overflow-safe midpoint calculation
        mid = low + (high - low) // 2
        comparisons += 1

        if data[mid] == target:
            return mid, comparisons
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1, comparisons
