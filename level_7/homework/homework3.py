# გადახედეთ მოცემულ კოდს კარგად გაიაზრეთ ის, ასევე თითოეული დეტალი ახსენით კომენტარების სახით
real_password = 'Nino1234!' # ცვლადში ინახება რეალური პაროლი
attemps = 3    # მცდელობათა რაოდენობა

user_attempts = 0    # საიდან იწყება მცდელობათა ათვლა

while attemps > user_attempts:   # ხოლო თუ ცდა მეტა მის მიერ შეყვნილ მცდელობაზე 
    remaining = attemps - user_attempts  #დარჩენილი ცდა = ზოგად ცდას - შეყვანილი ცდები 
    user_input = input(f'Guess the password again You have {remaining}, Attemp(s) left To Guess the password: ')
 # მომხმარებელს ვეუბნებით რამდენი მცდელობა დარჩა 
    user_attempts += 1  # 

    if user_input == real_password: # თუ შემოტანილი პაროლი უდრის რეალურ პაროლს მაშინ 
        print('Congrats you have guessed the correct password!') # დაიბეჭდება ეს 
        break
    else:
        print('Wrong please try again later!') # სხვა შემთხვევაში კი ეს ფრაზზა 
else:
    print('You have reached the maximum number of attempts')  
 #თუ ვერცეთჯერ ვერ გამოიცნობს მომხმარებელი  შეყვანილ პაროლს მაშინ დაიბეჭდება ეს ფრაზა