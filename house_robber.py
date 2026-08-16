def rob(nums: list[int]) -> int:
    # Base Case: No houses to rob
    if not nums:
        return 0
    
    if len(nums) == 1:
        return nums[0]
    
    # Track the running maximums for the previous two states
    rob_minus_2 = 0  # Max money if we stopped two houses back
    rob_minus_1 = 0  # Max money if we stopped one house back
    
    for num in nums:
        # Calculate optimal choice for the current house
        current = max(num + rob_minus_2, rob_minus_1)
        
        # Shift our state variables forward for the next iteration
        rob_minus_2 = rob_minus_1
        rob_minus_1 = current
        
    return rob_minus_1

# Test cases
test1 = [1, 2, 3, 1]
print("Input:", test1)
print("Maximum amount that can be robbed:", rob(test1))

test2 = [1, 2, 2, 1]
print("Input:", test2)
print("Maximum amount that can be robbed:", rob(test2))

# house robber II

def rob_circular(nums: list[int]) -> int:
    if len(nums) == 1:
        return nums[0]
        
    # Run the standard house robber twice:
    # 1. Excluding the last house
    # 2. Excluding the first house
    return max(rob(nums[:-1]), rob(nums[1:]))
