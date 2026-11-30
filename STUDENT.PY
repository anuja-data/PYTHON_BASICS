import datetime
import threading
import time
import grade          # Q7: import module

# Q1: class with constructor
class Student:
    def __init__(self, roll_no, name):
        self.roll_no = roll_no
        self.name = name
        self.__marks = 0                                # private
        self.admission_date = datetime.date.today()     # Q6

    # Q3: getter and setter
    def set_marks(self, marks):
        if marks < 0 or marks > 100:                    # Q5
            raise ValueError("Marks must be between 0 and 100")
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    # Q4: grade using method
    def get_grade(self):
        return grade.calculate_grade(self.__marks)

    # Q2: display
    def display(self):
        print("Roll No:", self.roll_no)
        print("Name:", self.name)
        print("Marks:", self.__marks)
        print("Grade:", self.get_grade())
        print("Admission Date:",
              self.admission_date.strftime("%d-%m-%Y"))

# Q8: report generation
def generate_report():
    print("Report started...")
    time.sleep(2)
    print("Report generation in progress...")
    time.sleep(1)
    print("Report completed")

# Q2: create objects
s1 = Student(1, "Amit")
s2 = Student(2, "Sara")

# Q5: exception handling
try:
    m = int(input("Enter marks for Amit: "))
    s1.set_marks(m)
except ValueError as e:
    print("Error:", e)
else:
    print("Marks saved")
finally:
    print("Finally executed")

s2.set_marks(82)
s1.display()
print()
s2.display()

# Q8: thread with start() and join()
print()
t = threading.Thread(target=generate_report)
t.start()
t.join()
print("Program Completed")