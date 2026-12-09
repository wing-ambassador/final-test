space = '-'
def enter(space):
    result = space * 25
    print(result)

# 1
country = {
    'name': 'Russia',
    'capital': 'Moscow',
    'population': '144'
}

print(f"Страна: {country['name']}")
enter(space)

# 2
phone = {"brand": "Apple", "model": "iPhone 14"}
print(f"Модель: {phone['model']}")
enter(space)

# 3
user = {"name": "Иван", "age": 30}
user['city'] = 'Moscow'
print(user)
enter(space)

# 4
settings = {"theme": "dark", "lang": "ru"}
settings['theme'] = 'light'
print(settings)
enter(space)

# 5
scores = {"Дима": 5, "Анна": 4, "Олег": 5}
print(f"Оценка Анны: {scores['Анна']}")
enter(space)

# 6
prices = {"apple": 100, "banana": 50, "orange": 80}
for key, word in prices.items():
    print(f"Товар: {key}. Количество: {word}.")
enter(space)

# 7
person = {"name": "Олег", "age": 25}
print("Есть ли ключ 'age' в словаре?")
if 'age' in person:
    print('Есть')
else:
    print('Нет')
enter(space)

# 8
animal = {"type": "cat", "name": "Барсик"}
animal.pop('type')
print(animal)
enter(space)

# 9
grades = {"math": 4, "physics": 5, "history": 3}
total = 0
for num in grades.values():
    total = total + num
print(f"Сумма всех оценок: {total}")
enter(space)

# 10
fruits = {"apple": 100, "banana": 50}
def get_price(my_dict, key):
    if key in my_dict:
        return my_dict[key]
    else:
        return 'Такого ключа нет'
print(f"Цена яблока: {get_price(fruits, 'apple')}$")
enter(space)