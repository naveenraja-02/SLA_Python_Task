# Math Module - Calculator

import math

num = int(input("Enter a number: "))

print(f"Square root  :",math.sqrt(num))
print(f"Factorial : ",math.factorial(num))
print(f"floor : ",math.floor(num))
print(f"ceiling : ",math.ceil(num))

# Random Module - Number Guessing

import random

random_num = random.randint(1,50)
print(f"random number : ",random_num)

while True:
    guess = int(input("Enter your guess : "))
    if guess > random_num:
        print("Too high")
    elif guess < random_num:
        print("Too low")
    else:
        print("Correct")
        break

# DateTime Module

import datetime

user_DOB = input("Enter your DOB (dd-mm-yyyy) : ")

dob = datetime.datetime.strptime(user_DOB, "%d-%m-%Y")

today = datetime.datetime.today()

age = today.year - dob.year

if (today.month, today.day) < (dob.month, dob.day):
    age -= 1

print(f"Current age : ",age ,"years")
print(f"DOB : ",dob.strftime("%d-%m-%Y"))
