'''
FUNCTIONS
1. Define & Call
2. Parametr & Argument
3. Keywords & Defaut Arguments
4. Scope 
'''
print("===== Define & Call =====")
# build-in function -> print(), type()
# function = reusable block of code
# indentation


# Define - Parameters
def greet(a):
    print(f"What's up, {a}?")


def greeting(b):
    print("greeting is executed")
    return f"Hi {b}"


# Call - Arguments
greet("Umedjon")
greeting("Felix")
print(greeting("Felix"))


print("===== Keywords & Defaut Arguments =====")


def give_greet(name, age=21):
    print("give_greet is executed")
    return f"I am {name}, and i am {age} years old"


result = give_greet("Felix")
print(result)
print(give_greet(name="Umed", age=20))


print("==== Scope ====")
b = 10


def calc(a):
    c = a+b
    print(f"C value: {c}")


calc(10)
