#კომენტარების სახით ახსენით თუ რა არის logical operator - ები მოიყვანეთ მაგალითებიც, შემდეგ კი გადახედეთ ქვემოთ მოცემულ კოდს და ახსენით თუ რას გამოიტანს ის

print(True and True or False or True and True and False)  # შეცდომა მაქვს. ტერმინალში True გამოიტანა 

# 1. rue and True = true, 
# 2. True and True or False = true,
#  3. True and True or False or True = true,
#  4. rue and True or False or True and True = true, 
# 5. True and True or False or True and True and False = false,

# ლოგიკური ოპერტორი ნიშნავს კოდის დამტკიცებას მაგალითად:
print(5 > 3)


