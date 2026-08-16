def largest(arr):
    largest_element = float('-inf')  # Initialize to negative infinity
    for num in arr:
        if num > largest_element:
            largest_element = num
    return largest_element

# Test cases
print("Test Case 1:")
result = largest([3, 7, 2, 9, 1])
print(f"Input: [3, 7, 2, 9, 1]")
print(f"Output: {result}")
print(f"Expected: 9")
print()

print("Test Case 2:")
result = largest([-5, -2, -10, -1])
print(f"Input: [-5, -2, -10, -1]")
print(f"Output: {result}")
print(f"Expected: -1")
print()

print("Test Case 3:")
result = largest([42])
print(f"Input: [42]")
print(f"Output: {result}")
print(f"Expected: 42")
print()

print("Test Case 4:")
result = largest([0, 0, 0, 0])
print(f"Input: [0, 0, 0, 0]")
print(f"Output: {result}")
print(f"Expected: 0")
print()

print("Test Case 5:")
result = largest([100, 50, 75, 200, 25])
print(f"Input: [100, 50, 75, 200, 25]")
print(f"Output: {result}")
print(f"Expected: 200")