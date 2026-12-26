# Flower brackets {} and format() function is are used to format a string
# {} is called placeholders
name="John"
age=40

# method 1
print("my name is ",name, "my age is ", age)

#method 2
x="my name is {}, my age is {}"
print(x.format(name,age))

# x="{},{}"
# print(x.format(name,age))

# method 3
# x=f"my name is {name}, my age is {age}"
# print(x)

# modifiers such as .decimalvaluef
price=50.12345678
x=f"The price of the Apple is {price:.4f}"
print(x)








