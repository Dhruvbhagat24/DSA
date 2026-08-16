def missing_number(nums):
    n = len(nums)
    total_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return total_sum - actual_sum

# Test cases
test1 = [0, 1]
print("\nInput:", test1)    
print("Missing number:", missing_number(test1))