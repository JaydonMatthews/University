class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"Employee Name: {self.name}, Salary: {self.salary}"

class Manager(Employee):
    def __init__(self, name, salary, department_name):
        super().__init__(name, salary)
        self.department_name = department_name

    def __str__(self):
        return f"{super().__str__()}, Department Name: {self.department_name}"

class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def __str__(self):
        return f"{super().__str__()}, Programming Language: {self.programming_language}"
    

manager_instance = Manager(name="Jeff", salary="£100k", department_name="Finance")

developer_instance = Developer(name="Tim", salary="£80k", programming_language="C++")

print(manager_instance)
print(developer_instance)