# # მომხმარებელს შემოატანინეთ ორი მთელი რიცხვი, თქვენი დავალებაა რომ შეამოწმოთ თუ ორივე რიცხვი % 2
#  მიღებული ნაშთი უდრის 0 - ს ანუ თუ რიცხვი ლუწია მაშინ გამოიტანეთ ამ ორი რიცხვის ჯამი, 
# სხვა შემთხვევაში კი დაბეჭდეთ რომ 'The given numbers are not even so they will not be summed', 
# (შეგიძლიათ მოიძიოთ ინფორაციაც)

a = int(input("Number: "))
b= int(input("Number: "))
 
if a % 2 == 0 and b % 2 == 0:
    print('the sum is: ', a+b)
else:
    print('The given numbers are not even so they will not be summed' )

