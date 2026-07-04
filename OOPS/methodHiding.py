class Employee:
    def __init__(self):
        print("Employee constructor initiated !")\
    
    @staticmethod
    def salary(salary,allowance):
        print("static method of employee")
        print("the salary is ",salary+allowance)
    
class teacher(Employee):
    @staticmethod
    def salary(salary,allowance):
        print("static method of teacher")
        print("the salary is ",salary+allowance)

t1 = teacher()
t1.salary(50000,5677)