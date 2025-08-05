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
str_number = list(map(str, int_number))
print(str_number)
# rule 2 using list comprehension
int_number = [3, 5, 32, 26, 96, 238, 2, 1, 9, 87]
string_num = [str(x) for x in int_number]
print(string_num)
# rule 3 using for loop
int_number = [3, 5, 32, 26, 96, 238, 2, 1, 9, 87]
string_number = []
for x in int_number:
    string_number.append(str(x))
    print(string_number)