class Teacher:
    def __init__(self, salary, subject):
        self.salary = salary
        self.subject = subject

class Student:
    def __init__(self, year, fees):
        self.year = year
        self.fees = fees

class TA(Teacher, Student):
    def __init__(self,salary,subject,year,fees,name):
        super().__init__(salary,subject)
        Student.__init__(self,year,fees)
        self.name = name
    
ta1 = TA(15_000,'Math','2nd',40_000,'Omprakash')

print(ta1.name, ta1.year,ta1.salary,ta1.fees,ta1.subject)