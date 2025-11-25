#Count how many times each item appears in a list.

lst = ["a", "b", "a", "c", "b", "a"]

for item in set(lst):
    print(item, ":", lst.count(item))