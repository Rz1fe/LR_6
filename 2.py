text = input("кот сидит на ковре?")
s1, s2 = input("кот сидит на ковре").split()
new_text = text.replace(s1, s2)
print(new_text)
