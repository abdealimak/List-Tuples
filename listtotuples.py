#Convert a list to tuple and tuple back to list.

mylist=[1,2,3,4,5]

my_tuple = tuple(mylist)

print(my_tuple)

mylist = list(my_tuple)
print(mylist)