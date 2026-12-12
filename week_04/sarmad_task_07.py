# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 07: NumPy & pandas (Session 07)
# ============================================================
#
#  Name            : Mir M Sarmad Ali
#  GitHub username : MirSarmadAli
#  Date            : 12 Dec 2026
#
#  ⚠ BEFORE YOU START
#  Practise the Session 07 examples and the Week 4 Reference Guide
#  first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_07.py   (no spaces)
#                    e.g. ali_raza_task_07.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 11 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================
#
#  📂 FILES YOU NEED
#  Download students.csv from the CodeStart GitHub repo and
#  save it in the SAME folder as this file.
#  Install the libraries once, in the VS Code terminal:
#      pip install numpy pandas openpyxl   (Mac: pip3 install ...)
#  Using Google Colab? They are already installed: just upload
#  students.csv in the Files panel on the left.
# ============================================================

# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

import numpy as np
import pandas as pd

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1)  print(np.array([1, 2, 3]) * 2)
#     My prediction: [2 4 6]
#
# 2)  print([1, 2, 3] * 2)
#     My prediction: [1, 2, 3, 1, 2, 3]
#
# 3)  a = np.array([4, 8, 6])
#     print(a.mean())
#     My prediction: 6.0
#
# 4)  a = np.array([5, 12, 8])
#     print(a[a > 6])
#     My prediction: [12  8]
#
# 5)  df = pd.read_csv("students.csv")
#     print(df.shape)
#     My prediction: (rows, columns)
#
# 6)  print(df["python"].max())
#     My prediction: A single number


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# This program should show the first rows, print the Python
# average, keep group B students with 80+, and sort by marks.
# It has 4 bugs.
#
#     df = pd.read_csv("students.csv")
#     print(df.head)
#
#     print(df["Python"].mean())
#
#     top = df[df["python"] >= 80 and df["group"] == "B"]
#     ranked = df.sort_values("python", ascending=false)
#
# Hint: one bug gives no error at all. It just prints
# something strange.
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

import pandas as pd

df = pd.read_csv("students.csv")

# forgot the brackets () so it didnt actually call the function
print(df.head())

# column name is lowercase "python", not capital
print(df["python"].mean())

# pandas uses & instead of 'and', and both parts need brackets
top = df[(df["python"] >= 80) & (df["group"] == "B")]

# False needs a capital F, and sorted 'top' instead of 'df' to keep the filter
ranked = top.sort_values("python", ascending=False)

# ------------------------------------------------------------
# Exercise 3: Attendance check
# ------------------------------------------------------------
# Using students.csv:
#   1. Print the average attendance, rounded to 2 decimals
#   2. Print the students with attendance below 80
#   3. Add a column "passed" that is True when python >= 50
#   4. Save everything to results.csv (index=False)
#
# Expected output:
#   Average attendance: 85.83
#      name  attendance
#   2  Omar          75
#   4  Zain          70
#   Saved results.csv
#
# Bonus: print the average attendance of each group using
# groupby.
#
# Write your code below:

import pandas as pd

df = pd.read_csv("students.csv")

avg_att = round(df["attendance"].mean(), 2)
print("Average attendance:", avg_att)

low_att = df[df["attendance"] < 80][["name", "attendance"]]
print(low_att)

df["passed"] = df["python"] >= 50

df.to_csv("results.csv", index=False)
print("Saved results.csv")

print(df.groupby("group")["attendance"].mean())

# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: NumPy marks
# ------------------------------------------------------------
# 1. Make a NumPy array of 8 marks (any values out of 100).
# 2. Print the mean, max and min.
# 3. Print only the marks ABOVE the mean (use a mask).
# 4. Count how many marks are 80 or more.
# 5. Add 5 bonus marks to every student and print the new array.
#
# Example with [72, 95, 64, 88, 45, 81, 77, 90]:
#   Mean: 76.5   Max: 95   Min: 45
#   Above mean: [95 88 81 77 90]
#   80 or more: 4
#   With bonus: [ 77 100  69  93  50  86  82  95]
#
# Write your code below:

import pandas as pd

df = pd.read_csv("students.csv")

avg_att = round(df["attendance"].mean(), 2)
print(f"Average attendance: {avg_att}")

low_att = df[df["attendance"] < 80][["name", "attendance"]]
print(low_att)

df["passed"] = df["python"] >= 50

df.to_csv("results.csv", index=False)
print("Saved results.csv")

print(df.groupby("group")["attendance"].mean())

# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1)  print(np.array([10, 20, 30]) + np.array([1, 2, 3]))
#     My prediction: [11 22 33]
#
# 2)  a = np.array([4, 7, 9, 2])
#     print(a[a % 2 == 0])
#     My prediction: [4 2]
#
# 3)  print(np.arange(1, 6))
#     My prediction: [1 2 3 4 5]
#
# 4)  df = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
#     print(df.shape)
#     My prediction: (3, 2)
#
# 5)  print(df["y"].sum())
#     My prediction: 15
#
# 6)  print(len(df[df["x"] > 1]))
#     My prediction: 2



# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# This program should print the table's size, print the Python
# average, keep students with attendance above 80 AND python
# above 60, and save them to good.csv. It has 4 bugs.
#
#     df = pd.read_csv("students.csv")
#     print(df.shape())
#
#     avg = df["python"].mean
#     print("Average:", avg)
#
#     good = df[df["attendance"] > 80 & df["python"] > 60]
#     good.to_csv("good.csv", index=false)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

import pandas as pd

df = pd.read_csv("students.csv")

# shape is a property not a function, so removed the brackets ()
print(df.shape)

# added brackets () to mean so it actually calculates the average
avg = df["python"].mean()
print("Average:", avg)

# added brackets around both conditions because & runs before >
good = df[(df["attendance"] > 80) & (df["python"] > 60)]

# False needs a capital F in python
good.to_csv("good.csv", index=False)

# ------------------------------------------------------------
# Task 4: Analyse students.csv
# ------------------------------------------------------------
# Load students.csv and answer each question with code:
#   1. How many rows and columns? Show the first 3 rows.
#   2. Who is the topper in python? (name and marks)
#   3. What is the average of python and of biology?
#   4. How many values are missing in each column?
#   5. What is the average python mark of each group?
#   6. Add a "grade" column using your get_grade() function
#      from Task 06 and .apply()
#   7. Sort by python, highest first, and save the result to
#      class_report.xlsx (index=False)
#
# Some expected answers:
#   (6, 5)
#   Topper: Sara 95
#   Group averages: A 60.3, B 88.0
#
# Write your code below:

import pandas as pd

df = pd.read_csv("students.csv")

print(df.shape)
print(df.head(3))

topper = df.loc[df["python"].idxmax()]
print(f"Topper: {topper['name']} {topper['python']}")

print("Python average:", round(df["python"].mean(), 2))
print("Biology average:", round(df["biology"].mean(), 2))

print(df.isna().sum())

print(df.groupby("group")["python"].mean().round(1))

def get_grade(mark):
    if mark >= 85:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 50:
        return "C"
    else:
        return "F"

df["grade"] = df["python"].apply(get_grade)

df_sorted = df.sort_values("python", ascending=False)
df_sorted.to_excel("class_report.xlsx", index=False)

# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Make a small dataset from YOUR subject, with at least
# 6 rows and 3 columns. Either:
#   - create a CSV file in Excel or a text editor, or
#   - build a DataFrame from a dictionary (Session 05!)
#
# Ideas: lab readings (sample, temperature, pH), plant growth
# (plant, week, height), patient data (age, weight, BP),
# sales (item, city, units).
#
# Then:
#   1. Show it with head() and describe()
#   2. Filter rows with one condition
#   3. Sort by one column
#   4. Use groupby (if you have a category column)
#   5. Save your result to a CSV or Excel file
# Add a comment above each step saying what it shows.
#
# Write your code below:
import pandas as pd

data = {
    "algorithm": ["Bubble Sort", "Merge Sort", "Quick Sort", "Linear Search", "Binary Search", "Insertion Sort"],
    "category": ["Sorting", "Sorting", "Sorting", "Searching", "Searching", "Sorting"],
    "time_ms": [48.5, 6.2, 5.4, 12.0, 0.8, 31.2]
}

df = pd.DataFrame(data)

# shows the first few rows and summary stats of the dataset
print(df.head())
print(df.describe())

# filters algorithms that finished in under 10 ms
fast_algos = df[df["time_ms"] < 10]
print(fast_algos)

# sorts all algorithms from fastest to slowest
sorted_df = df.sort_values("time_ms")
print(sorted_df)

# finds the average runtime for sorting vs searching
avg_by_category = df.groupby("category")["time_ms"].mean()
print(avg_by_category)

# saves the sorted table to a csv file
sorted_df.to_csv("algorithms.csv", index=False)
print("Saved algorithms.csv")