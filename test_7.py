space = '-'
def enter(space):
    result = space * 25
    print(result)

# 1
def say_hello():
    print('hello, world!')
say_hello()
enter(space)

# 2
def greet(name):
    print(f"Привет, {name}!")
greet('Макс')
enter(space)

# 3
def add(a, b):
    result = a + b
    return result

print(f"Сумма чисел равна {add(25, 15)}")
enter(space)

# 4
def is_positive(num):
    if num > 0:
        return True
    else:
        return False

print(f"Число 5 больше нуля? {is_positive(5)}")
enter(space)

# 5
def get_length(text):
    size = len(text)
    return size

print(f"Длина строки - {get_length('python')} символов")
enter(space)

# 6
def multiply_by_two(num):
    result = num * 2
    return result

print(f"10 * 2 = {multiply_by_two(10)}")
enter(space)

# 7
def get_first_element(lst):
    element = lst[0]
    return element

print(f"Первый элемент в списке: {get_first_element([10,20,30,40])}")
enter(space)

# 8
def check_age(age):
    if age >= 18:
        return 'взрослый'
    else:
        return 'ребенок'

print(f"Судя по возрасту ты {check_age(20)}")
enter(space)

# 9
def count_letter(word, letter):
    count = 0
    for b in word:
            if b == letter:
                 count = count + 1
    return count

print(f"Буква a в логине ambasador встречается {count_letter('ambassador', 'a')} раза")
enter(space)

# 10
nums = [30, 45, 5, 20, 100, 1, 500]
def get_min(numbers):
    min_num = nums[0]
    for num in nums:
        if num < min_num:
            min_num = num
    return min_num

print(f"Минимальное число - {get_min([[30, 45, 5, 20, 100, 1, 500]])}")
enter(space)