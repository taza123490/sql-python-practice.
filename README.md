python-exercises
sql-exercises# Simple loop and condition practice

names = ["Alice", "Bob", "Charlie", "Diana"]

for name in names:
    if name.startswith("C"):
        print(f"{name} starts with C")
    else:
        print(f"{name} does not start with C")# A very simple calculator function

def calculator(a, b, operation):
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        return a / b if b != 0 else "Error: Division by zero"
    else:
        return "Unknown operation"

print(calculator(10, 5, "add"))
print(calculator(10, 5, "divide"))-- Select all students
SELECT * FROM students;

-- Get all students with grade A
SELECT name, grade
FROM students
WHERE grade = 'A';

-- Count how many students per grade
SELECT grade, COUNT(*) as total
FROM students
GROUP BY grade;-- Join students and courses
SELECT s.name, c.course_name
FROM students s
JOIN enrollments e ON s.id = e.student_id
JOIN courses c ON e.course_id = c.id;
