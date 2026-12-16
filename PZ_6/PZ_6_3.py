#Дано множество A из N точек на плоскости и точка B (точки заданы своими координатами x, y). Найти точку из множества A, наиболее близкую к точке B.
n = int(input("Введите количество точек N: "))
x = [0] * n
y = [0] * n

for i in range(n):
    print("Точка", i + 1)
    x[i] = float(input("x = "))
    y[i] = float(input("y = "))

print("Точка B")
bx = float(input("x = "))
by = float(input("y = "))

m = ((bx - x[0]) ** 2 + (by - y[0]) ** 2) ** 0.5
k = 0

for i in range(1, n):
    r = ((bx - x[i]) ** 2 + (by - y[i]) ** 2) ** 0.5
    if r < m:
        m = r
        k = i

print("Ближайшая точка:", x[k], y[k])
print("Расстояние:", m)