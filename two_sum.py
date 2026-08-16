def twosum(numbers, target):
    hashmap = {}
    for i, num in enumerate(numbers):
        diff = target - num
        if diff in hashmap:
            return (hashmap[diff], i)
        hashmap[num] = i
    return None

# Test cases
print("Test Case 1:")
result = twosum([2, 7, 11, 15], 9)
print(f"Input: [2, 7, 11, 15], Target: 9")
print(f"Output: {result}")
print(f"Expected: (0, 1) - numbers at indices 0 and 1 are 2 and 7, sum = 9")
print()

print("Test Case 2:")
result = twosum([3, 2, 4], 6)
print(f"Input: [3, 2, 4], Target: 6")
print(f"Output: {result}")
print(f"Expected: (1, 2) - numbers at indices 1 and 2 are 2 and 4, sum = 6")
print()

print("Test Case 3:")
result = twosum([3, 3],
                6)
print(f"Input: [3, 3], Target: 6")
print(f"Output: {result}")
print(f"Expected: (0, 1) - numbers at indices 0 and 1 are 3 and 3, sum = 6")
print()

print("Test Case 4:")
result = twosum([1, 2, 3], 10)
print(f"Input: [1, 2, 3], Target: 10")
print(f"Output: {result}")
print(f"Expected: None - no two numbers sum to 10")

