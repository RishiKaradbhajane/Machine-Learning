class BankAccount:
    def __init__(self, name, balance, password):
        self.name = name # public
        self._balance = balance #protected
        self.__password = password #private

    def get_password(self):
        return self.__password

    def set_password(self,password):
        self.__password = password
acc1 = BankAccount("Rahul Koduri",100_000,"Rahul")

print(f"name is {acc1.name} with bank balance {acc1._balance} and password {acc1.get_password()}")

acc1.set_password("Ritesh")

print(f"name is {acc1.name} with bank balance {acc1._balance} and password {acc1.get_password()}")

print("To access private variable without getter and setter")

print("Password : ", acc1._BankAccount__password)