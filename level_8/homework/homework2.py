# მომხმარებელს შემოატანინეთ რაიმე რიცხვი და სახელი, შექმენით სახელების მასივი, თქვენი დავალებაა,
# რომ მოცემულ index - ზე ჩასვათ ის მნიშვნელობა რასაც მომხმარებელი ტექსტის სახით შემოიტანს, მაგალითად
#index ---> 2
#text ---> Nino
#names = [example_name, example_name_2, example_name_3, example_name_4] ----> [example_name, example_name_2, Nino, example_name_3]

names_array = ['Mariami', 'Ana', 'Nika', 'Luka', 'nino', 'saba']
index = int(input("Please enter any index: "))
name = input("Please enter any name: ")
names_array.insert(index, name)

print(names_array)