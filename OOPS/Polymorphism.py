class Employee:
    def get_designation(self):
        print("designation = Employee")

class Teacher(Employee):
    def get_designation(self):
        print("designation = Teacher")

t1 = Teacher()
t1.get_designation()
'''
Polymorphism : Same name but different work in different classes
types
1) overriding(in inheritance)
2) Duck Typing
(walk like a duck and quack like a duck)

'''