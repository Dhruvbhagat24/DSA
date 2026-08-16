def reverse_linked_list(head):
    prev = None
    temp = head

    while temp:
        front = temp.next      # Store the next node
        temp.next = prev       # Reverse the link
        prev = temp            # Move prev to current
        temp = front           # Move to the next node

    return prev  # New head of the reversed linked list

# Test cases
test1 = [1, 2, 3, 4, 5]
print("Input:", test1)
print("Reversed:", reverse_linked_list(test1))
