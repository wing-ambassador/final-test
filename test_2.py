space = '-'
def enter(space):
    result = space * 25
    print(result)

# 1
num = int(input('Введите число:'))
if num > 0:
    print('Плюс')
else:
    print('Минус')
enter(space)

# 2
age = int(input('Введите возраст:'))
if age >= 18 and age < 65:
    print('Взрослый')
else:
    print('Нет')
enter(space)

# 3
password = input('Введите пароль:')
if password == '123':
    print('Доступ')
else:
    print('Отказ')
enter(space)

# 4
num = int(input('Введите число:'))
if num % 3 == 0 and num % 5 == 0:
    print('Кратно 15')
else:
    print('Нет')
enter(space)

# 5
year = int(input('Введите год:'))
if year % 4 == 0:
    print('Год високосный')
else:
    print('Год не високосный')
enter(space)

# 6
login = input('Введите логин:').lower()
password = input('Введите пароль:').lower()
if login == 'admin' and password == '123':
    print('Вход')
else:
    print('Пользователь не найден')
enter(space)

# 7
num = int(input('Введите целое число:'))
if num % 2 == 0:
    print('Чет')
else:
    print('Нечет')
enter(space)

# 8
ball = int(input('Введите оценку:'))
if ball == 5:
    print('Отлично')
elif ball == 4:
    print('Хорошо')
else:
    print('Плохо')
enter(space)

# 9
str_1 = input('Введите первое слово:')
str_2 = input('Введите второе слово:')
if str_1 == str_2:
    print('Слова совпадают')
else:
    print('Разные слова')
enter(space)

# 10
num = int(input('Введите число:'))
if num >= 10 and num <= 20:
    print('В диапазоне')
else:
    print('Не в диапазоне')
enter(space)