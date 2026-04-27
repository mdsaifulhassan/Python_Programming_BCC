# ==========================================
# OOP ADVANCED - INHERITANCE, OVERRIDING,
# POLYMORPHISM, ENCAPSULATION
# ==========================================

# 1. Basic inheritance
class Person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def introduce(self):
        print(f"I am {self.name}, age {self.age}, from {self.city}.")

    def is_adult(self):
        return self.age >= 18

    def __str__(self):
        return f"Person({self.name})"


class Student(Person):
    def __init__(self, name, age, city, roll, dept, cgpa):
        super().__init__(name, age, city)
        self.roll = roll
        self.dept = dept
        self.cgpa = cgpa

    def study(self):
        print(f"{self.name} from {self.dept} is studying.")

    def get_grade(self):
        if self.cgpa >= 3.75:
            return "A+"
        elif self.cgpa >= 3.5:
            return "A"
        elif self.cgpa >= 3.0:
            return "B"
        elif self.cgpa >= 2.5:
            return "C"
        else:
            return "F"


class Teacher(Person):
    def __init__(self, name, age, city, subject, salary):
        super().__init__(name, age, city)
        self.subject = subject
        self.salary = salary

    def teach(self):
        print(f"{self.name} is teaching {self.subject}.")


student = Student("Ahmed Rahman", 22, "Dhaka", 101, "CSE", 3.82)
teacher = Teacher("Dr. Ali Hasan", 45, "Chittagong", "Python", 95000)

student.introduce()
student.study()
print("Grade:", student.get_grade())
print("Adult:", student.is_adult())

teacher.introduce()
teacher.teach()

print(isinstance(student, Student))
print(isinstance(student, Person))
print(issubclass(Student, Person))
print()


# 2. super() example
class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def speak(self):
        print(f"{self.name} says {self.sound}!")

    def describe(self):
        print(f"I am {self.name}.")


class Dog(Animal):
    def __init__(self, name, sound, breed):
        super().__init__(name, sound)
        self.breed = breed

    def fetch(self):
        print(f"{self.name} the {self.breed} is fetching the ball.")


dog = Dog("Rex", "Woof", "Labrador")
dog.speak()
dog.describe()
dog.fetch()
print()


# 3. Multi-level inheritance
class Vehicle:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def start(self):
        print(f"{self.brand} ({self.year}) engine started.")


class Car(Vehicle):
    def __init__(self, brand, year, doors):
        super().__init__(brand, year)
        self.doors = doors

    def honk(self):
        print(f"{self.brand}: Beep beep!")


class ElectricCar(Car):
    def __init__(self, brand, year, doors, battery_kwh):
        super().__init__(brand, year, doors)
        self.battery_kwh = battery_kwh

    def charge(self):
        print(f"{self.brand} charging. Battery: {self.battery_kwh} kWh")


tesla = ElectricCar("Tesla", 2024, 4, 100)
tesla.start()
tesla.honk()
tesla.charge()

print(isinstance(tesla, ElectricCar))
print(isinstance(tesla, Car))
print(isinstance(tesla, Vehicle))
print()


# 4. Method overriding
class Shape:
    def area(self):
        return 0

    def describe(self):
        print("This is a shape.")


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def describe(self):
        print("This is a rectangle.")


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.1416 * self.radius * self.radius

    def describe(self):
        print("This is a circle.")


rectangle = Rectangle(10, 5)
circle = Circle(7)

rectangle.describe()
print("Rectangle Area:", rectangle.area())

circle.describe()
print("Circle Area:", circle.area())
print()


# 5. Polymorphism
def print_area(shape):
    print("Area:", shape.area())


shapes = [
    Rectangle(12, 6),
    Circle(5),
    Rectangle(4, 3)
]

for shape in shapes:
    shape.describe()
    print_area(shape)

print()


# 6. Encapsulation - public, protected, private
class BankAccount:
    def __init__(self, owner, balance, pin):
        self.owner = owner          # public
        self._balance = balance     # protected convention
        self.__pin = pin            # private

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print("Deposit successful.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount, pin):
        if pin != self.__pin:
            print("Wrong PIN.")
        elif amount > self._balance:
            print("Insufficient balance.")
        elif amount <= 0:
            print("Invalid withdraw amount.")
        else:
            self._balance -= amount
            print("Withdraw successful.")

    def get_balance(self, pin):
        if pin == self.__pin:
            return self._balance
        else:
            return "Access denied. Wrong PIN."

    def change_pin(self, old_pin, new_pin):
        if old_pin == self.__pin:
            self.__pin = new_pin
            print("PIN changed successfully.")
        else:
            print("Wrong old PIN.")


account = BankAccount("Ahmed", 50000, "1234")

print("Owner:", account.owner)
account.deposit(10000)
account.withdraw(5000, "1234")
print("Balance:", account.get_balance("1234"))

account.change_pin("1234", "9999")
print("Balance after PIN change:", account.get_balance("9999"))
print()


# 7. Getter and Setter
class StudentResult:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
            print("Marks updated.")
        else:
            print("Invalid marks. Must be 0 to 100.")

    def get_grade(self):
        if self.__marks >= 80:
            return "A+"
        elif self.__marks >= 70:
            return "A"
        elif self.__marks >= 60:
            return "B"
        elif self.__marks >= 50:
            return "C"
        else:
            return "F"


result = StudentResult("Fatima", 85)

print("Marks:", result.get_marks())
print("Grade:", result.get_grade())

result.set_marks(92)

print("Updated Marks:", result.get_marks())
print("Updated Grade:", result.get_grade())
print()


