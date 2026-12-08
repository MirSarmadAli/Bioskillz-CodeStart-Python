# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 05: Dictionaries & Sets (Session 05)
# ============================================================
#
#  Name            : Sarmad Ali
#  GitHub username : MirSarmadAli
#  Date            : 08 Dec 2026
#
#  ⚠ BEFORE YOU START
#  Practise the Session 05 examples and the Week 3 Reference
#  Guide first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_05.py   (no spaces)
#                    e.g. ali_raza_task_05.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 4 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================


# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1)  d = {"a": 1, "b": 2}
#     print(d["b"])
#     My prediction: 2
#
# 2)  d = {"a": 1}
#     print(d.get("z", 0))
#     My prediction:    0
#
# 3)  d = {"x": 5}
#     d["x"] = 9
#     print(d)
#     My prediction:    {'x':9}
#
# 4)  print(len({"a": 1, "a": 2}))
#     My prediction:    1
#
# 5)  print(len({1, 2, 2, 3}))
#     My prediction:    3
#
# 6)  print(sorted({1, 2} | {2, 3}))
#     My prediction:    [1, 2, 3]


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# This program should print Ali's marks, add Omar with 64,
# print every name with its marks, and add 5 to a SET called
# seen. It has 4 bugs.
#
#     marks = {"Ali": 72, "Sara": 95}
#     print(marks["ali"])
#     marks.append("Omar", 64)
#
#     for name, m in marks:
#         print(name, m)
#
#     seen = {}
#     seen.add(5)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

marks = {"Ali": 72, "Sara": 95}
print(marks["Ali"])  # lowercase "ali" throws a keyerror cuz keys are case sensitive
marks["Omar"] = 64  # dicts dont have .append(), gotta just assign the key directly

for name, m in marks.items():  # looping a dict directly only gives keys so unpacking into 2 vars crashes, need .items()
    print(name, m)

seen = set()  # {} makes an empty dict not a set so .add() wont work
seen.add(5)

# ------------------------------------------------------------
# Exercise 3: Word frequency counter
# ------------------------------------------------------------
# Write a program that:
#   1. Asks for a sentence
#   2. Makes it lowercase and splits it into words
#   3. Counts each word with a dictionary and .get()
#   4. Prints each word and its count
#   5. Prints how many UNIQUE words there are (use a set)
#
# Example:
#   Sentence: The cat and the hat
#   the: 2
#   cat: 1
#   and: 1
#   hat: 1
#   Unique words: 4
#
# Bonus: also print the most common word.
#
# Write your code below:

sentence = input("Sentence: ")
words = sentence.lower().split()

counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1

for word, count in counts.items():
    print(f"{word}: {count}")

unique_words = set(words)
print(f"Unique words: {len(unique_words)}")

# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Student dictionary
# ------------------------------------------------------------
# 1. Make a dictionary of 5 students and their marks.
# 2. Add a 6th student.
# 3. Update one student's marks.
# 4. Delete one student (use del or pop).
# 5. Print every student and marks using .items().
# 6. Print the topper (name and marks) and the class average.
#
# Example (last two lines):
#   Topper: Sara (95)
#   Average: 78.5   (yours will depend on your marks)
#
# Write your code below:

students = {
    "Ali": 78,
    "Sara": 92,
    "Bilal": 65,
    "Zoya": 88,
    "Usman": 74,
}

# 2. Add a 6th student
students["Hina"] = 84

# 3. Update one student's marks
students["Bilal"] = 71

# 4. Delete one student
del students["Usman"]

# 5. Print every student and marks using .items()
for name, marks in students.items():
    print(f"{name}: {marks}")

# 6. Print the topper and class average
if students:
    topper_name, topper_marks = max(students.items(), key=lambda item: item[1])
    average = sum(students.values()) / len(students)
    print(f"Topper: {topper_name} ({topper_marks})")
    print(f"Average: {average:.1f}")

# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1)  d = {"a": 1, "b": 2}
#     print(list(d.keys()))
#     My prediction:
#
# 2)  d = {"a": 1}
#     d["b"] = d.get("b", 0) + 1
#     print(d)
#     My prediction:
#
# 3)  print("a" in {"a": 1, "b": 2}, 1 in {"a": 1, "b": 2})
#     My prediction:
#
# 4)  s = {3, 1, 3, 2}
#     s.add(1)
#     print(len(s))
#     My prediction:
#
# 5)  print(sorted({1, 2, 3} & {2, 3, 4}))
#     My prediction:
#
# 6)  student = {"name": "Ali", "marks": [72, 80]}
#     print(student["marks"][1])
#     My prediction:



# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# This program should count how many times each fruit
# appears, print the counts, and print the unique fruits
# in sorted order. It has 4 bugs.
#
#     fruits = ["apple", "mango", "apple", "kiwi"]
#     count = {}
#     for f in fruits:
#         count[f] = count[f] + 1
#
#     for fruit, n in count.item():
#         print(fruit, n)
#
#     unique = set(fruits)
#     print(unique[0])
#     print(sorted(unique)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

fruits = ["apple", "mango", "apple", "kiwi"]
count = {}
for f in fruits:
    count[f] = count.get(f, 0) + 1  # key isnt in count yet on first seen, so count[f] would KeyError; .get(f, 0) defaults to 0

for fruit, n in count.items():  # dict method is .items() with an s, .item() throws AttributeError
    print(fruit, n)

unique = set(fruits)
print(sorted(unique))  # sets aren't subscriptable so unique[0] crashes with TypeError
#                       and sorted() was missing a closing )

# ------------------------------------------------------------
# Task 4: Phone book
# ------------------------------------------------------------
# Write a menu that repeats (while True):
#   1. Add contact     -> ask for a name and number, save it
#   2. Search contact  -> ask for a name; use .get() to print
#                         the number or "Not found"
#   3. Delete contact  -> remove it (print a message if it
#                         isn't there)
#   4. Show all        -> print every name and number
#   5. Quit            -> break
#
# Example:
#   1) Add  2) Search  3) Delete  4) Show  5) Quit
#   Choose: 1
#   Name: Ali
#   Number: 0300-1234567
#   Choose: 2
#   Name: Sara
#   Not found
#
# Write your code below:

phonebook = {}

while True:
    print("\n1) Add  2) Search  3) Delete  4) Show  5) Quit")
    choice = input("Choose: ").strip()

    if choice == "1":
        name = input("Name: ").strip()
        number = input("Number: ").strip()
        phonebook[name] = number
    elif choice == "2":
        name = input("Name: ").strip()
        print(phonebook.get(name, "Not found"))
    elif choice == "3":
        name = input("Name: ").strip()
        if name in phonebook:
            del phonebook[name]
            print("Deleted")
        else:
            print("Not found")
    elif choice == "4":
        if not phonebook:
            print("Phone book is empty")
        else:
            for name, number in phonebook.items():
                print(f"{name}: {number}")
    elif choice == "5":
        break
    else:
        print("Invalid choice")

# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Solve a small problem from YOUR field using dictionaries or
# sets. Choose ONE option (or create your own):
#
#   Option A: Base counter
#     Ask for a DNA sequence. Count A, T, G and C with a
#     dictionary and print each count.
#     Example: ATGCAT -> {'A': 2, 'T': 2, 'G': 1, 'C': 1}
#
#   Option B: Compare two species lists
#     Make two sets of species found at two sites. Print the
#     species found at both sites, at only site 1, and the
#     total number of different species.
#
#   Option C: Your own idea
#     Any problem from your subject that uses a dict or set.
#     Describe it in a comment first.
#
# Write your code below:

# Option C: Track how many times each SQL keyword appears in a query
# and list the unique tables referenced using sets.

query = input("Enter a SQL query: ").strip()
tokens = query.upper().replace(",", " ").replace(";", " ").split()

sql_keywords = {"SELECT", "FROM", "WHERE", "JOIN", "ON", "GROUP", "BY", "HAVING", "ORDER", "INSERT", "INTO", "VALUES", "UPDATE", "SET", "DELETE"}
keyword_counts = {}
tables = set()

for i, token in enumerate(tokens):
    if token in sql_keywords:
        keyword_counts[token] = keyword_counts.get(token, 0) + 1
    if token in ("FROM", "JOIN", "INTO", "UPDATE") and i + 1 < len(tokens):
        next_tok = tokens[i + 1]
        if next_tok not in sql_keywords:
            tables.add(next_tok.lower())

print("Keyword counts:", keyword_counts)
print("Unique tables:", tables)