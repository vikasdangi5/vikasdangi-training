# Q6. Create a Student Report System:
# • Create 'report.txt' with 5 students and marks:
# Rahul-85, Priya-90, Rohan-78, Sneha-92, Amit-65
# • Read file and print only students with marks > 80
# • Handle FileNotFoundError with finally block

try: 
    with open("report.txt", "w") as f:
        f.write("Rahul-85\n")
        f.write("Priya-90\n")
        f.write("Rohan-78\n")
        f.write("Sneha-92\n")
        f.write("Amit-65\n") 
    with open("report.txt", "r") as f:
        print("Students with marks > 80:")
        for line in f:
            name, marks = line.strip().split("-")
            if int(marks) > 80:
                print(name, "-", marks)
except FileNotFoundError:
    print("Error: File not found!")
finally:
    print("File operation completed.")









# Q7. Create an Employee File System:
# • Create 'employees.txt' with 3 employees
# • Read the file and print
# • Append 2 more employees
# • Read updated file
# • Delete the file and verify using os.path.exists()

import json
employees = ["Rahul", "Priya", "Rohan"]
with open("employees.json", "w") as f:
    json.dump(employees, f)
with open("employees.json", "r") as f:
    data = json.load(f)
    print("Initial Employees:", data)
data.append("Sneha")
data.append("Amit")
with open("employees.json", "w") as f:
    json.dump(data, f)
with open("employees.json", "r") as f:
    updated_data = json.load(f)
    print("Updated Employees:", updated_data)