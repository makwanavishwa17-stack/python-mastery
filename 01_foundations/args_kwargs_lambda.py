# *args

def add_all(*args):
    total = 0
    for n in args:
        total += n
    return total
print(add_all(10,20,30))
print(add_all(20,30,40,50,60))

# **kwargs

def program(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}:{value}")
program(name="Vishwa",course="B.sc.IT",role="Python Dev",city="Rajkot")

# lambda

# Normal Function
def square(x):
    return x * x
print(square(7))

# Same thing with lambda
lambda_square = lambda x: x * x
print(lambda_square(5))

# With Two inputs
add = lambda a, b : a + b
print(add(10,10))

# Practice Examples

# *args
def multiply_all(*args):
    total = 1
    for i in args:
        total *= i
    return total
print(multiply_all(1,2,3,4,5))
print(multiply_all(2,1,5))

# **kwargs
def student_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}:{value}")
student_info(name="Vishwa",course="B.sc.IT",Semester="4")

# lambda

even = lambda n : "Even" if n % 2 == 0 else "odd"
print(even(21))

# map()

numbers = [1,2,3,4,5,6]

double_number = list(map(lambda x: x * 2, numbers))
print(double_number)

# filter()

no = [1,2,3,4,5,6,7,8]

Even = list(filter(lambda x: x % 2 == 0, no))
print(Even)

# map() practice code

nums = [2,4,6,8]

double = list(map(lambda x: x * x,nums))
print(double)

# filter() practice code

marks = [35,78,22,90,45,18]

passing_marks = list(filter(lambda x: x >= 40,marks))
print(passing_marks)