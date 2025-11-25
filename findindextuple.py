#Find the index of a value in a tuple (handle value not present).

mytuple = (10, 20, 30, 40)

x = int(input("enter the value to find the index number: "))

if x in mytuple:
    print("Index:", mytuple.index(x))
else:
    print("Value not found")
