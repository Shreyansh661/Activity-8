# check weather number entere in positive
num = int(input("PLease enter a number: "))
if num > 0:
    print(f"{num} is a positive number")
elif num <0:
    print(f"{num}is a negitive number")
else:
    print("You have entered zero")