class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}"

class Job:
    def __init__(self, job_title, salary):
        self.job_title = job_title
        self.salary = salary

    def __str__(self):
        return f"Job Title: {self.job_title}, Salary: {self.salary}"


class Employee(Person, Job):
    def __init__(self, name, age, job_title, salary):
        Person.__init__(self, name, age)
        Job.__init__(self, job_title, salary)

    def __str__(self):
        return f"{Person.__str__(self)} | {Job.__str__(self)}"
    
employee_instance = Employee(name="John", age=23, job_title="Programmer", salary="£100k")

print(employee_instance)