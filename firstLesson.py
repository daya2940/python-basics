# first_name = input("Enter your first name: ")
# last_name = input("Enter your last name: ")
# print(f"Hello, {first_name} {last_name}!")

# zoo = ["lion", "tiger", "bear", "giraffe", "elephant"]
# zoo.pop(2)
# print(zoo)
# zoo.append("monkey")
# zoo.remove("lion")
# print(zoo)
# print(zoo[0:3])

# x= 10
# if x > 5:
#     print("x is greater than 5")
# elif x == 5:
#     print("x is equal to 5")
# else:
#     print("x is less than 5")  

# grade = list(range(1, 101))
# for i in grade:
#     if i in range(90, 101):
#         print(f"{i} is an A")
#     elif i in range(80, 90):
#         print(f"{i} is a B")
#     elif i in range(70, 80):
#         print(f"{i} is a C")
#     elif i in range(60, 70):
#         print(f"{i} is a D")
#     else:
#         print(f"{i} is an F")

# my_list=['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
# i=0
# while i<3:
#     print(my_list)
#     for j in my_list:
#         if(j == 'Monday'):
#             continue
#         print(j)
#     i += 1  

# dictonaries
# my_dict = {"name": "John", "age": 30, "city": "New York"}
# print(my_dict["name"])
# my_dict["age"] = 31
# print(my_dict)
# my_dict["country"] = "USA"
# print(my_dict)
# del my_dict["city"]
# print(my_dict)
# for key, value in my_dict.items():
#     print(f"{key}: {value}")

# my_vechile={
#         "make": "Toyota",
#         "model": "Camry",
#         "year": 2020
#     }
# for key, value in my_vechile.items():
#     print(f"{key}")
# vechile=my_vechile
# vechile['noOfTyres']=4
# del vechile['year']
# print(vechile)

# functions
def first_function(first_name, last_name ,age):
    return {"first_name": first_name, "last_name": last_name, "age": age}
    
print(first_function("John", "Doe", 30))