print("Find your Average here ")
name = input("Name Student: ")
def get_grade(text):
    while True:
        grade =float(input(text))
        if grade <0 or grade >100:
            print ("Error Degree must be between 0 and 100 , try again")
        else:
            return grade

grade1 = get_grade("first Degree :")
grade2 = get_grade("second Degree :")

average = (grade1 + grade2) / 2
print(f"{name}Your Average is : {average}")

if average >= 90:
    print("Exellant!")
elif average >=80:
    print("very Good")
elif average >= 70:
    print("Good")
elif average >=50:
    print("pass")

else:
    print("faile")

print("____________________________________________________________________-")

