# ==============================
# My profile app - project
# ==============================

name = input("Enter your name: ")
age = input("Enter your age: ")
city = input("Enter you city: ")

# hobbies = []
# hobbies.append(input("Enter your 1st hobby: "))
# hobbies.append(input("Enter your 2nd hobby: "))
# hobbies.append(input("Enter your 3rd hobby: "))
hobbies = input("Type 3 hobbies(use ',' after every hobbie): ").split(",")
# print(hobbies)

popular_hobbies = ["music", "sports", "gaming", "reading"]
print(f"Hello {name},\nage: {age} from {city}\nyour hobbies: {", ".join(hobbies)}")
# print(hobbies)

hobbies in(popular_hobbies)