# მომხმარებელს შემოატნინეთ რაიმე რიცხვი, შეამოწმეთ თუ რიცხვის % 2 ნაშთი უდრის 0 - ს
#  გამოიტანეთ რომ 'The number is even' სხვა შემთხვევაში კი 'The number is odd'

user_number = int(input("Number: "))

if user_number % 2 == 0:
  print("Number is even")
else:
  print("Number is odd")
