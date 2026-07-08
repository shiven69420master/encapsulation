class Computer:
    def __init__(self):
        self.__maxprice=900
    def sell(self):
        print(self.__maxprice)
    def change_price(self, price):
        self.__maxprice=price

ob=Computer()
ob.sell()
ob.__maxprice=1000
ob.sell()
ob.change_price(1000)
ob.sell()