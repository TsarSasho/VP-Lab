a = int(input("Въведи първо число: "))
b = int(input("Въведи второ число: "))

sum = a + b
razlika = a - b
umnojenie = a * b

print("Сума:", sum)
print("Разлика:", razlika)
print("Произведение:", umnojenie)

if a > b:
    print("Първото число е по-голямо.")
elif a < b:
    print("Второто число е по-голямо.")
else:
    print("Двете числа са равни.")
