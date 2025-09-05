#Activity 1 : My own Class
# Creatin a class
class device:
    # constructor to initialize each object  
    def __init__(self, brand, model, color, connector):
        #instance variables
        self.brand = brand
        self.model = model
        self.color = color
        self.connector = connector        
# creating object with unique attributes
device1 = device("Apple", "iPhone16", "Pink", "USB-C")
print(f'Brand: {device1.brand} \nModel: {device1.model} \nColor: {device1.color} \nConnector: {device1.connector}')
print('********************')
#Inheritance
class redmi(device):
    pass
#device2 = device("Xiaomi", "Xiamo Redmi", "Mid-Night Black", "USB Type-C")
redmi8A = device("Xiaomi", "Xiamo Redmi", "Mid-Night Black", "USB Type-C")
print(f'Redmi 8A inherits: \nBrand: {redmi8A.brand} \nModel: {redmi8A.model} \nColor: {redmi8A.color} \nConnector: {redmi8A.connector}')
print('********************')
print('********************')
#Activity 2: Polymorphism
class pedi:
    def greet(self):
        return "Thobela that is hello in Sepedi"
    
class sotho:
    def greet(self):
        return "Dumelang that is hello in Sesotho"

class zulu:
    def greet(self):
        return "Sawubona that is hello in IsiZulu"
for animal in [pedi(), sotho(), zulu()]:
    print(animal.greet())