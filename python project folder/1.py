class student:
    college = "ABC College"
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

        def calculate_average(self):
            return sum(self.marks) / len(self.marks)

        s1 = student("John", [85, 90, 95])
        print("Name :", s1.name)
        print("Average:", s1.calculate_average())
