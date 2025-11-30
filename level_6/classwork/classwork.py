# შექმენით ერთი ცვლადი სადაც შეინახავთ ამინდს, გააკეთეთ შემოწმება თუ ამინდი არის მზიანი მაშინ 
# გამოიტანეთ ტექსტი 'Wear a Hat' თუ ამინდი არის წვიმიანი მაშინ გამოიტანეთ ტექსტი, 'Wear boots'თუ 
# ამინდი არის ღრუბლიანი მაშინ გამოიტანეთ ტექსტი 'wear a jacket' სხვა შემთხვევაში კი 'Wear a T-shirt

weather=input('please enter the weather: ')
if weather=='sunny':
    print('Wear a Hat')
while weather=='rainy':
    print('Wear boots')
while weather=='cloudy':
    print( 'wear a jacket')
else:
    print('Wear a T-shirt')

print(weather)

