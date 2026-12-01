# Exception Handling:

students_name = ["Naveen","Vignesh","Ram","Hari","Abi"]

try:
    index_num = int(input("Please enter your index number: "))
    print(students_name[index_num])

except IndexError:
    print("Invalid Index")

except ValueError:
    print("Invalid Value")

# File Handling

name = input("Enter your name: ")
age = input("Enter your age: ")
course = input("Enter your course: ")

with open("Student.txt","a") as file:
    file.write(f"Name: {name}\n")
    file.write(f"Age: {age}\n")
    file.write(f"Course: {course}\n")

with open("Student.txt","r") as file:
    print(file.read())

# Multi-file Handling

with open("notes.txt", "a") as file:
    file.write(f"Hi Im naveen\n")
    file.write(f"I completed BE-EEE at 2018\n")
    file.write(f"I have an 7 years experience in IT\n")
    file.write(f"Currently im working in Chennai\n")
    file.write(f"I have done the fullstack developer course\n")

with open("notes.txt", "r") as file:
    lines = file.readlines()
    print(lines)

for line in lines:
    print(line.strip())

print("total number of lines: ",len(lines))

-----------------------------------------------
output : 

Please enter your index number: 0
Naveen
-----------------------------------------------
Enter your name: Naveen R
Enter your age: 29
Enter your course: Fullstack
-----------------------------------------------
Hi Im naveen
I completed BE-EEE at 2018
I have an 7 years experience in IT
Currently im working in Chennai
I have done the fullstack developer course
total number of lines:  5



