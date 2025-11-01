"""
Selection Sort Implementation with Multiple Variants
==================================================

This module provides comprehensive implementations of Selection Sort algorithm
including basic, optimized, and analytical variants with detailed complexity analysis.

Author: OpenHands AI Assistant
Date: 2025-11-01
"""

import time
import random
from typing import List, Tuple, Any, Callable


def selection_sort_basic(arr: List[Any]) -> None:
    """
    Basic Selection Sort implementation.
    
    Time Complexity: O(n²) - Θ(n²) in all cases
    Space Complexity: O(1) - In-place sorting
    Stability: Unstable
    
    Args:
        arr: List of comparable elements to sort in-place
    """
    n = len(arr)
    
    for i in range(n - 1):
        # Find minimum element index in remaining unsorted array
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        
        # Swap minimum element with current position
        arr[i], arr[min_idx] = arr[min_idx], arr[i]


def selection_sort_with_stats(arr: List[Any]) -> Tuple[None, dict]:
    """
    Selection Sort with detailed operation statistics.
    
    Returns:
        Tuple containing None and statistics dictionary
    """
    n = len(arr)
    stats = {
        'comparisons': 0,
        'swaps': 0,
        'iterations': 0
    }
    
    for i in range(n - 1):
        stats['iterations'] += 1
        min_idx = i
        
        for j in range(i + 1, n):
            stats['comparisons'] += 1
            if arr[j] < arr[min_idx]:
                min_idx = j
        
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            stats['swaps'] += 1
    
    return None, stats


def bidirectional_selection_sort(arr: List[Any]) -> None:
    """
    Optimized bidirectional Selection Sort.
    
    Finds both minimum and maximum elements in each pass,
    reducing the number of iterations by approximately half.
    
    Time Complexity: O(n²) - same asymptotic complexity but ~50% fewer iterations
    Space Complexity: O(1)
    """
    left = 0
    right = len(arr) - 1
    
    while left < right:
        min_idx = left
        max_idx = right
        
        # Single pass to find both min and max
        for i in range(left, right + 1):
            if arr[i] < arr[min_idx]:
                min_idx = i
            if arr[i] > arr[max_idx]:
                max_idx = i
        
        # Handle edge case: min element is at right boundary
        if min_idx == right:
            min_idx = max_idx
        
        # Place minimum at left boundary
        arr[left], arr[min_idx] = arr[min_idx], arr[left]
        
        # Adjust max_idx if it was pointing to the left element
        if max_idx == left:
            max_idx = min_idx
        
        # Place maximum at right boundary
        arr[right], arr[max_idx] = arr[max_idx], arr[right]
        
        left += 1
        right -= 1


def recursive_selection_sort(arr: List[Any], start: int = 0) -> None:
    """
    Recursive implementation of Selection Sort.
    
    Demonstrates the recursive nature of the selection process.
    
    Args:
        arr: Array to sort
        start: Starting index for current recursive call
    """
    if start >= len(arr) - 1:
        return
    
    # Find minimum element in remaining array
    min_idx = start
    for i in range(start + 1, len(arr)):
        if arr[i] < arr[min_idx]:
            min_idx = i
    
    # Swap and recurse
    arr[start], arr[min_idx] = arr[min_idx], arr[start]
    recursive_selection_sort(arr, start + 1)


def selection_sort_generic(arr: List[Any], key: Callable = None, reverse: bool = False) -> None:
    """
    Generic Selection Sort with custom comparison function.
    
    Args:
        arr: Array to sort
        key: Function to extract comparison key from elements
        reverse: If True, sort in descending order
    """
    n = len(arr)
    
    for i in range(n - 1):
        target_idx = i
        
        for j in range(i + 1, n):
            val_j = arr[j] if key is None else key(arr[j])
            val_target = arr[target_idx] if key is None else key(arr[target_idx])
            
            if reverse:
                condition = val_j > val_target
            else:
                condition = val_j < val_target
            
            if condition:
                target_idx = j
        
        arr[i], arr[target_idx] = arr[target_idx], arr[i]


class SelectionSortAnalyzer:
    """
    Comprehensive analysis tool for Selection Sort performance.
    """
    
    @staticmethod
    def benchmark_variants(sizes: List[int] = None) -> dict:
        """
        Benchmark different Selection Sort variants.
        
        Args:
            sizes: List of array sizes to test
            
        Returns:
            Dictionary containing benchmark results
        """
        if sizes is None:
            sizes = [100, 200, 400, 800]
        
        variants = {
            'basic': selection_sort_basic,
            'bidirectional': bidirectional_selection_sort,
            'recursive': recursive_selection_sort
        }
        
        results = {variant: [] for variant in variants}
        
        for size in sizes:
            test_data = [random.randint(1, 1000) for _ in range(size)]
            
            for variant_name, sort_func in variants.items():
                arr_copy = test_data.copy()
                
                start_time = time.perf_counter()
                sort_func(arr_copy)
                end_time = time.perf_counter()
                
                results[variant_name].append(end_time - start_time)
        
        return {'sizes': sizes, 'times': results}
    
    @staticmethod
    def verify_complexity(max_size: int = 1000, step: int = 100) -> List[Tuple[int, float]]:
        """
        Empirically verify O(n²) time complexity.
        
        Returns:
            List of (size, time) tuples for complexity analysis
        """
        results = []
        
        for size in range(step, max_size + 1, step):
            arr = [random.randint(1, 1000) for _ in range(size)]
            
            start_time = time.perf_counter()
            selection_sort_basic(arr)
            end_time = time.perf_counter()
            
            results.append((size, end_time - start_time))
        
        return results
    
    @staticmethod
    def analyze_best_worst_cases(size: int = 500) -> dict:
        """
        Analyze performance on best and worst case inputs.
        
        Args:
            size: Size of test arrays
            
        Returns:
            Dictionary with timing results for different input types
        """
        # Best case: already sorted
        sorted_arr = list(range(size))
        
        # Worst case: reverse sorted
        reverse_arr = list(range(size, 0, -1))
        
        # Average case: random
        random_arr = [random.randint(1, 1000) for _ in range(size)]
        
        cases = {
            'sorted': sorted_arr,
            'reverse': reverse_arr,
            'random': random_arr
        }
        
        results = {}
        
        for case_name, arr in cases.items():
            test_arr = arr.copy()
            
            start_time = time.perf_counter()
            _, stats = selection_sort_with_stats(test_arr)
            end_time = time.perf_counter()
            
            results[case_name] = {
                'time': end_time - start_time,
                'stats': stats
            }
        
        return results


def demonstrate_selection_sort():
    """
    Demonstration function showing various Selection Sort implementations.
    """
    print("Selection Sort Demonstration")
    print("=" * 50)
    
    # Test data
    test_arrays = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 2, 4, 6, 1, 3],
        [1],
        [],
        [3, 3, 3, 3]
    ]
    
    for i, arr in enumerate(test_arrays):
        print(f"\nTest Case {i + 1}: {arr}")
        
        # Basic sort
        arr_copy = arr.copy()
        selection_sort_basic(arr_copy)
        print(f"Basic Sort Result: {arr_copy}")
        
        # Sort with statistics
        arr_copy = arr.copy()
        _, stats = selection_sort_with_stats(arr_copy)
        print(f"Statistics: {stats}")
        
        # Bidirectional sort
        arr_copy = arr.copy()
        bidirectional_selection_sort(arr_copy)
        print(f"Bidirectional Result: {arr_copy}")


if __name__ == "__main__":
    demonstrate_selection_sort()
    
    # Performance analysis
    print("\n" + "=" * 50)
    print("Performance Analysis")
    print("=" * 50)
    
    analyzer = SelectionSortAnalyzer()
    
    # Benchmark variants
    benchmark_results = analyzer.benchmark_variants([100, 200, 400])
    print("\nBenchmark Results:")
    for variant, times in benchmark_results['times'].items():
        print(f"{variant.capitalize()}: {times}")
    
    # Analyze different input cases
    case_analysis = analyzer.analyze_best_worst_cases(200)
    print("\nInput Case Analysis:")
    for case, result in case_analysis.items():
        print(f"{case.capitalize()}: {result['time']:.6f}s, {result['stats']}")