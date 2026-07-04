info = [
    ('Alice','Math'),
    ('Bob','Science'),
    ('Alice','Science'),
    ('Charlie','Math'),
    ('Bob','Math'),
    ('Alice','English'),
    ('Charlie','English')
]

print("List all the unique course")
unique_course = set()
for tup in info:
    unique_course.add(tup[1])
print(unique_course)
print("")
print("List of all the students enrolled in english")
english_students = []
for tup in info:
    if(tup[1]=='English'):
        english_students.append(tup[0])
print(english_students)
print("")
print("List all the students with corresponding subjects as dictionary")
dict ={}
for name,course in info:
    if (dict.get(name)==None):
        dict.update({name: set()})
        dict[name].add(course)
    else:
        dict[name].add(course)

print(dict)