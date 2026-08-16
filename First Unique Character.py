def First_Unique_Character(s):
    char_count = {}
    
    for char in s:
        char_count[char] = char_count.get(char, 0) + 1
    
    for char in s:
        if char_count[char] == 1:
            return char
    
    return None

# Test cases
print(First_Unique_Character("leetcode"))  # Output: 'l'
print(First_Unique_Character("loveleetcode"))  # Output: 'v'