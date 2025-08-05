# Problem 1 swap
# with out using a temporary variable 
class_roll = int(input('input your class roll:')) # input class roll  from user
age = int(input("input your age:")) #input age from user

class_roll, age = age , class_roll # swaped class_roll into age
print("class_roll =", class_roll) # print class_ roll
print("age =" , age) # Print age

# problem 2
#print even or odd 
input_number = int(input('write a integer number :'))
if input_number & 1 == 0: # at first convert x into binary, than perform the & operation with 1. if the result is equal to 1 this is a odd number and the result is equal 0 this number is even number.
    print(input_number, 'this is an even number')
else:
    print(input_number, "this is an odd number")

# problem 3 
# string reverse
def reverse_function(x): # defination of a  reverse function 
    return x[::-1] # the slice statement[::-1] means start at the end of the string 
    
my_name = reverse_function('My name is Sumaiya') # call the reverse function
print(my_name) # print the reverse function

#problem 4
#type conversion
# rule 1 using map
int_number = [3, 5, 32, 26, 96, 238, 2, 1, 9, 87]
str_number = list(map(str, int_number)) #the map function is used to convert the value of int_number into string than store it in str_num
print(str_number)
# rule 2 using list comprehension
int_number = [3, 5, 32, 26, 96, 238, 2, 1, 9, 87]
string_num = [str(x) for x in int_number] #the list comprehension is used to convert the value of int_number into string in a single line
print(string_num)
# rule 3 using for loop
int_number = [3, 5, 32, 26, 96, 238, 2, 1, 9, 87]
string_number = []
for x in int_number:
    string_number.append(str(x)) # add value in string_number by converting int_number into string
print(string_number)

#problem 5
#celsius to farenheit
c_temp = int(input('input your temperature in celsious :')) # get input from user
f_temp = (c_temp*(9/5))+32 # formula of celsious to farenheit
print(c_temp, "c =", f_temp, "f") # print celsious to farenheit

#problem 6
#print data type in string
def type_checker(x):
    s = type(x).__name__ # find data type and .__name__ used for drop off <class>
    print(str(s)) # print type as a string 
    
number = 80.35
type_checker(number) # recall the functiong type_checker

#problem 7

input_name = input('input your name:')
if input_name == input_name[::-1]:
    print("this is a palindrome")
else:
    print("this is not a palindrome")

#problem 8
# string reverse using slicer
def reverse_function(x): # defination of a  reverse function 
    return x[::-1] # the slice statement[::-1] means start at the end of the string 
    
my_name = reverse_function('My name is Sumaiya') # call the reverse function
print(my_name) # print the reverse function

#problem 9
#String Concatenation
first_name = input("input your first name:")
last_name = input("input your last name:")
full_name = "".join([first_name, last_name])
print(full_name)

#problem  10
#Typecasting Challenge
a = "100"
b = 25
c = "10.5"
add_a_and_b = int(a) + b
subtract_c_from_add = add_a_and_b - float(c)
print( "the answer is :", subtract_c_from_add )



