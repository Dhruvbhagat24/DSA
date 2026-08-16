def max_subarray(arr):
    if not arr:
        return 0

    max_sum = current_sum = arr[0]

    for num in arr[1:]:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)

    return max_sum

# Test cases
test1 = [-2,1,-3,4,-1,2,1,-5,4]
print("Input:", test1)
print("Maximum Subarray Sum:", max_subarray(test1))  # Output: 6