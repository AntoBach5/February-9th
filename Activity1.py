string = input("Enter a sentence of your own: ")
char = input("Enter a character of your own: ")

i = 0
count = 0

while (i < len(string)):
    if (string [i]) == char:
        count = count + 1
    i = i + 1

print("The total number of times", char,"has ocured = ", count)