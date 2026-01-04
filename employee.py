class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age


class Employee(Person):
    def __init__(self, name: str, age: int, position: str, salary: float):
        super().__init__(name, age)
        self.position = position
        self.salary = salary

    def display_info(self) -> None:
        print("Employee Information")
        print("-" * 25)
        print(f"Name     : {self.name}")
        print(f"Age      : {self.age}")
        print(f"Position : {self.position}")
        print(f"Salary   : ${self.salary}")


if __name__ == "__main__":
    emp = Employee("Ali Valiyev", 25, "Software Developer", 1200)
    emp.display_info()
