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

class Accountant(Admin):
    def __init__(self, role,salary):
        super().__init__(role)
        self.salary = salary

acc1 = Accountant(25_000,'CA')
acc1.change_time("5pm")
print(acc1.role, acc1.salary,acc1.start_time, acc1.end_time)