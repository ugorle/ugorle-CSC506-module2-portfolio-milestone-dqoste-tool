from typing import Any, List, Tuple

def linear_search(data: List[Any], target: Any) -> Tuple[int, int]:
    """
    Performs a sequential scan over an unsorted or sorted collection.
    
    Time Complexity: O(n) worst/average case, O(1) best case.
    Space Complexity: O(1) auxiliary space.

    Args:
        data: A list of comparable elements (unsorted or sorted).
        target: The value to locate.

    Returns:
        A tuple containing (index_of_target, comparison_count). 
        Returns (-1, comparison_count) if target is not found.
    """
    comparisons = 0
    for index, value in enumerate(data):
        comparisons += 1
        if value == target:
            return index, comparisons
            
    return -1, comparisons
