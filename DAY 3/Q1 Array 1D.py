def find_max_min(arr):
    if len(arr) == 0:
        return None, None
    max_val = arr[0]
    min_val = arr[0]

    
    for i in range(1, len(arr)):
        if arr[i] > max_val:
            max_val = arr[i]
        if arr[i] < min_val:
            min_val = arr[i]

    return max_val, min_val

arr = [5, 3, 9, 2, 8]
maximum, minimum = find_max_min(arr)
print(f"Maximum: {maximum}, Minimum: {minimum}")
