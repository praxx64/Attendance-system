import random

# Step 1: Student list and roll numbers
names = input("Enter student names separated by commas: ")
students = names.split(",")
roll_numbers = list(range(1, len(students) + 1))
random.shuffle(roll_numbers)  # Random roll numbers

print("Students with Roll Numbers:")
for i in range(len(students)):
    print(f"Roll {roll_numbers[i]}: {students[i].title()}")

# Step 2: Nested list for attendance [name, roll, day1, day2, day3...]
attendance = []
for i in range(len(students)):
    attendance.append([students[i].title(), roll_numbers[i]])

# Step 3: Function to take attendance for ONE day
def take_attendance(days):
    print(f"\n--- Day {days} Attendance ---")
    for student in attendance:
        name = student[0]
        roll = student[1]
        while True:
            status = input(f"{roll}: {name} (P/A): ").upper()
            if status == "P" or status == "A":
                student.append(status)
                break
            print("Type P or A only!")

# Step 4: Simple loop for multiple days (no recursion)
days = int(input("How many days? "))
for day in range(1, days + 1):
    take_attendance(day)

# Step 5: Function to calculate stats for ONE student
def student_stats(record):
    name = record[0]
    total_days = len(record) - 2  # minus name and roll
    present_count = 0
    
    for status in record[2:]:  # from day 1 onwards
        if status == "P":
            present_count += 1
    
    absent_count = total_days - present_count
    percent = (present_count / total_days) * 100 if total_days > 0 else 0
    return [name, present_count, absent_count, round(percent, 1)]

# Step 6: Generate full report
print("\n" + "="*50)
print("FINAL ATTENDANCE REPORT")
print("="*50)

# Calculate stats for all students
all_stats = []
total_present = 0
total_absent = 0

for student_record in attendance:
    stats = student_stats(student_record)
    all_stats.append(stats)
    total_present += stats[1]
    total_absent += stats[2]

# Print attendance list
print("\n1. ATTENDANCE LIST:")
print("Name\t\tP\tA\t%")
for stat in all_stats:
    print(f"{stat[0]}\t\t{stat[1]}\t{stat[2]}\t{stat[3]}%")

# Print totals
total_percent = (total_present / (total_present + total_absent)) * 100 if (total_present + total_absent) > 0 else 0
print("\n2.CLASS TOTALS:")
print(f"Total Present: {total_present}")
print(f"Total Absent: {total_absent}")
print(f"Class %: {round(total_percent, 1)}%")

# Low attendance students (<75%)
print("\n3. LOW ATTENDANCE (<75%):")
low_students = []
for stat in all_stats:
    if stat[3] < 75:
        low_students.append(stat)

if low_students:
    for student in low_students:
        print(f"- {student[0]}: {student[3]}%")
else:
    print("None!")

# Highest attendance
print("\n4. HIGHEST ATTENDANCE:")
highest_percent = 0
top_student = ""
for stat in all_stats:
    if stat[3] > highest_percent:
        highest_percent = stat[3]
        top_student = stat[0]

print(f"- {top_student}: {highest_percent}% has highest attendance.")