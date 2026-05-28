# class Car:
#     def __init__(self, brand, speed):
#         self.brand = brand
#         self.speed = speed
#
#     def __str__(self):
#         return f'Марка: {self.brand} | Скорость: {self.speed}'
#
#     def accelerate(self, more_speed):
#         self.speed += more_speed
#         return f"+{more_speed}km/h. Current speed - {self.speed}km/h"
#
#     def brake(self, less_speed):
#         if self.speed - less_speed < 0:
#             return f"Speed cannot be less than 0km/h"
#         else:
#             self.speed -= less_speed
#             return f"-{less_speed}km/h. Current speed - {self.speed}km/h"
#
# car1 = Car('Toyota', 120)
# car2 = Car('Honda', 90)
#
# print(car1)
# print(car2)
#
# print(car1.accelerate(20))
# print(car2.accelerate(20))
#
# print(car1.brake(20))
# print(car2.brake(10))
# print(car2.brake(90))
#

#2

# class Person:
#     def __init__(self, name: str, age: int) -> None:
#         self.__name = name
#         self.__age = age
#
#     @property
#     def name(self) -> str:
#         return self.__name
#
#     @property
#     def age(self) -> int:
#         return self.__age
#
#     @age.setter
#     def age(self, age: int) -> None:
#         if age < 0 or age > 150:
#             print("Неккоректный возраст")
#             return
#         self.__age = age
#
# man = Person("Bob", 18)
# print(man.name)
# print(man.age)
#
# man.age = 20
# print(man.age)
# man.age = 180
# print(man.age)

#3
# class Animal:
#     def __init__(self, name, sound):
#         self.name = name
#         self.sound = sound
#
#     def speak(self):
#         return f"{self.name} говорит {self.sound}"
#
# class Dog(Animal):
#     def __init__(self, name):
#         super().__init__(name, "Bark")
#
# class Cat(Animal):
#     def __init__(self, name):
#         super().__init__(name, "Mew")
#
# dog1 = Dog('Dashhund')
# cat1 = Cat('British')
#
# print(dog1.name)
# print(cat1.name)
#
# print(dog1.speak())
# print(cat1.speak())

#4
class Employee:
    def __init__(self, name: str, salary: float) -> None:
        self.__name = name
        self.__salary = salary

    @property
    def name(self) -> str:
        return self.__name

    @property
    def salary(self) -> float:
        return self.__salary

    @salary.setter
    def salary(self, salary: float) -> None:
        if salary <= 0:
            print("Salary cannot be less than 0")
            return
        self.__salary = salary

class Manager(Employee):
    def __init__(self, name: str, salary: float, department: str | int) -> None:
        self.__department = department
        super().__init__(name, salary)

    @property
    def department(self) -> str | int:
        return self.__department

    def show_info(self) -> str:
        return f"Name - {self.name} | Department - {self.department} | Salary - {self.salary} "

w1 = Employee("Bob", 5000)
w2 = Manager("Tom", 234.3, "IT")

print(w1)
print(w2.show_info())

w1.salary = 200
print(w1.salary)
print(w2.department)

