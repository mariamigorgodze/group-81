# მომხმარებელს შემოატანინეთ password - ი, სულ ექნება 3 მცდელობა, თქვენი დავალებაა რომ გამოიყენოთ
# while loop - ი და იქმადე მოსთხოვოთ მომხმარებელს პაროლის შემოტანა სანამ ის არ გამოიცნობს მას ასევე 
# დაიმახსოვრეთ მდელობების რაოდენობაც, თუ მცდელობების რაოდენობა == 3 მაშინ გამოიტანეთ
# message - You have reached the maximum number of attempts

real_password = 'Nino1234!'
attemps = 3

user_attempts = 0

while attemps > user_attempts: 
    remaining = attemps - user_attempts
    user_input = input(f'Guess the password again You have {remaining}, Attemp(s) left To Guess the password: ')
    user_attempts += 1

    if user_input == real_password:
        print('Congrats you have guessed the correct password!')
        break
    else:
        print('Wrong please try again later!')
else:
    print('You have reached the maximum number of attempts')