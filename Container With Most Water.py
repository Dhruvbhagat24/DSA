def Container_With_Most_Water(height):
    left = 0
    right = len(height) - 1
    max_area = 0

    while left < right:
        # Calculate the area of the container
        area = min(height[left], height[right]) * (right - left)
        max_area = max(max_area, area)

        # Move the pointer with smaller height
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return max_area

# Test cases
print(Container_With_Most_Water([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # Output: 49
print(Container_With_Most_Water([1, 1, 1, 1, 1]))  # Output: 4