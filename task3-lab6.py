
numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
target = int(input("Введите число для поиска: "))
left = 0
right = len(numbers) - 1
found = False
while left <= right:
    mid = (left + right) // 2
    if numbers[mid] == target:
        print(f'Число найдено на индексе: {mid}')
        found = True
        break
    elif numbers[mid] < target:
        left = mid + 1
    else:
        right = mid - 1
if found == False:
    print("Такого числа в списке нет")
