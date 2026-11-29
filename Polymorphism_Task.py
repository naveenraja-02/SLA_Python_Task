class Employee:
    def calculate_salary(self):
        pass

class PermanentEmployee(Employee):
    def __init__(self, basic_salary, bonus):
        self.basic_salary = basic_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.basic_salary + self.bonus

class ContractEmployee(Employee):
    def __init__(self, working_hours, hourly_rate):
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.working_hours * self.hourly_rate

class Intern(Employee):
    def __init__(self, daily_stipend, working_days):
        self.daily_stipend = daily_stipend
        self.working_days = working_days

    def calculate_salary(self):
        return self.daily_stipend * self.working_days

permanent_emp = PermanentEmployee(50000, 10000)
contract_emp = ContractEmployee(160, 300)
intern_emp = Intern(500, 22)

print("Permanent Employee Salary :", permanent_emp.calculate_salary())
print("Contract Employee Salary  :", contract_emp.calculate_salary())
print("Intern Salary             :", intern_emp.calculate_salary())


Output :

Permanent Employee Salary : 60000
Contract Employee Salary  : 48000
Intern Salary             : 11000
