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
