# Iterator vs Iterable

cars = ["BMW", "Audi", "KIA", "Neno", "Tesla"] # Iterable

it = iter(cars) # Iterator

print(next(it)) 
print(next(it))
print(next(it)) 
print(next(it))
print(next(it))
# print(next(it)) -> Raised StopIteration Error
