print("=== КАЛЬКУЛЯТОР ИМТ ===")

weight = float(input("Введите вес (кг): "))
height = float(input("Введите рост (см): "))

height_m = height / 100
bmi = weight / (height_m ** 2)

print(f"Ваш ИМТ: {bmi:.2f}")

if bmi < 18.5:
    print("Категория: Недостаточный вес")
elif bmi < 25:
    print("Категория: Нормальный вес")
else:
    print("Категория: Избыточный вес")
