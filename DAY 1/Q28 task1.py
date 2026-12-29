mark1 = float(input("Enter marks for paper 1: "))
mark2 = float(input("Enter marks for paper 2: "))
mark3 = float(input("Enter marks for paper 3: "))
gender = input("Enter gender(m/f): ").strip()

total = mark1 + mark2 + mark3
percentage = (total / 300) * 100

print("Total marks:", total)
print("Percentage:", percentage, "%")

if percentage >= 65 and gender == "m":
    print("Eligible")
else:
    print("Not eligible")