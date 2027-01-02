# Generators

def pizza_machine():
    yield "Pizza 1"
    yield "Pizza 2"
    yield "Pizza 3"

Pizza = pizza_machine()

print(next(Pizza))
print(next(Pizza))

# another ex

def count(n):
    i = 1
    while i <= n:
        yield i
        i += 1

for num in count(5):
    print(num)

# Cause generator is exhausted

def simple_gen():
    yield 1
    yield 2
    yield 3
    yield 4

Generator = simple_gen()
print(list(Generator))

Generator = simple_gen()
print(list(Generator)) 

print(list(Generator)) # Empty Generator List

Generator = simple_gen()
print(next(Generator))
print(next(Generator))
print(next(Generator))
print(next(Generator))

# list v/s generator

# list Ex
nums_list = [x for x in range(5)]
print(nums_list)


# Generator Ex

Gen_List = (x for x in range(1,6))
print(next(Gen_List))
print(next(Gen_List))
print(next(Gen_List))
print(next(Gen_List))
print(next(Gen_List))
print(" ")

# Generator with for loop

def gen(v):
    for i in range(1, v + 1):
        if i % 2 == 0:
            yield i

for num in gen(10):
    print(num)
    
print(" ")

# Genrator odd number

def odd_num(limit):
    for i in range(1, limit + 1):
        if i % 2 != 0:
            yield i

for num in odd_num(10):
    print(num)
print("")

# CountDown Genrator

def countdown(start):
    while start > 0:
        yield start
        start -= 1
    yield "Go"
    yield "Happy New Year!"
for num in countdown(5):
    print(num)
