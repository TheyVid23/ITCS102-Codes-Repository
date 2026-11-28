fruit_basket = []

fruit_basket = ["apple", "grapes", "pineapple", "period cramps", "mangoo", "jho"]
print (fruit_basket)

#list functions
fruit_basket.append("moon rabbit")
fruit_basket.append("wind archer")
fruit_basket.append("pure vanilla")
fruit_basket.append("golden cheese")
fruit_basket.append("dark cacao")
print(fruit_basket)
fruit_basket.insert(1, "longgan")
print(fruit_basket)

#removal or deletion of items within a list
fruit_basket.pop(0)
print(fruit_basket)
fruit_basket.remove("grapes")
print(fruit_basket)

#list slicing
print(fruit_basket[6])
print(fruit_basket[0])
print(fruit_basket[-1])
print(fruit_basket[0 : 5])
