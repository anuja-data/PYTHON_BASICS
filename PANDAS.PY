
import pandas as pd

# 1. Create DataFrame
data = {
    "python": [34, 26, 36, 87],
    "Dsa": [78, 56, 38, 97],
    "ADBMS": [25, 84, 83, 91],
    "NIT": [27, 98, 13, 33]
}

df = pd.DataFrame(data)
print("DataFrame:")
print(df)


# 2. Create Series
marks = pd.Series([78, 89, 63, 56])
print("\nSeries:")
print(marks)


# 3. Series with Custom Index
marks = pd.Series(
    [78, 89, 63, 56],
    index=["Rohit", "Arya", "Swara", "Ketan"]
)
print("\nCustom Index:")
print(marks)


# 4. Access Series Elements
print("\nAccess Elements:")
print(marks["Rohit"])
print(marks["Swara"])
print(marks["Ketan"])


# 5. Series Operations
print("\nSeries Operations:")
print("Mean:", marks.mean())
print("Minimum:", marks.min())
print("Maximum:", marks.max())
print("Sum:", marks.sum())


# 6. Create DataFrame with Student Names
data = {
    "student name": ["Rohit", "Arya", "Swara", "Ketan"],
    "python": [34, 26, 36, 87],
    "Dsa": [78, 56, 38, 97],
    "ADBMS": [25, 84, 83, 91],
    "NIT": [27, 98, 13, 33]
}

df = pd.DataFrame(data)
print("\nStudent DataFrame:")
print(df)


# 7. DataFrame Properties
print("\nDataFrame Properties:")
print("Shape:", df.shape)
print("Columns:", df.columns)
print("Index:", df.index)
print("Data Types:")
print(df.dtypes)
print("Size:", df.size)


# 8. Select One Column
print("\nStudent Names:")
print(df["student name"])


# 9. Select Rows Using loc
print("\nSelect Row:")
print(df.loc[3])

print("\nSelect Rows 1 to 3:")
print(df.loc[1:3])

print("\nSelect Rows 0 to 2:")
print(df.loc[0:2])


# 10. Select Particular Row and Column
print("\nPython Marks of First Student:")
print(df.loc[0, "python"])


# 11. Add Total Column
df["total"] = (
    df["python"] + df["Dsa"] +
    df["ADBMS"] + df["NIT"]
)

print("\nAfter Adding Total:")
print(df)


# 12. Rename Column
df.rename(columns={"NIT": "Net Tech"}, inplace=True)

print("\nAfter Renaming Column:")
print(df)


# 13. Delete Total Column
df.drop(columns=["total"], inplace=True)

print("\nAfter Deleting Total Column:")
print(df)
