# # sort dictionary by key or value 
# # Question: write a function to sort dictionary by keys or values in ascending or descending order
# # Logic: use the sorted() function with a custom key or use list comprehension
# # Sample input {"C":3, "B":2,"A":1}


# #CODE1:
def sort_dict(d, by="key", descending=False):
    # Index 0 selects the key; index 1 selects the value
    index = 0 if by == "key" else 1
    
    sorted_items = sorted(
        d.items(), 
        key=lambda item: item[index], 
        reverse=descending
    )
    return dict(sorted_items)

# Example Usage
sample = {"C": 3, "B": 2, "A": 1}

print("By key (asc):", sort_dict(sample, by="key", descending=False))
# Output: {'A': 1, 'B': 2, 'C': 3}

print("By key (desc):", sort_dict(sample, by="key", descending=True))
# Output: {'C': 3, 'B': 2, 'A': 1}

print("By value (asc):", sort_dict(sample, by="value", descending=False))
# Output: {'A': 1, 'B': 2, 'C': 3}

print("By value (desc):", sort_dict(sample, by="value", descending=True))
# Output: {'C': 3, 'B': 2, 'A': 1}
