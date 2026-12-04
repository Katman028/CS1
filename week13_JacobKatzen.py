class Appliance:
    def turn_on(self):
        print("Appliance is turned on")

class WashingMachine(Appliance):
    def wash(self):
        print("Washing clothes")

appliance1 = WashingMachine()
appliance1.wash()
appliance1.turn_on()
#Question 2
class Payment:
    def pay(self):
        print("processing Payment")
class CreditCard(Payment):
    def pay(self):
        print("processing Credit Card")
class PayPall(Payment):
    def pay(self):
        print("processing PayPal")
# Question 3
class BankAccount:
    def __init__(self,account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance
    def display_balance(self):
        print(self.balance)
class SavingsAccount(BankAccount):
    def __init__(self,account_holder, balance, interest_rate):
        self.interest_rate = interest_rate
        super().__init__(account_holder, balance,)
        self.interest_rate = interest_rate

account1 = SavingsAccount("Jacob", 10000, 7)
account1.display_balance()
print(account1.account_holder)
print(account1.interest_rate)

#Question 4
class Employee:
    def __init__(self,name, salary):
        self.name = name
        self.salary = salary
    def calculate_salary(self):
        return 3000
class Manager(Employee):
    def __init__(self,name,salary, department):
        self.department = department
        super().__init__(name, salary)
    def calculate_salary(self):
        return 5000
manager1 = Manager("Jacob",20, "finance")
print(manager1.name)
print(manager1.salary)
print(manager1.department)

#question 5
class Person:
    def role(self):
        print("I am a person")
class Teacher(Person):
    def role(self):
        print("I am a teacher")
person1 = Teacher()
person2 = Person()
print(person2.role())
print(person1.role())

# Question 6
class Shape:
    def area(self):
        print("Calculating area")
class Rectangle(Shape):
    def area(self):
        print("Calculating width x height")
class Circle(Shape):
    def area(self):
        print("Calculating 3.14 x width x height")


#question 7
class Student():
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
    def display_info(self):
        print(self.name)
        print(self.student_id)
class ExamStudent(Student):
