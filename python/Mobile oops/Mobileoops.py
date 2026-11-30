#parent class
class Mobile:
     # Constructor
     def __init__(self,brand,price,ram):
          self.brand = brand
          self.price = price
          self.ram   = ram

     def display_details (self):
          print("Brand : ", self.brand)
          print("Price : ", self.price)
          print("Ram : ", self.ram)

     def get_price(self):
          return self.__price
     
     def set_price(self,price):
        if price > 0:
            self.__price = price
        else:
            print("Invalid price!")

#child class
class smartmobile(Mobile):
    def __init__(self,brand,price,ram,storage,year):
        super().__init__(brand, price, ram)
        self.storage = storage  
        self.year = year

        self.brand = brand
        self.price = price
        self.ram   = ram
        self.storage = storage
        self.yera  = year

    def display_details(self):
        print("Brand : ", self.brand)
        print("Price : ", self.price)
        print("Ram : ", self.ram)
        print("Storage : ", self.storage)
        print("Year : " , self.year)

Mobile1= smartmobile (
    "One plus",
    20000,
    "8gb ram",
    120,
    2023
)
Mobile1.display_details()
print("Updating price")
Mobile1.set_price(18000)
print("Updated price :", Mobile1.get_price())
