class grades_management:
    grades_management_name = "student grades management"

    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def add_grade(self, subject, score):
        if score <= 0:
            self.grades += score
            print(f"{self.name} {subject} subject's score is {score}")
        elif score >= 100:
            self.grades += score
            print(f"{self.name} {subject} subject's score is {score}")
        else:
            print(f"action cannot be done, score is not valid")

    def calcute_average(self):
        total_sum = sum(self.grades)
        count = len(self.grades)
        average = total_sum/count
        print(f"{self.name} gpa is {average}")
    
    def get_info(self):
        print(f"student's name is {self.name} and student's average score is {self.calcute_average}")

account_1 = grades_management("Richard", 100)


account_1.add_grade("math", 10)
account_1.calcute_average()
account_1.get_info()