
class Student:
    def __init__(self, name, roll_no, department):
        self.name = name
        self.roll_no = roll_no
        self.department = department

    def display_details(self):
        print("----- Student Details -----")
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Department:", self.department)


student1 = Student("Samiksha", "101", "CSE")

student1.display_details()
