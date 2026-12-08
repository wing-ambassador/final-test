space = '-'
def enter(space):
    result = space * 25
    print(result)

# 1
for num in range(1, 6):
    print(num)
enter(space)

# 2
for num in range(5, 0, -1):
    print(num)
enter(space)

# 3
total = 0
for nums in range(1, 11):
    total = total + nums
print(f"Сумма всех чисел равна {total}")
enter(space)

# 4
for nums in range(2, 11):
    if nums % 2 == 0:
        print(nums)
enter(space)

# 5
num = 1
while num <= 3:
    print(num)
    num = num + 1
enter(space)

# 6
num = 3
while num >= 1:
    print(num)
    num = num - 1
enter(space)

# 7
num = 1
total = 0
while num <= 4:
    total = total + num
    num = num + 1
print(f"Сумма чисел равна {total}")
enter(space)

# 8
num = 10
while num >= 5:
    print(num)
    num = num - 1
enter(space)

# 9
while True:
    password = input('Введите пароль:')
    if password == '123':
        print('Добро пожаловать!')
        break
    else:
        print('Неверный пароль! Попробобуйте еще раз!')
enter(space)

# 10
total = 0
for nums in range(1, 11):
    if nums % 2 == 0:
        total = total + nums
print(total)
enter(space)