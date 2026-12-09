text = input("Введите текст: ")
word = input("Введите слово для поиска: ")

count = text.count(word)              
first_index = text.find(word)         
no_word = text.replace(word, "")     

print(f"Количество слов: {count}")
print(f"Индекс первого вхождения: {first_index}")
print(no_word)
