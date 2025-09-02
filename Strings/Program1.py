
str1 = 'This is String1'
str2 = "This is String2"
str3 = """This is String3"""

print(str1);
print(str2);
print(str3);


'''str4 = 'This is Makarand's phone'        
   print(str4)'''

# When we try to add apostopy in above code.This will give error for (s phone).Python will consider String upto Makarand.


str4 = "This is Makarand's phone"             # So we can use double quots.
print(str4)



str5 = "This is a String.We are creating it in python."
print(str5)

''' Suppose we want to print o/p in below format
    This is a String.
    We are creating it in Python.

    Then we have to use Sequence escape charactors(It is a charactors which is use for formatting like nextLine or tab)  '''

str6 = "This is a String.\nWe are creating it in python"
print(str6)
