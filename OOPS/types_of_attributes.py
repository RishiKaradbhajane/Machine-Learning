class student:
    clg_name = 'YCCE' #class attribute
    city = 'Nagpur'
    def __init__(self, name, cgpa,city):
        self.name = name # instance attribute
        self.cpga = cgpa
        self.city = city
    
s1 = student("Rajat",9.2,'Amravati')
s2 = student("Ritesh",9.4,'Mujaffarpur')

print(s1.clg_name)
print(student.clg_name)
print(f"student name is",s2.name)
print(f"{s1.name} belongs to",s1.city)
print(f"{student.clg_name} is in",student.city)