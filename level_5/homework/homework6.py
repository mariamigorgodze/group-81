# შექმენით ერთი ცვლადი სადაც შეინახავთ თქვენთვის სასურველ პაროლს, მომხმარებლის დავალებაა რომ 
# მოცემული პაროლი გამოიცნოს, მომხმარებელს მოსთხოვეთ პაროლის ხელახლა შემოტანა იქამდე სანამ ის არ 
# გამოიცნობს მას, მინიშნება გამოიყენეთ (while loop)
 
correct_password = "1234"
user_password = input("Password: ")
while user_password != correct_password:
    user_password = input("Wrong! try again: ")

print("Access Granted")
