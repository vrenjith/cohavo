"""
Common Data Structures in Python
This file covers essential data structures frequently asked in interviews
"""

# Lists - Dynamic arrays
def list_operations():
    # Creating and basic operations
    numbers = [1, 2, 3, 4, 5]
    numbers.append(6)        # Add to end: O(1)
    numbers.insert(0, 0)     # Insert at position: O(n)
    numbers.pop()           # Remove from end: O(1)
    numbers.remove(3)       # Remove first occurrence: O(n)
    
    # List slicing
    first_three = numbers[:3]    # Get first three elements
    last_two = numbers[-2:]      # Get last two elements
    
    # List comprehension
    squares = [x*x for x in range(10)]
    even_numbers = [x for x in range(10) if x % 2 == 0]
    
    return numbers, squares, even_numbers

# Dictionaries (Hash Maps)
def dictionary_operations():
    # Creating and basic operations
    student = {
        'name': 'John',
        'age': 20,
        'grades': [85, 90, 92]
    }
    
    # Adding/updating key-value pairs
    student['email'] = 'john@example.com'    # O(1)
    student['age'] = 21                      # O(1)
    
    # Dictionary comprehension
    square_dict = {x: x*x for x in range(5)}
    
    return student, square_dict

# Sets
def set_operations():
    # Creating and basic operations
    set1 = {1, 2, 3, 4, 5}
    set2 = {4, 5, 6, 7, 8}
    
    # Set operations
    union = set1.union(set2)                 # Elements in either set
    intersection = set1.intersection(set2)    # Elements in both sets
    difference = set1.difference(set2)        # Elements in set1 but not in set2
    
    # Adding and removing elements
    set1.add(6)       # O(1)
    set1.remove(1)    # O(1)
    
    return union, intersection, difference

# Example usage
if __name__ == "__main__":
    # Test list operations
    nums, squares, evens = list_operations()
    print("List operations results:", nums, squares, evens)
    
    # Test dictionary operations
    student_dict, squares_dict = dictionary_operations()
    print("Dictionary operations results:", student_dict, squares_dict)
    
    # Test set operations
    union_set, intersection_set, diff_set = set_operations()
    print("Set operations results:", union_set, intersection_set, diff_set)