# List Comprehension

square = [x * x for x in range(1,11)]
print(square)

num = [1,2,3,4,5]
odd = [x for x in num if x % 2 != 0]
print(odd)

labels = ["Even" if x % 2 == 0 else "Odd" for x in num]
print(labels)

# Dictionary Comprehension

cube = {x : x * x * x for x in range(1,6)}
print(cube)

price = {"apple" : 100, "Banana" : 40, "Mango" : 250, "Dragon-fruit" : 100}
Expensive = {k:v for k, v in price.items() if v > 50}
print(Expensive)
Cheaper = {k:v for k, v in price.items() if v < 100}
print(Cheaper)

# Sets Comprehensions

a = [1, 2, 3, 3 ,4, 3, 5]
square = {x * x for x in a}
print(square)

# Example

num = [10, 15, 20, 25, 30]
compare = ["High" if x > 20 else "Low" for x in num]
print(compare)

words = {"Python" : 1, "CSS" : 2, "C" : 3, "PHP" : 4}
kv = {k:v for k, v in words.items()}
print(kv)

a = ["Raj", "Jay", "Neha", "Neha", "Raj"]
Unique_names = {x.upper() for x in a}
print(Unique_names)