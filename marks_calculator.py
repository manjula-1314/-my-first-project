
name = input("Enter student name: ")

m1 = int(input("Enter Maths marks: "))
m2 = int(input("Enter Physics marks: "))
m3 = int(input("Enter Chemistry marks: "))
m4 = int(input("Enter Computer Science marks: "))
m5 = int(input("Enter English marks: "))

total = m1 + m2 + m3 + m4 + m5
average = total / 5

print("\n--- MARKS REPORT ---")
print("Student Name:", name)
print("Total Marks:", total)
print("Average:", average)

if m1 >= 35 and m2 >= 35 and m3 >= 35 and m4 >= 35 and m5 >= 35:
    print("Result: PASS")
else:
    print("Result: FAIL")
