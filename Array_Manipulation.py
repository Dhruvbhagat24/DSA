def array_manipulation(arr, operations):
    for operation in operations:
        op_name = operation[0]
        if op_name == "append":
            arr.append(operation[1])
        elif op_name == "remove":
            arr.remove(operation[1])
        elif op_name == "insert":
            index, value = operation[1]
            arr.insert(index, value)
        elif op_name == "pop":
            arr.pop()
        elif op_name == "reverse":
            arr.reverse()
        elif op_name == "sort":
            arr.sort()
        else:
            raise ValueError(f"Unknown operation: {op_name}")
    
    return arr

# Test cases
test_array = [1, 2, 3, 4, 5]
operations = [("append", 6), ("remove", 3), ("insert", (0, 0)), ("pop", None), ("reverse", None), ("sort", None)]
print("Input array:", test_array)
result = array_manipulation(test_array, operations)
print("Output array:", result)
