list1 = [10,40,69,50]
list2 = [34,56,34,20]
print(list1+list2)
print("appending list to list")
list1.append([1,2,34,5])
print(list1)
print("Extending list to list")
list1.extend([1,2,34,5])
print(list1)

name = ['Ritesh','Rajat','Rahul','Sahil','Hitanshu']
print("Sorting on the basis of the length of the strings")
name.sort(key=len)
print(name)

name.insert(1,'Aavishkar')
print(name)


print("Creating a list of square upto 5")
squares = []
for i in range(6):
    squares.append(i*i)
print(squares)

print("creating a list of squares upto 5 using list comprehension")

sq = [i*i for i in range(6)]
print(sq)

print("square only of odd numbers")
sq2 = [i*i for i in range(6) if i%2!=0]
print(sq2)

list = [-1,2,3,5,-9,5,-4]
print("replacing negative values with 0")
list = [0 if val<0 else val for val in list]
print(list)


lst = list(map(int, input("Enter numbers: ").split()))
print(lst)