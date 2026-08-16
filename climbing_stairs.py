def climbing_stairs(n):
    if n == 1:
        return 1
    elif n == 2:
        return 2
    
    prev_2 = 1  # Ways to climb to the (n-2)th step
    prev_1 = 2  # Ways to climb to the (n-1)
    
    for i in range(3, n + 1):
        current = prev_1 + prev_2  # Current ways is the sum of the previous two
        prev_2 = prev_1             # Update for next iteration
        prev_1 = current            # Update for next iteration
    return prev_1  # Total ways to climb to the nth step
    
# Test cases
test1 = 5
print("Input:", test1)
print("Number of ways to climb stairs:", climbing_stairs(test1))