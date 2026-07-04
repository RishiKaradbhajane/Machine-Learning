class Laptop:
    storage_type = "SSD"
    def __init__(self,name,ram,storage):
        self.name = name
        self.ram = ram
        self.storage = storage
    
    def get_info(self):
        print(f"{self.name} has {self.ram} ram and {self.storage} {self.storage_type}")

s1 = Laptop("Lenovo","32gb","512gb")
s2 = Laptop("Dell","16gb","512gb")

s1.get_info()
s2.get_info()

''' 
1) First parameter of instance method is self
2) instance method can access both instance and class variables 
'''
