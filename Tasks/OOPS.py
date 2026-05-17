#✅ 1. Single Inheritance (Real-Time: Employee System)
class Employee():
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def display(self):
          print(f"Name: {self.name}, Salary: {self.salary}")

class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

   
    def display(self):
        super().display()
        print(f"Language: {self.programming_language}")



emp = Employee("Ravi", 40000)
dev = Developer("Anu", 60000, "Python")

emp.display()
dev.display()


#✅ 2. Multilevel Inheritance (Real-Time: Education System)
class person():
    def __init__(self, name):
        self.name = name
    
class Student(person):
    def __init__(self,name,marks):
        super().__init__(name)
        self.marks=marks

class GraduateStudent(Student):
    def __init__(self, name, marks,Degree):
        super().__init__(name, marks)
        self.Degree=Degree

  
    def display(self):
        print(f"Name:{self.name} , Marks:{self.marks} , Degree:{self.Degree}")

gs = GraduateStudent("Ravi", 85, "B.Tech")
gs.display()

#✅ 3. Hierarchical Inheritance (Real-Time: Vehicle System)
class vehicle():
    def start(self):
        print("Vehicle Started ")
    
class car(vehicle):
    def car_type(vehicle):
        print("This is a car")

class bike(vehicle):
    def bike_type(vehicle):
        print("This is a Bike")
c = car()
b = bike()

c.start()
c.car_type()

b.start()
b.bike_type()

#✅ 4. Multiple Inheritance (Real-Time: Smart Device)
class Camera():
    def take_photo(self):
        print("Photo taken")
    
class MusicPlayer():
    def play_music(self):
        print("Playing music")

class  SmartPhone (Camera,MusicPlayer):
    pass

phone = SmartPhone()
phone.take_photo()
phone.play_music()


#✅ 5. Polymorphism (Method Overriding - Real-Time: Payment System)
class payment():
    def pay(self):
        print("payment processing.......")

class CreditCard(payment):
    def pay(self):
        print("Payment done using Creditcard")

class UPI(payment):
    def pay(self):
        print("Payment done uisng UPI")

p1 = CreditCard()
p2 = UPI()

p1.pay()
p2.pay()

#✅ 6. Encapsulation (Private & Protected Variables - Real-Time: Bank System)
class BankAccount():
    def __init__(self,name,_balance,__pin):
        self.name=name             #public
        self._balance=_balance     #protected
        self.__pin=__pin           #private 
    
    def get_balance(self):
        return self._balance
    def set_pin(self, old_pin, new_pin):
        if old_pin == self.__pin and len(str(new_pin)) == 4:
            self.__pin = new_pin
            print("PIN updated successfully")
        else:
            print("Invalid PIN")

acc = BankAccount("Ravi", 50000, 1234)

print(acc.name)            
print(acc._balance)        
print("Balance:", acc.get_balance())

acc.set_pin(1234, 5678)
    


  #✅ 7. Abstraction (Real-Time: Online Food Order System)
from abc import ABC, abstractmethod

class FoodOrder(ABC):
    @abstractmethod
    def prepare_food(self):
        pass


class PizzaOrder(FoodOrder):
    def prepare_food(self):
        print("Preparing Pizza...")


class BurgerOrder(FoodOrder):
    def prepare_food(self):
        print("Preparing Burger...")


p = PizzaOrder()
b = BurgerOrder()

p.prepare_food()
b.prepare_food()