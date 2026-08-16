def remove_duplicates(arr):
    seen = set()
    result = []
    for item in arr:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

# Test cases
test1 = [1, 2, 3, 2, 1, 4, 5]
print("Input:", test1)
print("Output:", remove_duplicates(test1))  # Output: [1, 2, 3, 4, 5]