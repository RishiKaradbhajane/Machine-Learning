class Laptop:
    storage_type = 'SSD'

    @classmethod
    def get_storage_type(cls):
        print(f"storage type = {cls.storage_type}")

l1 = Laptop()

Laptop.get_storage_type()
l1.get_storage_type()
'''
1) First parameter is cls
2) cannot access instance variable in class methods 
3) we use @classmethod decorator 
   this decorator takes the method below it and changes its behaviour to class method
4) objects have higher priority that class variables, so class methods can be called with objects also

'''