def moveZeroes(nums):
    """
    Do not return anything, modify nums in-place instead.
    """
    last_non_zero_found_at = 0

    for current in range(len(nums)):
        if nums[current] != 0:
            nums[last_non_zero_found_at], nums[current] = nums[current], nums[last_non_zero_found_at]
            last_non_zero_found_at += 1
    
# Test cases
test1 = [0, 1, 0, 3, 12]
print("Input:", test1)
moveZeroes(test1)
print("Output:", test1)

test2 = [0]
print("\nInput:", test2)
moveZeroes(test2)
print("Output:", test2)