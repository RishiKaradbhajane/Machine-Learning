class product:
    count = 0
    def __init__(self, name, price):
        self.name = name
        self.price = price
        product.count += 1
    
    def get_info(self):
        print(f"Price of {self.name} is rs.{self.price}")
    
    @classmethod
    def get_object_count(cls):
        print(f"TOtal product in store : {cls.count}")
    
    @staticmethod
    def calc_discount(price, dicount):
        print(f"discountedd price = {price-(price*dicount/100)}")

p1 = product("Phone",20_000)
p2 = product("Laptop", 50_000)

p1.get_info()
p2.get_info()

product.get_object_count()

product.calc_discount(p1.price,10)

