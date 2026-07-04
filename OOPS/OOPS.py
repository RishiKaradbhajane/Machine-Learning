class student:
    def __init__(self,name,cgpa):
        self.name = name
        self.cgpa = cgpa
        print("constructor is called...")
    college = 'YCCE'
    year = '4th year'
    subject = 'Python'

    def get_cgpa(self):
        return self.cgpa

s1 = student("Rahul",9.0)
s2 = student("Ritesh",9.5)

print(s1.college+" "+s1.year+" "+s1.subject+" "+s1.name)
print(s2.college+" "+s2.year+" "+s2.subject+" "+s2.name)

print(f"{s1.name} has cgpa s1.get_cgpa()")

