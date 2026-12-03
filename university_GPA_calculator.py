name = input("enter your name")
grades= []
units= []

for i in range(7):
    grade= float(input(f"enter grade{i+1}:"))
    uint= int(input(f"enter uint{i+1}: "))
    grades.append(grade)
    units.append(uint)
total = 0
total_units=0

for i in range(7):
    total+=grades[i]*units[i]
    total_units+=units[i]

average = total/total_units

print("name", name)
print("Grades", grades)
print("average", average)
print("uints", units)