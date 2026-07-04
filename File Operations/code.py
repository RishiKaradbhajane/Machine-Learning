f = open(r"C:\Users\admnl\OneDrive\Desktop\ApnaCollege\File Operations\sample.txt",'r')

#to read data
data = f.read()
print(data)
print(type(data))
data = f.readline()
print(data)
data = f.readline()
print(data)
f.close()

f2 = open(r"C:\Users\admnl\OneDrive\Desktop\ApnaCollege\File Operations\sample.txt",'w')
f2.write("Text to overwrite \n the complete data")
f2.close()

f3 = open(r"File Operations\sample3.txt","w")
f3.write("This is new file created with x mode")
f3.close()

f4 = open(r"File Operations\sample.txt",'r+')
f4.write("124")
print(f4.read())
f4.close()

print(f4.closed)

with open(r"File Operations\sample.txt",'r') as f5:
    print(f5.read())
print(f4.closed)

#to remove file
import os
os.remove(r"File Operations\sample3.txt")