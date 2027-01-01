#Find Common Key-Value Pairs in two Dictionaries:
dict1 = {"A":1,"B":2,"C":3}
dict2 = {"A":2,"B":2,"D":5}
common_items = {k: dict1[k] for k in dict1 if k in dict2 and dict1[k] == dict2[k]}
print(common_items)
