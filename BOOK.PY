import datetime
import threading
import time
import fine      # Q7

# Q1: class + constructor
class Book:
    def __init__(self, book_id, title):
        self.book_id = book_id
        self.title = title
        self.__price = 0                                  # private
        self.issue_date = datetime.date(2026, 11, 20)     # Q6

    # Q3: getter and setter
    def set_price(self, price):
        if price <= 0:                                    # Q5
            raise ValueError("Price must be greater than 0")
        self.__price = price

    def get_price(self):
        return self.__price

    # Q4: fine calculation method
    def get_fine(self, return_date):
        days_late = (return_date - self.issue_date).days - 14
        return fine.calculate_fine(days_late)

    # Q2: display
    def display(self):
        print("Book ID:", self.book_id)
        print("Title:", self.title)
        print("Price:", self.get_price())
        print("Issue Date:",
              self.issue_date.strftime("%d-%m-%Y"))

# Q8: report
def generate_report():
    print("Report started...")
    time.sleep(2)
    print("Report completed")

# Q2: objects
b1 = Book(101, "Python Basics")
b2 = Book(102, "Data Structures")

# Q5: exception handling
try:
    p = int(input("Enter price for b1: "))
    b1.set_price(p)
except ValueError as e:
    print("Error:", e)
else:
    print("Price saved")
finally:
    print("Finally executed")

b2.set_price(450)
b1.display()
print()
b2.display()

return_date = datetime.date(2026, 12, 8)
print("\nFine for b1:", b1.get_fine(return_date))

# Q8: thread
t = threading.Thread(target=generate_report)
t.start()
t.join()
print("Program Completed")