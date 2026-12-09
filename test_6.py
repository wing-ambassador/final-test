space = '-'
def enter(space):
    result = space * 25
    print(result)

# 1
tasks = []
tasks.append('python')
tasks.append('dota 2')
tasks.append('coffee')
print(f"Задачи на завтра: {tasks}")
enter(space)

# 2
nums = [15, 3, 22, 8, 3, 10]
nums.remove(3)
nums.sort()
print(f"Отсортированный список: {nums}")
enter(space)

# 3
students = ["Анна", "Иван", "Ольга"]
students.pop(0)
print(f"Список зарегестрированных: {students}")
enter(space)

# 4
nums = [1,2,3,4,5,6,7]
print(nums[3:6])
print(nums[::-1])
enter(space)

# 5
nums = [5,2,8,1,9]
nums.sort()
print(nums)
enter(space)

# 6
fruits = ["яблоко", "банан"]
fruits.append('груша')
print(fruits)
enter(space)

# 7
nums = [10,20,30,40,50]
print(nums[:2])
print(nums[3:])
enter(space)

# 8
nums = [1,2,3,4,5]
print(nums[:3])
enter(space)

# 9
nums = [1,2,3]
print(f"Длина списка: {len(nums)} символов")
enter(space)

# 10
nums = [1,2,3]
print(nums[::-1])
enter(space)