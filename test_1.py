space = '-'
def enter(space):
    result = space * 25
    print(result)

# 1
name = 'wing-ambassador'
age = 25
city = 'Moscow'

print(f"Логин: {name}")
print(f"Возраст: {age}")
print(f"Локация: {city}")
enter(space)

# 2
price = float(input('Введите цену товара:'))
count = int(input('Введите количество товара:'))
cost = price * count

print(f"Итого: {cost:.2f}$")
enter(space)

# 3
word = input('Введите слово:').upper()
size = len(word)

print(f"Длина слова: {size} букв")
enter(space)

# 4
a = 5
b = 10
a, b = b, a
print(f"a = {a} | b = {b}")
enter(space)

# 5
radius = float(input('Введите радиус круга:'))
square = round(3.14 * radius * radius, 1)

print(f"Площадь круга равна {square}")
enter(space)

# 6
num = 666
print(f"Значение переменной - {type(num)}")
enter(space)

# 7
num = int(input('Введите целое число:'))
summ = num * num

print(f"Квадрат числа {num} равен {summ}")
enter(space)

# 8
num_1 = int(input('Введите первое число:'))
num_2 = int(input('Введите второе число:'))
summ = (num_1 + num_2) / 2

print(f"Ср. арифм. = {summ:.1f}")
enter(space)

# 9
name = input('Введите имя:')
surname = input('Введите фамилию:')

print(f"Уважаемый {surname} {name}! Добро пожаловать!")
enter(space)

# 10
num = int(input('Введите целое число:'))
summ = num % 3

print(f"Остаток деления числа {num} на число 3 равен {summ}")
enter(space)