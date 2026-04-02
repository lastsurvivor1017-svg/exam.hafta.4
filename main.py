# # 🛒 Техническое задание: Мини-интернет-магазин

# ## 🎯 Цель проекта

# Создать простое консольное приложение (или прототип) интернет-магазина с возможностью регистрации пользователей, авторизации, добавления товаров в корзину и совершения покупок. Все данные должны сохраняться в текстовых файлах.

# ---

# ## 📂 Структура проекта

# 1. **Классы**

#    * **User**

#      * Атрибуты:

#        * `username: str` – имя пользователя
#        * `password: str` – пароль
#        * `cart: list[Product]` – корзина (список выбранных товаров)
#      * Методы:

#        * `register()` – регистрация пользователя (сохранение в `users.txt`)
#        * `login()` – вход пользователя (проверка данных в `users.txt`)
#        * `add_to_cart(product: Product)` – добавить товар в корзину
#        * `checkout()` – оформить заказ (уменьшает `stock` у товаров, очищает корзину, сохраняет историю покупок)

#    * **Product**

#      * Атрибуты:

#        * `name: str` – название товара
#        * `price: float` – цена товара
#        * `stock: int` – количество на складе
#      * Методы:

#        * `reduce_stock(amount: int)` – уменьшает количество товара на складе

#    * **Store**

#      * Атрибуты:

#        * `products: list[Product]` – список всех товаров в магазине
#      * Методы:

#        * `add_product(product: Product)` – добавить новый товар
#        * `remove_product(product: Product)` – удалить товар
#        * `find_product_by_name(name: str)` – найти товар по названию
#        * `list_products()` – вывести список всех товаров

# ---

# ## 📑 Файлы данных

# * `users.txt`

#   * хранит список пользователей в формате:

#     ```
#     username:password
#     ivan:1234
#     anna:qwerty
#     ```
# * `products.txt`

#   * хранит список товаров в формате:

#     ```
#     name,price,stock
#     iPhone,1000,5
#     Laptop,1500,2
#     Headphones,100,10
#     ```
# * `history.txt`

#   * хранит историю покупок в формате:

#     ```
#     username: [товар1, товар2, ...]
#     ivan: [iPhone, Headphones]
#     anna: [Laptop]
#     ```

# ---

# ## 🔑 Основные функции

# 1. **Регистрация пользователя**

#    * Пользователь вводит `username` и `password`
#    * Проверка, что имя ещё не занято
#    * Сохранение в `users.txt`

# 2. **Авторизация**

#    * Пользователь вводит `username` и `password`
#    * Проверка соответствия данных в `users.txt`

# 3. **Просмотр товаров**

#    * Отображение всех товаров из `products.txt` (название, цена, количество в наличии)

# 4. **Добавление товара в корзину**

#    * Пользователь выбирает товар по названию
#    * Товар добавляется в `cart` пользователя

# 5. **Оформление покупки (checkout)**

#    * Проверка, что в корзине есть товары
#    * Уменьшение количества `stock` у товаров в `products.txt`
#    * Запись покупки в `history.txt`
#    * Очистка корзины

# 6. **Просмотр истории покупок**

#    * Пользователь может открыть свою историю из `history.txt`

# ---

# ## 🛠 Требования к реализации

# * Язык: **Python 3**
# * Хранение данных: **текстовые файлы** (`users.txt`, `products.txt`, `history.txt`)
# * Взаимодействие: консольное меню
# * Минимальный набор функций (MVP):

#   1. Регистрация и вход
#   2. Просмотр товаров
#   3. Добавление в корзину
#   4. Оформление заказа

# ---


# # 🛒 Хусусиятҳои техникӣ: Мағозаи хурди онлайн

# ## 🎯 Ҳадафи лоиҳа

# Барои мағозаи онлайн барномаи оддии консолӣ (ё прототип)-ро бо бақайдгирии корбар, иҷозат, илова кардани ашё ба сабад ва харид эҷод кунед. Ҳама маълумот бояд дар файлҳои матнӣ захира карда шаванд.

# ---

# ## 📂 Сохтори лоиҳа

# 1. **Синфҳо**

# * **Истифодабаранда**

# * Атрибутҳо:

# * `номи корбар: str` – номи корбар
# * `парол: str` – парол
# * `сабат: рӯйхат[Маҳсулот]` – сабат (рӯйхати маҳсулоти интихобшуда)
# * Усулҳо:

# * `register()` – бақайдгирии корбар (захира кардан ба `users.txt`)
# * `login()` – воридшавии корбар (тасдиқи маълумот дар `users.txt`)
# * `add_to_cart(маҳсулот: Маҳсулот)` – маҳсулотро ба сабат илова кардан
# * `checkout()` – пардохт (`захира`-и маҳсулотро кам мекунад, сабадро тоза мекунад, таърихи харидро захира мекунад)

# * **Маҳсулот**

# * Атрибутҳо:

# * `номи маҳсулот: str` – номи маҳсулот
# * `price: float` – нархи маҳсулот
# * `stock: int` – миқдори захира
# * Усулҳо:

# * `reduce_stock(amount: int)` – миқдори маҳсулотро дар анбор

# * **Мағоза**

# * Хусусиятҳо:

# * `products: list[Product]` – рӯйхати ҳамаи маҳсулот дар мағоза
# * Усулҳо:

# * `add_product(product: Product)` – илова кардани маҳсулоти нав
# * `remove_product(product: Product)` – нест кардани маҳсулот
# * `find_product_by_name(nom: str)` – ёфтани маҳсулот аз рӯи ном
# * `list_products()` – рӯйхати ҳамаи маҳсулот



# ---



# class user:
#     def __init__(self, name, password):
#         self.name = name
#         self.password = password
#         self.sabat = []
    
    # def register(self):
    #     with open("users.txt", "r") as file2:
    #         data2 = file2.readlines()
    #         for i in data2:
    #             if (self.name + ":" + self.password + "\n") == i:
    #                 print("your name already use")
    #                 return
    #         with open("users.txt", "a") as file:
    #             file.write(self.name + ":" + self.password + "\n")

#     def login(self, name, password):
#         with open("users.txt", "r") as file:
#             data = file.readlines()
#             for i in data:
#                 if (name + ":" + password) == i:
#                     print("Welcome")
#                     return
#                 print("invaid name or password already exist")
    
#     def add_to_cart(self, mah):
#         self.sabat += mah.split()
#         print(self.sabat)
    

#     def checkout(self, choice, tarikh):
#         for i in range (len(self.sabat)):
#             if choice == self.sabat[i]:
#                 self.sabat.remove(choice)
#                 print(f'tarikh kharid {tarikh}')
  



# class product(user):
#     def __init__(self, name, price, stock):
#         self.name = name
#         self.price = price
#         self.stock = stock
    
#     def reduce_stock(self, amount):
#         self.stock += amount
#         print(f'mekdari stock {self.stock}')
#     def show_product(self):
#         with open("users.txt", "r") as file2:
#             data2 = file2.readlines()
#             for i in data2:
#                 if (self.name + ", " + self.price + ", " + self.stock + "\n") == i:
#                     print("your name already use")
#                     return
#             with open("users.txt", "a") as file:
#                 file.write(self.name + ", " + ", " + self.password + "\n")
    


# class shop(product):
#     def __init__(self):
#         self.products = []
    
#     def add_product(self, product):
#         self.products += product.split()
    
#     def remove_product(self, product):
#         for i in self.products:
#             if product == i:
#                 self.products.remove(i)
    
#     def find_product_by_name(self, name):
#         for i in self.products:
#             if i == name:
#                 print(i)
#                 return
#             print("not found")


#     def list_products(self):
#         print(self.products)
#     def show_list(self):
#         with open("users.txt", "r") as file2:
#             data2 = file2.readlines()
#             for i in data2:
#                 if (self.name + ", " + self.price + ", " + self.stock + "\n") == i:
#                     print("your name already use")
#                     return
#             with open("users.txt", "a") as file:
#                 file.write(self.name + ", " + ", " + self.password + "\n")
        



# while True:
#     current_user = None
#     if current_user == None:
#         n = int(input('''
# 1 ---> register
# 2 ---> login
# 3 ---> add_to_cart
# 4 --> checkout
# 5 --> show user
# ''')) 
#         tt = user(input("Enter your name -->  "), input("Enter your password -->  ")) 
#         if n == 1:
#             tt.register()
#         if n == 2:
#             tt.login(input("Enter your name ---> "), "Enter your password ---> ")
#             current_user += 1
#         if n == 3:
#             tt.add_to_cart(input("Enter your object -->  "))
#         if n == 4:
#             tt.checkout(input("Enter your choice --->  "), "Enter calander today --->  ")
#         if n == 5:
#             tt.register()
    
#     else:
#         oo = product(input("Enter your object ---> "), input("Enter its price ---> "), input("Enter stock --> "))
#         bb = shop()
#         n = int(input('''
# 1 --->  reduce_stock
# 2 --->  add_product
# 3 --->  remove_product
# 4 --->  find_product_by_name
# 5 --->  list_products
# 6 --->  show product
# 7 --->  show list
# '''))
#         if n == 1:
#             oo.reduce_stock(input("Enter its amount --> "))
#         if n == 2:
#             bb.add_product(input("Enter its product --> "))
#         if n == 3:
#             bb.remove_product(input("Enter its product --> "))
#         if n == 4:
#             bb.find_product_by_name(input("Enter your name product --> "))
#         if n == 5:
#             bb.list_products()
#         if n == 6:
#             oo.show_product()
#         if n == 7:
#             bb.show_list()
#         if n == 8:
#             current_user = None





# ## 📑 Файлҳои маълумот

# * `users.txt`

# * рӯйхати корбаронро дар формати зерин нигоҳ медорад:

# ```
# номи корбар:парол
# ivan:1234
# anna:qwerty
# ```
# * `products.txt`

# * рӯйхати маҳсулотро дар формати зерин нигоҳ медорад:

# ```
# ном, нарх, анбор
# iPhone,1000,5
# Ноутбук, 1500, 2
# Гӯшмонакҳо, 100, 10
# ```
# * `history.txt`

# * Таърихи харидро дар формати зерин нигоҳ медорад:

# ```
# номи корбар: [product1, product2, ...]
# ivan: [iPhone, Гӯшмонакҳо]
# anna: [Ноутбук]
# ```



















# ---

# ## 🔑 Хусусиятҳои асосӣ

# 1. **Бақайдгирии корбар**

# * Корбар `номи корбар` ва `парол`-ро ворид мекунад
# * Санҷиш мекунад, ки номи корбарӣ аллакай истифода нашудааст
# * Дар `users.txt` захира мекунад


# with open("users.txt", "r") as file2:
#     n = input("Enter your name -->  ")
#     m = input("Enter your password -->  ")
#     data2 = file2.readlines()
#     for i in data2:
#         if (n + ":" + m + "\n") == i:
#             print("your name already use")
#             break
#         with open("users.txt", "a") as file:
#             file.write(n + ":" + m + "\n")







# 2. **Иҷозат**

# * Корбар `номи корбар` ва `парол`-ро ворид мекунад
# * Санҷиш мекунад, ки маълумот дар `users.txt` мувофиқат мекунад

# with open("users.txt", "r") as file2:
#     n = input("Enter your name -->  ")
#     m = input("Enter your password -->  ")
#     data2 = file2.readlines()
#     for i in data2:
#         if (n + ":" + m + "\n") == i:
#             print("Same")
#             break
#         print("diffrent")













# 3. **Дидани маҳсулот**

# * Ҳамаи маҳсулотро аз `products.txt` нишон медиҳад (ном, нарх, миқдор дар анбор)

# with open("product.txt", "r") as file:
#     data2 = file.read().split(":")
#     print(data2[0])
#     print(data2[1])
#     print(data2[2])








# 4. **Илова кардани маҳсулот ба сабад**

# * Корбар маҳсулотро аз рӯи ном интихоб мекунад
# * Маҳсулот ба сабади корбар илова карда мешавад


# from random import *

# user = choice(["banana", "patato"])

# print(user)










# 5. **Хизматрасонӣ**

# * Санҷед ки ароба маҳсулот дорад
# * Миқдори захираи маҳсулотро дар `products.txt` кам кунед
# * Харидро дар `history.txt` сабт кунед
# * Аробаро тоза кунед


# with open("product.txt", "r") as file:
#     data = file.readlines()
#     print(len(data))

# with open("history.txt", "w") as file2:
#     file2.write(str(data))

# with open("product.txt", "w") as file3:
#     file3.write(" ")






# 6. **Таърихи харидро бинед**

# * Истифодабаранда метавонад таърихи худро аз `history.txt` кушояд



# with open("history2.txt", "r") as file:
#     data = file.readline()
#     print(data)







# ---

# ## 🛠 Талаботи татбиқ

# * Забон: **Python 3**
# * Нигоҳдории маълумот: **файлҳои матнӣ** (`users.txt`, `products.txt`, `history.txt`)
# * Муносибат: менюи консол
# * Маҳсулоти ҳадди ақали қобили қабул (MVP):

# 1. Бақайдгирӣ ва воридшавӣ
# 2. Маҳсулотро бинед
# 3. Ба ароба илова кунед
# 4. Пардохт кунед

# ---
# # 🛒 Xususijathoi texnikī: Maƣozai xurdi onlajn