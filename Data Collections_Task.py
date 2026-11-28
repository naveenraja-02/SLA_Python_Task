# 1. List – Shopping Cart
cart = ["apple","gova","orange","grapes","banana"]
print(cart)

cart.append("pineapple")
cart.append("mango")
print(cart)

remove_item = input("Enter item to remove : ")
if remove_item in cart:
    cart.remove(remove_item)
    print(cart)
else:
    print("Item not in cart")

available_cart = input("Enter item to check :  ")
if available_cart in cart:
    print(available_cart , "available")
else:
    print(available_cart, "Not available")

print("Total items in card : ", len(cart))

# 2. Set – Unique Numbers
set1 = {1,4,6,2,7}
set2 = {3,5,4,8,2}

print(set1.union(set2))
print(set1.intersection(set2))
print(set1.difference(set2))

set1.add(9)
set1.remove(4)
print(set1)

# 3. Tuple – Employee Salaries
salary = (23000,32000,24600,42700,33200)

print(f"first salary : ",salary[0])
print(f"last salary : ",salary[-1])
print(f"min salary : ",min(salary))
print(f"max salary : ",max(salary))

salary_count = int(input("Enter the amount of salary: "))
print(salary.count(salary_count))

salary_list = list(salary)
salary_list.append(38900)
print(salary_list)
#4. Dictionary – Student Information
student = {
    "student_id" : 101,
    "name" : "Naveen",
    "age" : 28,
    "course" : "Python Developer"
}

print(student)

student["email"] = "naveen@gmail.com"
print(student)

student["age"] = 29

student.pop("course")
print(student)

if "name" in student:
    print("name exists")
else:
    print("does not exists")

# 5. Dictionary – Mobile Phone Inventory
mobiles = {
    "Samsung": 70000,
    "iPhone 14": 75000,
    "OnePlus": 60000,
    "Realme": 35000,
    "Xiaomi ": 50000
}
print(mobiles)

mobiles["Google Pixel"] = 65000

mobiles["OnePlus"] = 62000

print(mobiles)

