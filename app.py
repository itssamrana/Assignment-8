#Question No 1

foods = ["Burger", "Pizza", "Fries", "Broast", "Sandwich"] 
print(foods[0])
# Negative Indexing
print(foods[-1])
foods[2] = "pasta"
foods.append("zinger")
foods.insert("1,shawarma") 
foods.remove("pizza")
foods.pop(-1)
print(len(foods))
print(foods[0:3])
print(foods[-3:-1])
foods.revrse()
foods.sort()
print(foods)
print(foods)

#Queation No 2

students = ["Ali", "Sara", "Ahmed", "Zoha Khan", "Hira"] 
students=["ali","sara","ahmed"]
#Negative Indexing
students.insert(students[1])
students.append("fatima")
students.remove("sara")
students.pop(-3)
print(students)
print[1:4]
students.reverse
print(students)

#Question No 3

prices = [45000, 120000, 30000, 85000, 60000]
prices = [45000,120000]
prices.sort()
print("highest price:",prices[-1])
print("assending order",prices)
prices.sort(reverse = True)
print("dessending order",prices)
prices.append(60000)
prices.remove(45000)
prices.pop(-1)
print(prices[1:4])
print(prices[-3:-1])
print = (len(prices))
print("prices")

#Question No 4

players = ["Babar", "Rizwan", "Shaheen", "Naseem", "Shadab"]
print("captain name",players[0])
print(players[-1])
#Negative Indexing
players.insert(-1,"imad")
players.append("fakhar zaman")
players.insert(2,"haris")
players.remove("nassem")
print(players[1:5])
print(players[-4:-1])
print("players")

#Question No 5

cart = ["Shoes", "Watch", "Bag", "Laptop", "Bottle"]
print(cart[0])
print(cart[-1])
cart.insert(-1,"headphones") 
cart.append("keyboard")
cart.insert(1,"mouse")
cart.remove("bag")
cart.pop(-1)
print(len(cart))
print(cart[2:4])
cart.reverse()
print("cart")

#Question No 6

salaries = [25000, 40000, 70000, 55000, 90000]
salaries.sort()
print("highest salary:",salaries[-1])
print("lowest salary:",salaries[0])
salaries.sort(reverse =True)
salaries.append(36000)
salaries.remove(40000)
print("second higest :",salaries[1])
print("first 3 salaries:",salaries[0:3])
print("total salaries count:",len(salaries))
print("final salary list:",salaries)

#QUESTION 7

print("MOVIE COLLECTION SYSTEM")
movies=["Avatar", "Inception", "Joker", "Titanic", "Interstellar"]
print("first movie:",movies[0])
print("last movie:",movies[-1])
movies.insert(2,"batman")
movies.append("conjuring")
movies[3]="the anabella doll"
movies.remove("Titanic")
movies.pop(-1)
print("first 4 movies:",movies[0:5])
movies.reverse()
print("updated movie collection:",movies)

#QUESTION 8

print("EXAM MARKS ANALYSIS")
marks = [78, 45, 90, 66, 82]
print("highest marks:",max(marks))
print("lowest marks:",min(marks))
marks.sort()
marks.sort(reverse=True)
marks.append(50)
marks.remove(45)
print("top 3 marks:",marks[0:3])
print("last 2 marks:",marks[-2:])
print("total marks:",len(marks))
print("final marks list:",marks)

#QUESTION 9

print("WEBSITE VISITORS RECORD")
visitors = ["Ali", "Sara", "Ahmed", "Zoha Khan", "Hira"]
print("first visitor:",visitors[0])
print("last visitor:",visitors[-1])
visitors.append("Hiba")
visitors.insert(2,"Wania")
visitors.remove("Ahmed")
visitors.pop(-1)
print("first 3 visitors:",visitors[0:3])
print("last 3 visitors:",visitors[-3:])
visitors.reverse()
print("total visitors:",visitors)

#QUESTION 10

print("PROGRAMMING LANGUAGE SYSTEM")
languages = ["Python", "JavaScript", "Java", "C++", "PHP"]
print("first language:",languages[0])
print("last languages:",languages[-1])
languages[4]="TypeScript"
languages.append("Go")
languages.insert(2,"Rust")
languages.remove("Java")
print("first 4 languages:",languages[0:4])
print("last 2 languages:",languages[-2:])
languages.sort()
languages.reverse()
print("updates languages list:",languages)
