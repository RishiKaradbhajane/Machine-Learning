class Employee:
    start_time = "10am"
    end_time = "6pm"
    
    def change_time(self,new_end_time):
        self.end_time = new_end_time

class Teacher(Employee):
    def __init__(self,subject):
        self.subject = subject
        

class Admin(Employee):
    def __init__(self, role):
        self.role = role

t1 = Teacher("Math")
t1.change_time("5pm")
a1 = Admin("Manager")
print(t1.start_time, t1.end_time, t1.subject)

print(a1.start_time, a1.end_time, a1.role)
'''
Inheritance:
Reusing of attributes and methods from parent(base) class

Types of Inheritance:
1) single level
2) multi level
3) multiple
'''