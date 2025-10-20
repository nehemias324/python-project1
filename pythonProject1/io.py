### Output ###
# To display text in the console, we can use the print() function.
print()

# The print function can print different types of data like strings and integers
print("String")
print(10 +3)

# We can print multiple things in one print statement by separating them with commas.
# BY default,the print function will separate the values with a space, but we can change
# This by providing a separator argument
print("string", 100 + 3)
print("string", 100 + 3, sep="-")

# sometimes we may wan to write a quote in our strings. if we just put quotation marks,
# it will cause some errors. to fix this we must use the escape character, backslash\.
# backslash is located underneath the backspace key.
print("now i can write quotes \"And they will not cause any problems\".")

# if we want our text to go to the next line we can use the newline character \n
# By default, the print function inserts a newline at the end, but we can change
# this by providing an ending argument
print("line 1\nline 2\nline 3")
print("this line should be below line 3.")

print("line 1", end="-")
print("this line should be next to line 1.")

### Variables ###
# in order to store information to use later in our code, we use variables
# Variables can contain letters, numbers, and underscores, but they must either start with a letter or
# a underscore. they also cannot be any of the special keywords like if, for, def, act
# an underscore. they also case-sensitive.
Bar_1 = "I am Bar_1"
bar_1 = "I am bar_1. Case matters."
print(bar_1 , bar_1)

# in python, we can use fstring to make it easier to insert variables in the middle
# of our strings. we create an fstring by placing the character f before the quotes
# in our string. we then use curly braces to insert our information
word = "This string is stored in a variable called word."
num = 7
print(f"Inserting the variable word here: {word}\nInserting the variable num here: {num}.")
print(f"We can also insert numbers without variables like this {25}.\n0r equation {9 + 10}")
print(f"we can also insert strings directly {"like this just extra work"}")

# if your strings are getting too long, you can hit enter to go down to the next line.\
# this will only affect the code. if you want to affect the output in the console,
# you will need to use the newline character
print("really long string that goes way past the gray line and should probably be split into multiple lines to make editing and reading the code much easier.")

print("this line is also really long, but we have separated it into multiple lines to help make reading and editing .")
      "our code a lot easier. We did not place any newline characters here, so it will still look bad in console"

print("this line is also really long, but we have separated it into multiple lines to help make reading and editing\n.")
      "our code a lot easier. this time did place a newline characters here, so it will look like it\n"
    "code."

### Input ###
# To get information from the person using the program we can use the input () function.
# the input function will display what we write for its prompt, then wair for the user to
# hit the enter key.
input("please hit enter")

# by default, the input function does not include a newline character at the end of the string.
input("The words you type will be right next to this,")
input("the words you type will be under this\n")

# Unless we save the return value from the input function to a variable, the information
# that the user types will just be erased.
input("The words you type will not be remembered.\n")
response = input("the words you type will be saved to a varibale called response, ans can be "                              
                 "printed later.\n")
print(f"you typed: {response}")

# the input function returns anything the user types as a string. numbers will be considered strings.
# when trying to add two strings together they will be concatenated
num1 = input("please enter a number.\n")
num2 = input("please enter a number.\n")
print(f"if i try to add {num1} and {num2}, they will be concatenated like this: {num1 + num2}")

# to get the numbers that thr user types into a workable format we can use the int() function
# to convert them. make sure to specify that the user should not type any commas because they
# will cause the program to crash
num1 = input("please enter a number.\n")
num2 = input("please enter a number.\n")

num1 = int(num1)
num2 = int(num2)

print(f"i try to add {num1} and {num2}, they will be add properly: {num1 + num2}")

