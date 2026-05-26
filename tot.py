# num = int(input("Введите четное или нечетное число:"))
# if num%2:
#     print("Число нечетное")
# else:
#     print("Число четное")

# rost = int(input("Введите свой рост:"))
# if rost > 120:
#     print("Добро пожаловать!")
# else:
#     print("Извините, вы слишком малы")

# n = int(input("Введите число:"))

# if n>0:
#     print("Положительное")
# elif n<0:
#     print("Отрицательное")
# else:
#     print("Это ноль")

# password = 'secret123'
# userpassword = input("Введите пароль:")

# if userpassword == password:
#     print("Доступ разрешен")
# else:
#     print("Неверный пароль")

# sale =0.1
# prise = int(input("Введите сумму покупки:"))
# if prise>1000:
#     print(prise-(prise*sale))
# else:
#     print(prise)

# year = int(input("Введите год:"))
# if year % 400 == 0:
#     print("Год високосный")
# elif year % 100 == 0:
#     print("Год не високосный")
# elif year % 4 == 0:
#      print("Год високосный")
# else:
#     print("Год не високосный")

# a = int(input("Введиите a:"))
# b = int(input("Введите b:"))
# c = int(input("Введите c:"))

# if a+b>c and a+c>b and b+c>a:
#     if a==b==c:
#         print("Треугольник существует. Равносторонний")
#     elif a==b or a==c or b==c:
#         print("Треугольник существует. Равнобедренный")
#     else:
#         print("Треугольник существует. Разносторонний")
# else:
#     print("Треугольника не существует")


x = int(input("Введите x:"))
y = int(input("Введите y:"))

if x == 0 and y == 0:
    print("Точка находится в начале координат")
elif x == 0:
    print("Точка находится на оси Y")
elif y == 0:
    print("Точка находится на оси X")
elif x > 0 and y > 0:
    print("Точка в 1 четверти")
elif x < 0 and y > 0:
    print("Точка во 2 четверти")
elif x < 0 and y < 0:
    print("Точка в 3 четверти")
elif x > 0 and y < 0:
    print("Точка в 4 четверти")
