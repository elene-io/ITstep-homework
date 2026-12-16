# 1. მოცემულია ტექსტი:
sentence = "Python is an interesting programming language"

# შეასრულეთ შემდეგი მოქმედებები:
# 1. დაბეჭდეთ სტრინგის სრული სიგრძე.
print(len(sentence))
# 2. დაბეჭდეთ პირველი 10 სიმბოლო.
print(sentence[:10])
# 3. დაბეჭდეთ ბოლო 10 სიმბოლო.
print(sentence[-10:])
# 4. შეცვალეთ interesting სიტყვით powerful.
sentence = sentence.replace("interesting", "powerful")
print(sentence)
# 5. დაბეჭდეთ მიღებული ტექსტი მთლიანად დიდი ასოებით.
print(sentence.upper())
# 6. დაბეჭდეთ მიღებული ტექსტი მთლიანად პატარა ასოებით.
print(sentence.lower())

# 2. შექმენით შემდეგი ცვლადები(შემოაყვანინეთ მომხმარებელს):
name = input("Name: ")
surname = input("Surname: ")
age = int(input("Age: "))
city = input("City: ")
favorite_language = input("Favorite programming language: ")
hobby = input("Hobby: ")

# თქვენი ცვლადების გამოყენებით დაბეჭდეთ ქვემოთ მოცემული ფორმატის მსგავსი ტექსტი:
# ========== MY PROFILE ==========

# Name: Giorgi Beridze
# Age: 22
# City: Tbilisi
# Favorite programming language: Python
# Hobby: Reading books

# ================================

print("=" * 10 + " MY PROFILE " + "=" * 10, end="\n\n")
print(f"Name: {name} {surname}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Favorite programming language: {favorite_language}")
print(f"Hobby: {hobby}", end="\n\n")
print("=" * 32)