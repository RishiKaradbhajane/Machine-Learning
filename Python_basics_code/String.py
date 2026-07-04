str1 = "Hello word"
str2 = "From Python"
print(str1 + " " + str2)
print(str1[3])
print("slicing : ", str1[:5])

a = 5
b = 10
sum = a + b
#Normal formatting
print("Normal formatting")
print("the sum of {} and {} is {}".format(a,b,sum))

#Index based formatting
print("Index based formatting")
print("The sum of {1} and {0} is {2}".format(a,b,sum))

#Value based formatting
print("Value based formatting")
print("The sum of {a} and {b} is {sum}".format(a=10,b=5,sum=a+b))

print("formatted string")
print(f"the sum of {a} and {b} is {sum}")
print(f"the average of {a} and {b} is {(a+b)/2}")

name = 'Ritesh'
print(name.split(" "))

path   = r"C:\Users\admnl\AppData\Local\Programs\Python\Python310"
print(path)

newline = r"\n"
print("the newline is printed as",newline)
