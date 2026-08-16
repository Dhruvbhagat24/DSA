def valid_parenthesis(s):
    stack = []
    mapping = {")": "(", "}": "{", "]": "["}

    for char in s:
        if char in mapping:
            top_element = stack.pop() if stack else '#'
            if mapping[char] != top_element:    
                return False
        else:
            stack.append(char)

    return not stack

# Test cases
test1 = "()"    
print("Input:", test1)
print("Is valid:", valid_parenthesis(test1))

test2 = "([]{}"
print("\nInput:", test2)    
print("Is valid:", valid_parenthesis(test2))