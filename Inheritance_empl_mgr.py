class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size


e1 = Employee('chandru', 1000)
mgr = Manager('Sri', 1300, 10)

print(e1.name)
print(e1.salary)

print(mgr.name)
print(mgr.salary)
print(mgr.team_size)
