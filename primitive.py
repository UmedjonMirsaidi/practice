# JAVA, C, JS -->> variable is a name of storage location
# PYTHON -->> variable is a named referance
print("======number======")
num = 100
num_type = type(num)
print(f"The number is {num}, and its type is {num_type}.")
result1 = num.bit_count()  # method
result2 = num.numerator    # state
print(result1, result2)


print("======string======")
name = "Umed Odil Mirsaidi"
print(f"Man {name} hastam")

result = type(name)
print(result)

result1 = name.title()
print("result1", result1)

result2 = name.upper()
print("result2", result2)

result3 = name.lower()
print("result3", result3)

result4 = name.replace("Odil", "Odilzoda")
print("result4", result4)

result5 = name.find("i")
print("result5", result5)

result6 = name.rfind("i",)
print("result6", result6)

result7 = name.find("i", 13)
print("result7", result7)

result8 = name.find("i", 10, 17)
print("result8", result8)


print("======boolean======")
x = input("Give a value")
print("x = ", x)

result = x.isnumeric()
print(f"The input value is numeric: {result}")

truthy = "MIT"
print("truthy:", bool(truthy))

falsy = 0 or "" or False or None
print("falsy:", bool(falsy))
