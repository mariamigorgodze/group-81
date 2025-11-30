# მომხმარებელს შემოატანინეთ რაიმე რიცხვი და გაიგეთ გადმოცემული რიცხვის ფაქტორიალი,
#  გადახედეთ ინფორმაციას რიცხვის ფაქტორიალის შესახებ
# https://en.wikipedia.org/wiki/Factorial

number = int(input("Number: "))
sum = 1
for num in range(1, number + 1):
    sum *= num

print(sum)

 


