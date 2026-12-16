n = int(input("Введите размер списка N: "))
a = [0] * n
print("Введите элементы списка:")
for i in range(n):
    a[i] = int(input())

k = 0
for i in range(n - 1):
    if a[i] > a[i + 1] and (i == 0 or a[i - 1] <= a[i]):
        k = k + 1

print("Количество участков убывания:", k)