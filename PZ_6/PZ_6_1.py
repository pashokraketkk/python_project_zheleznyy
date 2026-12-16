a = [0] * 10
print("Введите 10 целых чисел:")
for i in range(10):
    a[i] = int(input())

print("Чётные числа:")
for i in range(10):
    if a[i] % 2 == 0:
        print(a[i])

print("Нечётные числа:")
for i in range(9, -1, -1):
    if a[i] % 2 != 0:
        print(a[i])