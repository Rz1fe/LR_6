text = input("Введите текст: ")
a, b = map(int, input("Введите диапазон через пробел: ").split())
print(text[a-1:b]) 
