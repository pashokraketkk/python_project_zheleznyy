# Составить программу, в которой функция генерирует четырехзначное число и определяет есть ли одинаковые числа2
import random
def check():
    number = random.randint(1000, 9999)
    print(number)
    a = number // 1000
    b = number // 100 % 10
    c = number // 10 % 10
    d = number % 10
    if a == b or a == c or a == d or b == c or b == d or c == d:
        print("Есть одинаковые цифры")
    else:
        print("Все цифры разные")
check()