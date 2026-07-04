salary = int(input("enter the salary : "))
tax = 0
if(salary<30000):
    tax = salary*0.05
elif(salary>=30000 and salary <=70000):
    tax = salary*0.15
else:
    tax = salary *0.25

print("Tax over salary is : ", tax)

def even(a,b):
    for i in range(a, b+1):
        if(i%2==0):
            print(i,end = ",")

even(2,10)
print("print digits of the number")
def print_digit(n):
    while (n!=0):
        digit = int(n%10)
        print(digit,end = ",")
        n = int(n/10)

print_digit(123)
print("count of digits in a number")
def digit_count(n):
    count = 0
    while(n!=0):
        count += 1
        n = int(n/10)
    print(count)

digit_count(1234)
print("sum of digits ")
def sum_of_digits(n):
    sum = 0
    while(n!=0):
        sum = sum+int(n%10)
        n= int(n/10)
    print(sum)

sum_of_digits(234)
print('')

def func():
    while(True):
        m = input("Enter a number (or type 'Quit' to exit): ")
        if(m.lower()=='quit'):
            print("Existing program")
            break
        n = int(m)
        if(n>=0):
            print("Positive")
        elif(n<0):
            print("Negative")
        if(n=='quit'):
            break

func()
        
