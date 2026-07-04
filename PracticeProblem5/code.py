import json
print("Q1")
# with open(r"PracticeProblem5\\names.txt","w") as f:
#     for i in range (0,5):
#         name = input("enter the name : ")
#         f.write(f"{name}\n")

with open(r"PracticeProblem5\names.txt","r") as f:
    print(f.read())

print("Q3")
list=[5,10,15,20,25]

list2 = [val if val>15 else None for val in list]
print(list2)

dict = {
    "c1":{
    "city":"Amravati",
    "Population":7_00_000
},"c2":{
    "city":"Nagpur",
    "Population":35_00_000
},
"c3":{
    "city":"Pune",
    "Population":65_00_000
}
}

with open(r"PracticeProblem5\city.json","w+") as f2:
    json.dump(dict,f2,indent=4)
    f2.seek(0)
    print(f2.read())

city = input("Enter the name of city : ")
Population = int(input("Enter the population : "))
dict2 = {
    "c4":{"city":f"{city}","Population":f"{Population}"}
}
with open(r"PracticeProblem5\city.json","a+") as f2:
    json.dump(dict2,f2,indent=4)
    f2.seek(0)
    print(f2.read())

print("Q5")
try:
    with open(r"PracticeProblem5\data.txt","r") as f:
        print(f.read())
except Exception as e:
    print("File not found!")
