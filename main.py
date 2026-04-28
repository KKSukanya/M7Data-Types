# 1) Create variables of different data types
name = "Penguin"      # string
age = 15              # integer
is_student = True     # boolean
weight = 38.5         # float

# 2) Print each variable value
print("Name :", name)
print("Age :", age)
print("is_student :", is_student)
print("Weight :", weight)

# 3) Print the data type of each variable
print("Type of name :", type(name))
print("Type of age :", type(age))
print("Type of is_student :", type(is_student))
print("Type of weight :", type(weight))

# 4) Print heading for type casting
print("\nAfter Type Casting....")

# 5) Type casting
# a) Convert age from int to string
age = str(age)
print("Age after casting :", age)
print("New type of age :", type(age))

# c) Convert weight from float to int
weight = int(weight)
print("Weight after casting :", weight)
print("New type of weight :", type(weight))