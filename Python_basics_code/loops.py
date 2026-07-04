i = int(input("Enter i : "))
for i in range(1,6):
    if(i%5==0):
        break
    print(i)
else:
    print("loop completed without break")
print("lambda")
sum = lambda a,b : a+b
print(sum(2,3))
avg = lambda a,b : (a+b)/2
print(avg(2,5))

print("Factorial")
def fact(a):
    fact = 1
    for i in range (1,a+1):
        fact *= i
    return fact

print(fact(5))


