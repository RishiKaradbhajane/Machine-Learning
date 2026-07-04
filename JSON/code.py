import json

json_str ='{"name":"Ritesh","dept":"CSE"}'
print(type(json_str))

print("converting json  into python object")

py_obj = json.loads(json_str)
print(type(py_obj),py_obj)

py_obj = {
    "name":"Ritesh",
    "isEmployed":True
}

print("converting python object into json")
json_str = json.dumps(py_obj)
print(type(json_str),json_str)

print("\nreading data from data.json file")
try:
    with open(r"C:\Users\admnl\OneDrive\Desktop\ApnaCollege\JSON\data.json","r") as f:
        py_obj = json.load(f)
        print(py_obj)
except Exception as e:
    print("Unexpected Error:",e)

print("\nwriting data to data.json file")

dict = {
    "name":"Rajat",
    "salary":85000,
    "dept":"IT"
}
try :
    with open(r"C:\Users\admnl\OneDrive\Desktop\ApnaCollege\JSON\data.json","a+") as f2:
        json.dump(dict,f2,indent=4,sort_keys=True) # indent is to make it pretty
        f2.seek(0)
        print(f2.read())
except Exception as e:
    print("Unexpected Error:",e)
else:
    print("data added successfully")
finally:
    print("code completed")