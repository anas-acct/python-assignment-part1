# TASK 1: Data Cleaning..................................................................


raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

cleaned_students = []

for s in raw_students:
    # cleaning name...
    name = s["name"].strip().title()

    # converting roll...
    roll = int(s["roll"])

    # converting marks string to list, I am converting marks string into list because calculations need integers
    marks_split = s["marks_str"].split(", ")
    marks = []
    for m in marks_split:
        marks.append(int(m))

    # checking valid name...
    valid = True
    for word in name.split():
        if not word.isalpha():
            valid = False

    if valid:
        print("✓ Valid name")
    else:
        print("✗ Invalid name")

    # printing profile...
    print("================================")
    print(f"Student : {name}")
    print(f"Roll No : {roll}")
    print(f"Marks   : {marks}")
    print("================================")

    cleaned_students.append((name, roll, marks))

    # special case...
    if roll == 103:
        print("Upper:", name.upper())
        print("Lower:", name.lower())


# Task 2: Marks analysis...........................................................

student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

print("\nSubject-wise performance:")

for i in range(len(subjects)):
    m = marks[i]

    if m >= 90:
        grade = "A+"
    elif m >= 80:
        grade = "A"
    elif m >= 70:
        grade = "B"
    elif m >= 60:
        grade = "C"
    else:
        grade = "F"

    print(subjects[i], ":", m, "-", grade)

# total and average...
total = sum(marks)
avg = round(total / len(marks), 2)

print("Total:", total)
print("Average:", avg)

# highest and lowest...
max_marks = max(marks)
min_marks = min(marks)

print("Highest:", subjects[marks.index(max_marks)], max_marks)
print("Lowest :", subjects[marks.index(min_marks)], min_marks)


# while loop for new subjects...
count = 0

while True:
    sub = input("Enter subject name (or done): ")

    if sub.lower() == "done":
        break

    mark_input = input("Enter marks: ")

    if not mark_input.isdigit():
        print("Invalid input")
        continue

    mark = int(mark_input)

    if mark < 0 or mark > 100:
        print("Marks should be 0-100")
        continue

    subjects.append(sub)
    marks.append(mark)
    count += 1

print("New subjects added:", count)

new_avg = round(sum(marks) / len(marks), 2)
print("Updated average:", new_avg)

# Task 3: Class performance.......................................................

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

print("\nName              | Average | Status")
print("----------------------------------------")

pass_count = 0
fail_count = 0
total_avg_sum = 0

topper_name = ""
topper_avg = 0

for name, marks in class_data:
    avg = round(sum(marks) / len(marks), 2)
    total_avg_sum += avg

    if avg >= 60:
        status = "Pass"
        pass_count += 1
    else:
        status = "Fail"
        fail_count += 1

    print(f"{name:<18} | {avg:>6}  | {status}")

    if avg > topper_avg:
        topper_avg = avg
        topper_name = name

print("\nPassed:", pass_count)
print("Failed:", fail_count)

print("Topper:", topper_name, topper_avg)

class_avg = round(total_avg_sum / len(class_data), 2)
print("Class Average:", class_avg)


# Task 4: String operations.........................................................

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# step 1....
clean_essay = essay.strip()
print("Clean:", clean_essay)

# step 2....
print("Title Case:", clean_essay.title())

# step 3....
count = clean_essay.count("python")
print("Count of python:", count)

# step 4....
replaced = clean_essay.replace("python", "Python 🐍")
print("Replaced:", replaced)

# step 5....
sentences = clean_essay.split(". ")
print("Sentences:", sentences)

# step 6....
print("\nNumbered sentences:")
for i in range(len(sentences)):
    s = sentences[i]
    if not s.endswith("."):
        s += "."
    print(i+1, s)