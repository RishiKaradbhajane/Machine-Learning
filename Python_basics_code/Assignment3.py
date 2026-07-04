def isPalindrome():
    str = input("Enter the string : ")
    n = len(str)
    i=0
    while i<=n/2:
        if(str[i]!=str[n-i-1]):
            print(f"{str} is not palindrome")
            return False
        i +=  1
    print(f"{str} is palindrome")
    return True

isPalindrome()

list = [1,3,4,5,6,8]
def avg_of_numbers(list):
    sum = 0
    for ele in list:
        sum += ele
    print("the average of elements of the list is : ",sum/len(list))
    return sum/len(list)

avg_of_numbers(list)

list1 = [1, 2, 7]
list2 = [2, 4, 5]

def merge_list(list1, list2):
    list1.extend(list2)
    list1.sort()
    print("merged and sorted list is ",list1)
    return list1

merge_list(list1, list2)


dict = {
    "Ritesh" : 98,
    "Rajat" : 97,
    "Rahul" : 96,
    'Hitanshu' : 95
}

def dict_menu_drien():
    dict = {}
    while True:
        print("\nMENU")
        print("A - Add a student")
        print("B - Update marks")
        print("C - Search for a student")
        print("D - Display all students")
        print("E - Exit")
        ch = input("Enter the operation code : ").upper()

        if ch == 'A':
            name = input("Enter the name of student : ")
            marks = int(input("Enter the marks of student : "))
            if dict.get(name) == None :
                dict[name] = marks
                print("Student added successfully!")
            else :
                print("Student already exists")

        elif ch == 'B':
            name = input("Enter the name of student : ")
            if name in dict:
                marks = int(input("Enter the marks to update : "))
                dict[name] = marks
                print("Marks updated successfully")
            else:
                print("Student does not exists")
        
        elif ch == 'C':
            key = input("Enter the name of the student : ")
            if key in dict : 
                print(f"The marks of {key} is : ",dict.get(key))
            else :
                print("Students does not exists")
        
        elif ch == 'D':
            if not dict :
                print("record coes not exists ")
            else :
                print("student records : ")
                for key, value in dict.items():
                    print(key,value)

        elif ch == 'E':
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")

dict_menu_drien()
words =["apple","banana","kiwi","cherry","mango"]
def mapping(words):
    dict = {}
    for word in words:
        dict[word] = len(word)
    
    for key, value in dict.items():
        print(key,":",value)

mapping(words)

nums = [1, 2, 3, 2, 4, 5, 1, 6]

def remove_duplicates(nums):
    seen = set()
    duplicate = set()
    for num in nums:
        if num in seen:
            duplicate.add(num)
        else:
            seen.add(num)
    print("the duplicate elements in list are : ",duplicate)

remove_duplicates(nums)

def sum(*args):
    sum = 0
    for num in args:
        sum += num
    print(sum)
    return sum

sum(1,3,4,5)
