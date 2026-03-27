# List to store student data
students = []

# Input data for 5 students
for i in range(5):
    print(f"\nEnter details for Student {i+1}:")
    name = input("Name: ")
    age = int(input("Age: "))
    marks = float(input("Marks: "))

    student = {
        "name": name,
        "age": age,
        "marks": marks
    }

    students.append(student)

# Print all student data
print("\nStudent Data:")
for s in students:
    print(s)

# Calculate average marks
total = 0
for s in students:
    total += s["marks"]

average = total / 5

print("\nAverage Marks:", average)