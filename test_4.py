space = '-'
def enter(space):
    result = space * 25
    print(result)

# 1
for num in range(1, 7):
    print(num)
enter(space)

# 2
for num in range(6, 0, -1):
    print(num)
enter(space)

# 3
for num in range(2, 13, 2):
    print(num)
enter(space)

# 4
for num in range(10, -1, -3):
    print(num)
enter(space)

# 5
total = 0
for num in range(1, 7):
    total = total + num
print(f"Сумма чисел равна {total}")
enter(space)

# 6
total = 1
for num in range(1, 5):
    total = total * num
print(f"Произведение чисел равно {total}")
enter(space)

# 7
for num in range(1, 6):
    num = num * 3
    print(num)
enter(space)

# 8
words = ["python", "java", "c++", "go"]
for word in words:
    print(f"Язык: {word}")
enter(space)

# 9
numbers = [10, 5, 42, 8, 23]
max_num = numbers[0]
for num in numbers:
    if num > max_num:
        max_num = num
print(f"Максимальное число: {max_num}")
enter(space)

# 10
for num in range(1, 6):
    print(num)
enter(space)