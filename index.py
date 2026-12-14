
# Calculation for the force
# Work_done = float(input("Enter the work done: "))
# Distance = float(input("Enter the distance: "))
# Force = Work_done / Distance
# print("The force is:", Force, "Newtons")

SENTINEL = -1

total = 0
counter = 0
maximum = None
minimum = None

Score = float(input("Enter Score: "))

while Score != SENTINEL:
    total += Score
    counter += 1

    if maximum is None or Score > maximum:
        maximum = Score

    if minimum is None or Score < minimum:
        minimum = Score

    Score = float(input("Enter Score: "))

# This section must be outside the while loop
if counter == 0:
    print("No Score is Entered")

else:
    average = total / counter

    print(f"Total: {total}")
    print(f"Average: {average}")
    print(f"Maximum: {maximum}")
    print(f"Minimum: {minimum}")
