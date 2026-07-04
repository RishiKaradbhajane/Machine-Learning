class Laptop:
    storage_type = "SSD"
    def __init__(self,name,ram,storage):
        self.name = name
        self.ram = ram
        self.storage = storage
    
    def get_info(self):
        print(f"{self.name} has {self.ram} ram and {self.storage} {self.storage_type}")

    @staticmethod
    def calc_discount(price, discount):
        final_price = price - (discount*price/100)
        print(f"Discounted price => {final_price}")


l1 = Laptop("Lenovo","32gb","512gb")
l1.get_info()

l1.calc_discount(40_000, 10) # 40_000 = 40000

'''
1) static method has no compulsary parameter
2) cannot access instance as well as static variables
3) require @staticmethod decorator
'''