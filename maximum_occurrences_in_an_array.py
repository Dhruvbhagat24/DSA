def max_occurences(arr):
    if not arr:
        return 0
    
    occurrence_dict = {}
    
    for element in arr:
        if element in occurrence_dict:
            occurrence_dict[element] += 1
        else:
            occurrence_dict[element] = 1
            
    max_occurrences = max(occurrence_dict.values())
    
    return max_occurrences

# Test cases
test1 = [1, 2, 2, 3, 3, 3, 4]
print("Input:", test1)
print("Maximum occurrences:", max_occurences(test1))