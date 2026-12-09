space = '-'
def enter(space):
    result = space * 25
    print(result)

# 1
num = 1
while num <= 4:
    print(num)
    num = num + 1
enter(space)

# 2
num = 10
while num >= 5:
    print(num)
    num = num - 1
enter(space)

# 3
num = 1
while num <= 5:
    if num == 3:
        num = num + 1
        continue
    print(num)
    num = num + 1
enter(space)

# 4
n = int(input('Введите число:'))
num = 1
total = 0
while num <= n:
    total = total + num
    num = num + 1
print(f"Сумма от 1 до {n} равна {total}")
enter(space)

# 5
while True:
    password = input('Введите пароль:')
    if password == 'python':
        print(f"Успешный вход!")
        break
    else:
        print('Неверный пароль. Попробуйте еще раз.')
enter(space)

# 6
num = 10
while num >= 5:
    print(num)
    num = num - 5
enter(space)

# 7
num = 1
while num <= 10:
    print(num)
    num = num + 3
enter(space)

# 8
num = 1
while num <= 3:
    print(num * num)
    num = num + 1
enter(space)

# 9
num = 5
while num >= 1:
    print(num)
    num = num - 2
enter(space)

# 10
total = 0
while True:
    num = int(input('Введите целое число:'))
    total = total + num
    if num == 0:
        break
print(f"Сумма всех чисел равна {total}")
enter(space)