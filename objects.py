"""OBJECTS
1. what
2. iterable objects % RANGE
3. dictionary
4. error handling system
"""


from math import ceil
import array
print("=== what is object ===")
# everything is object in python
# object has state and property


print(type("Hello"))
print(type(10))
print(type(True))
print(type(array))
print(type(ceil))

result = ceil(90.01)
print(result)


print("===== iterable objects % RANGE =====")
# Iterable objects -> string, dictionary, tuple, list, map, filter

object = range(3)
print("range object:", object)
for i in object:
    print(i)
for letter in "MIT":
    print(f" The letter: {letter}")


print("===== dictionary =====")
# Dictionary is a JSON object
person = {"name": "Felix", "age": 21, "single": True}
person2 = dict(name="David", age=23, single=False)
print(person)
print(person2)

name = person["name"]
print(name)

name1 = person2.get("name")
print(name1)

# country = person["country"]
# print(country)

country1 = person.get("country")
print(country1)  # None
hobby = person.get("hobby", "chess")
print(f"name: {name}, hobby: {hobby}, country: {country1}")


del person["name"]
for key in person:
    print(f"key: {key} > value {person.get(key)}")


print("===== error handling system =====")
car = dict(name="Audi", year="2026", electric=True)

try:
    print("passed")
    # result = car["origin"]
    # print(result)
   # print(car["origin"])
    speed = car.speed
except KeyError as err:
    print("No 'origin' state property has been found", err)
except AttributeError as err:
    print("No 'speed' attribute has been found")
else:
    print("Success")
finally:
    print("All done")
