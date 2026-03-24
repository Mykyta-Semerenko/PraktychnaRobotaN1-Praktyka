from list_functions import first_five_max


A = int(input("Скілки цифр: "))
numbers = []
for i in range(A):
    numbers.append(int(input()))

result = first_five_max(numbers)

print("Перші 5 максимальних елементів:", result)
