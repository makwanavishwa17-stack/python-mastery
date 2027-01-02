# Decorator

def decorator(func):
    def wrapper():
        print("-------------Before function runs-------------")
        func()
        print("-------------After function runs--------------")
    return wrapper

@decorator
def display():
    print("This is a gift which is wrapped in decorators")

display()

# Practice code

def start_end_decrator(func):
    def wrapper():
        print("Task started...")
        func()
        print("Tasl finished!")
    return wrapper

@start_end_decrator
def study_python():
    name = "Vishwa"
    print(f"{name} is studing python on off day")

study_python()

# decorators with *args and **kwargs

def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Task starts..")
        result = func(*args, **kwargs)
        print("Task finished!")
        return result
    return wrapper
@my_decorator
def add(a, b, c):
    print(f"Adding {a} and {b} and {c}...")
    return a + b + c

total = add(10,20,500)
print("Result:",total)

# Practice Code

def log_args(func):
    def wrapper(*args, **kwargs):
        print("Task Starts...")
        result = func(*args,**kwargs)
        print("Task Finished!")
        return result
    return wrapper

@log_args
def multiply_all(a,b):
    print(f"Multiply {a} and {b}..")
    return a * b

final_answer = multiply_all(130,120)
print("Answer:",final_answer)