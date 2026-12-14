SENTINEL = -1
total = 0
counter = 0
maximum = None 
minimum = None

score = float(input("Enter score:"))

while score  != SENTINEL:
    total += score # total = total + score
    counter += 1 #counter = counter + 1

    if maximum is None or score > maximum:
        maximum = score

    if minimum is None or score < minimum:
        minimum = score

    score = float(input("Enter score:"))
    if counter == 0:
        print ("No score is Entered")
else:
    average = total / counter
    print (f"Total: {total}")
    print (f"Average: {average}")
    print (f"Maximum: {maximum}")
    print (f"Minimum: {minimum}")