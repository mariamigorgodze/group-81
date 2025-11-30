# მომხმარებელს შემოატანინეთ თავისი სახელი, თქვენი დავალებაა რომ შეამოწმოთ თუ რამდენი ხმოვანია მასში,
# შეგიძლიათ მოიძიოთ ინფორმაცია, მინიშნება გამოიყენეთ (if statement, for loop, variables)

vowels = "aeiou"
sum = 0
word = input("Word: ")
for letter in word:
    if letter in vowels:
        sum += 1

print("number of vowels in a word: ", sum)


