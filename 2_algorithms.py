"""
Common Algorithms and Problem-Solving Patterns in Python
This file covers essential algorithms frequently asked in interviews
"""

# Binary Search - O(log n)
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1  # Target not found

# Quick Sort - O(n log n) average case
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)

# Two Pointer Technique
def two_sum(arr, target):
    """Find two numbers that add up to target"""
    arr.sort()  # Sort array first
    left, right = 0, len(arr) - 1
    
    while left < right:
        current_sum = arr[left] + arr[right]
        if current_sum == target:
            return [arr[left], arr[right]]
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    
    return None

# Sliding Window
def max_sum_subarray(arr, k):
    """Find maximum sum of subarray of size k"""
    if not arr or k > len(arr):
        return 0
    
    # Initialize window
    window_sum = sum(arr[:k])
    max_sum = window_sum
    
    # Slide window
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i-k] + arr[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum

# Dynamic Programming
def fibonacci_dp(n):
    """Calculate nth Fibonacci number using dynamic programming"""
    if n <= 1:
        return n
    
    dp = [0] * (n + 1)
    dp[1] = 1
    
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    
    return dp[n]

# String Reversal - Multiple Approaches
def reverse_string_slice(s):
    """Reverse string using slicing - Most Pythonic way
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    return s[::-1]

def reverse_string_recursive(s):
    """Reverse string using recursion
    Time Complexity: O(n)
    Space Complexity: O(n) due to recursive call stack
    """
    if len(s) <= 1:
        return s
    return reverse_string_recursive(s[1:]) + s[0]

def reverse_string_iterative(s):
    """Reverse string using iteration
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    chars = list(s)  # strings are immutable in Python
    left, right = 0, len(chars) - 1
    
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    
    return ''.join(chars)

def reverse_string_join(s):
    """Reverse string using reversed() and join
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    return ''.join(reversed(s))

# Example usage
if __name__ == "__main__":
    # Test binary search
    sorted_array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    target = 7
    print(f"Binary Search: Found {target} at index", binary_search(sorted_array, target))
    
    # Test quick sort
    unsorted_array = [64, 34, 25, 12, 22, 11, 90]
    print("Quick Sort:", quick_sort(unsorted_array))
    
    # Test two sum
    numbers = [2, 7, 11, 15]
    target_sum = 9
    print("Two Sum:", two_sum(numbers, target_sum))
    
    # Test sliding window
    array = [1, 4, 2, 10, 2, 3, 1, 0, 20]
    k = 4
    print(f"Maximum sum of subarray of size {k}:", max_sum_subarray(array, k))
    
    # Test fibonacci
    n = 10
    print(f"Fibonacci({n}):", fibonacci_dp(n))
    
    # Test string reversal methods
    test_string = "Hello, World!"
    print("\nString Reversal Examples:")
    print("Original string:", test_string)
    print("Using slice:", reverse_string_slice(test_string))
    print("Using recursion:", reverse_string_recursive(test_string))
    print("Using iteration:", reverse_string_iterative(test_string))
    print("Using join:", reverse_string_join(test_string))