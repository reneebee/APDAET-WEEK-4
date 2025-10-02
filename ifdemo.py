

subj1grade = int(input("Enter grade for subject1: "))
subj2grade = int(input("Enter grade for subject2: "))
subj3grade = int(input("Enter grade for subject3: "))
subj4grade = int(input("Enter grade for subject4: "))
subj5grade = int(input("Enter grade for subject5: "))

average = (subj1grade + subj2grade + subj3grade + subj4grade) / 5

print("The average grade is: {average} ")
if average >= 90:
    print("You're excellent!")

elif average >= 70:
    print("You Passed!")
    print("Congratulations!")

else:
    print ("You failed")