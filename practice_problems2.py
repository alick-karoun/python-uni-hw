import random

#problem11
# Celcius=float(input("Temp in Celsius: "))
# Fah=Celcius*9/5+32
# print(f"Celsius: {Celcius}, Fahrenheit: {Fah}")

#problem12
# rectangle_length=float(input("Length: "))
# rectangle_width=float(input("Width: "))
# area=rectangle_length*rectangle_width
# perimeter=2*(rectangle_width*rectangle_length)
# print(f" Area: {area}\n Perimeter: {perimeter}")

#problem13
# year=int(input("Year: "))
# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print(f"{year} is a leap year.")
# else:
#     print(f"{year} is not a leap year.")

#problem14
# n = int(input("your n: "))
# for i in range(1, n + 1):
#     if i % 15 == 0:
#         print("FizzBuzz")
#     elif i % 3 == 0:
#         print("Fizz")
#     elif i % 5 == 0:
#         print("Buzz")
#     else:
#         print(i)

#problem15
# nums=int(input("How many numbers do you want to enter: "))
# total=0
# for i in range(1,nums):
#     number=int(input("Enter your number: "))
#     total+=number
# print(f"Total: {total}")

#problem16
computer_num=random.randint(1,100)
tries =0
while tries<3:
    user_guess=int(input("Enter your guess: "))
    tries+=1

    if user_guess<computer_num:
        print("Too low")
    elif user_guess>computer_num:
        print("Too high")
    else:
        print("you did it!")
        break