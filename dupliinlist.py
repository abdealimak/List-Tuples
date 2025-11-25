#Remove duplicates from a list without using set().

mylist=[1,2,3,3]
uniquelist =  []

for x in mylist:
    if x not in uniquelist:
        uniquelist.append(x)

print(uniquelist)