try:
    x = int(input("Enter a number : "))
    ans = 10/x

except ZeroDivisionError:
    print("zero is not allowed")

except ValueError:
    print("Value is invalid")

else:
    print(f"{ans}")

finally:
    print("code is complete")

print("Hello")