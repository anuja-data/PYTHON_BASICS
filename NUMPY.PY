
import numpy as np

# 1. Average without NumPy
marks = [41, 78, 97, 45]
total = 0

for m in marks:
    total = total + m

avg = total / len(marks)
print("Average without NumPy:", avg)


# 2. One Dimensional Array
marks = np.array([78, 85, 53, 95])
print("1D Array:", marks)
print("Average:", marks.mean())


# 3. Zero Dimensional Array
a = np.array(90)
print("Zero Dimensional Array:", a)


# 4. One Dimensional Array
a = np.array([90, 76])
print("1D Array:", a)


# 5. Two Dimensional Array
marks = np.array([
    [34, 26, 36, 87],
    [78, 56, 38, 97],
    [25, 84, 83, 91],
    [27, 98, 13, 33]
])
print("2D Array:")
print(marks)


# 6. Array Properties
print("Dimension:", marks.ndim)
print("Shape:", marks.shape)
print("Size:", marks.size)
print("Data Type:", marks.dtype)


# 7. Array Creation Functions
print("Zeros:")
print(np.zeros((3, 3)))

print("Ones:")
print(np.ones((2, 5)))

print("Arange:")
print(np.arange(1, 11))

print("Linspace:")
print(np.linspace(0, 100, 5))


# 8. Indexing and Slicing
marks = np.array([
    [78, 85, 94, 82],
    [64, 82, 28, 16],
    [36, 28, 10, 34],
    [25, 38, 49, 90]
])

print("First Student:", marks[0])
print("First Subject:", marks[:, 0])
print("Second Student Third Subject:", marks[1, 2])
print("First Two Students:")
print(marks[0:2, :])


# 9. Mathematical Operations
a = np.array([90, 76])

print("Original:", a)
print("Multiplication:", a * 2)
print("Addition:", a + 5)
print("Subtraction:", a - 10)
print("Division:", a / 5)


# 10. Aggregation Functions
print("Sum:", a.sum())
print("Average:", a.mean())
print("Minimum:", a.min())
print("Maximum:", a.max())


# 11. Axis Operations
marks = np.array([
    [78, 85, 94, 82],
    [64, 82, 28, 16],
    [36, 28, 10, 34],
    [25, 38, 49, 90]
])

print("Subject Wise Average:", marks.mean(axis=0))
print("Student Wise Average:", marks.mean(axis=1))


# 12. Student Performance Analysis
students = np.array(["Sneha", "Priya", "Kamla", "Vimla"])

marks = np.array([
    [78, 85, 94, 82],
    [64, 82, 28, 16],
    [36, 28, 10, 34],
    [25, 38, 49, 90]
])

sub_avg = marks.mean(axis=1)
print("Student Average:", sub_avg)

at_risk = students[sub_avg < 65]
print("At Risk Students:", at_risk)

failed = (marks < 40).sum(axis=1)
print("Failed Subjects:", failed)

highest = marks.max(axis=0)
print("Highest Marks:", highest)

high = marks.max(axis=1)
print("Highest Marks of Each Student:", high)

top_stud = students[sub_avg > 75]
print("Students Above 75%:", top_stud)

low = marks.min(axis=0)
print("Lowest Marks:", low)

failed_count = (marks < 40).sum(axis=0)
print("Failed Students in Each Subject:", failed_count)

updated_marks = np.clip(marks + 5, 0, 100)
print("Original Marks:")
print(marks)

print("Updated Marks:")
print(updated_marks)


# 13. Element-wise and Matrix Multiplication
a = np.array([
    [1, 2],
    [3, 4]
])

b = np.array([
    [2, 3],
    [4, 5]
])

print("Element-wise Multiplication:")
print(a * b)

print("Matrix Multiplication:")
print(a @ b)


# 14. Transpose
print("Transpose:")
print(a.T)


# 15. Sales Data Analysis
sales = np.array([
    [100, 120, 150, 130, 160],
    [80, 95, 84, 57, 69],
    [200, 250, 156, 270, 203]
])

products = np.array(["Laptop", "Headphone", "Mobile"])

tot_sales = sales.sum(axis=1)
print("Total Sales Per Product:", tot_sales)

dtot_sales = sales.sum(axis=0)
print("Total Sales Per Day:", dtot_sales)

day_avg = sales.mean(axis=0)
print("Average Sales Per Day:", day_avg)

print("Best Selling Product:", products[np.argmax(tot_sales)])


# 16. Electricity Consumption Analysis
consumption = np.array([
    [2.1, 1.8, 1.5, 2.8],
    [3.6, 4.5, 4.3, 4.9],
    [6.9, 9.6, 6.6, 6.7]
])

peak = np.max(consumption)
peak_hour = np.argmax(consumption)

print("Peak Consumption:", peak)
print("Peak Index:", peak_hour)

print("Average Consumption:", np.mean(consumption))
print("Variation:", np.std(consumption))


# 17. Healthcare Data Analysis
h_rate = np.array([
    [72, 76, 79],
    [73, 85, 90],
    [73, 82, 78]
])

print("Average Heart Rate:")
print(h_rate.mean(axis=0))

print("Highest Reading:")
print(h_rate.max(axis=0))

print("Readings Above 80:")
print(h_rate[h_rate > 80])
