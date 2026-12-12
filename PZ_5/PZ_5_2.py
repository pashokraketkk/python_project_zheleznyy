#Описать функцию Swap(X, Y), меняющую содержимое переменных X и Y 2
def Swap(X, Y):
    return Y, X
A = float(input("Введите А:"))
B = float(input("Введите В:"))
C = float(input("Введите C:"))
D = float(input("Ввведите D:"))
A,B = Swap(A, B)
C,D = Swap(C, D)
B,C = Swap(B, C)
print("А=", A)
print("B=", B)
print("C=", C)
print("D=", D)