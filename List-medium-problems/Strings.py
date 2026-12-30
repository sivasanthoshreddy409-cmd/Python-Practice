text = "Python 123 is Easy"
vowels = 0
consonents = 0
digits = 0
spaces = 0

for i in text:
    if i.isalpha():
        if i in 'aeiou':
            vowels += 1
        else:
            consonents += 1
    elif i.isdigit():
        digits += 1
    elif i == " ":
        spaces += 1

print("Vowels : ",vowels)
print("Consonents: ",consonents)
print("Digits: ",digits)
print("spaces: ",spaces)