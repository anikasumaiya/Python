# python treats as string inside single or double quotation sequence of characters
my_str_1 = "It's a sunny day"
my_str_2 = 'It"s a sunny day'

print(my_str_2)

# \n output a new line
# \t output a tab
# \\ output a single backslash

print('Hello\nworld')
print('Name:\tAlice')
print('C\\Users\\Alice')

# in operator checks character exists or not exist in a string
my_str = 'Hello world'


print('Hello' in my_str)
print('hey' in my_str)
print('hi' in my_str)
print('e' in my_str)
print('f' in my_str)
print('ew'in my_str)

# to get length of a string python use len() built in function
my_str = "Hello world"
print(len(my_str))

# each character has index 
# to access  characters by index need to use [] square brackets
print(my_str[0])
print(my_str[(len(my_str) - 1)])

# negative indexing is also allowed
print(my_str[-1]) # -1 output last character
print(my_str[-2]) # -2 output second last character

# strings are immutable means indexing cannot changed
# value can be changed means reassign
greeting = 'hi'
greeting = 'hello'
print(greeting)
#greeting[0] = 'H' # error


# combining two or more string with + operator is called string concatenation
my_str_1 = 'Hello'
my_str_2 = "World"

str_plus_str = my_str_1 + ' ' + my_str_2
print(str_plus_str)

# repeat a string by multiplying with * operator
sound ='ha'
repeated_sound = sound * 3
print(repeated_sound)

name = 'John Doe'
age = 26
name_and_age = name + ' ' +  str(age) 
print(name_and_age)
name_and_age = name
name_and_age += str(age) # append the age as string
print(name_and_age)

sound = 'pa'
sound *= 2
print(sound)

# string interpolation means the process of inserting variables and expressions into a string
name = 'John Doe'
age = 26
name_and_age = f'My name is {name} and I am {age} years old'
print(name_and_age)

num1 = 5  #'dog'
num2 = 10 #ant'
print(f'The sum of {num1} and {num2} is {num1 + num2}')

my_str = 'Hello world'
print(my_str[:]) # omit both start and stop index
# stop index does not include itself
# slicing includes only start index upto stop index
print(my_str[:7])

print(my_str[3:11:3]) # [start:stop:step] step parameter is optional and extracts only step parameter character
# lwl output

# to reverse a string blank start and stop index and step parameter set to -1
animal = 'ant'
print(animal[::-1])

my_str = 'Hello world'
uppercase_my_str = my_str.upper()
print(uppercase_my_str)

lowercase_my_str = my_str.lower()
print(lowercase_my_str)

my_str = ' hello world '
trimmed_my_str = my_str.strip()
print(trimmed_my_str)

my_str = 'hello world'
replaced_my_str = my_str.replace('world', 'hi')
print(replaced_my_str)

split_words = my_str.split('llo')
print(split_words)

my_list = ['hello', 'world', 'hi']
joined_my_str = ' '.join(my_list)
print(joined_my_str)

# specified suffix and specific prefix

my_str = 'hello world'
starts_with_hello = my_str.startswith('hello')
print(starts_with_hello)
ends_with_world = my_str.endswith('world')
print(ends_with_world) # True


my_str = 'hello world'
world_index = my_str.find('world')
print(world_index)
world_index = my_str.find('a')
print(world_index) # -1
o_count = my_str.count('o')
print(o_count) # 2


my_str = 'hello world'
capitalized_my_str = my_str.capitalize()
print(capitalized_my_str) # 1st character capitalize other lower case

is_all_upper = my_str.isupper()
is_all_lower = my_str.islower()
print(is_all_upper) # False


my_str = 'hello new world'
title_case_my_str = my_str.title()
print(title_case_my_str)
