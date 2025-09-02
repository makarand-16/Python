# Slicing

''' Accessing parts of string
    str[starting_index : ending_index] '''

str = "Makarand Jadhav"
print(str[0:4])                 # o/p will print str[0:3]. Last index will no print.
print(str[5:12])
print(str[5:len(str)])
print(str[5:])                 # Print output till last index. str[5:len(str)]
print(str[:4])                 # Python will consider we are trying to print output from str[0:4].


''' Negative Index : We can count backword index 

        A  p  p  l  e
       -5 -4 -3 -2 -1     '''

str1 = "Apple"
print(str1[-3:-1])       #Last index will not print

