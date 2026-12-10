class Student:
    def __init__(self):
        self.a = input("Enter the student name: ")

    def show(self):
        print("This is non-parameterized constructor")
        print(f"Welcome, {self.a}!")


s1 = Student()
s1.show()
