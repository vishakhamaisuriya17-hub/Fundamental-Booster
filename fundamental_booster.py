import datetime
print("Welcome to the Interactive Personal Data Collector!\n")

current_datetime = datetime.datetime.now()

Name=(input("please enter your name:"))
age=int(input("please enter your age:"))
height=float(input("please enter your height in meters:"))
fav_num=int(input("please enter your favorite number:\n"))


print("Thank you ! Here is the information we collected :\n")


print(f"Name :{Name}(Type:{type(Name)},Memory Address:{id(Name)})")
print(f"Age : {age} (Type: {type(age)}, Memory Address: {id(age)})")
print(f"Height : {height} (Type: {type(height)}, Memory Address: {id(height)})")
print(f"Favorite Number : {fav_num} (Type: {type(fav_num)}, Memory Address: {id(fav_num)})")

birth_year=current_datetime.year-age

print("\n")

print("Your birth year is approximately :",birth_year,"(based on your age of ",age,")")

print("\n")

print("Thank you for using the personal Data collector. Goodbye!")

