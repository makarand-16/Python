
#String functions

str = "i am a coder"

#endswith("er")
print(str.endswith("er"));                          #True
print(str.endswith("gr"));                          #False

#capitalize()
print(str.capitalize())                             #I am a coder

#replace(old,new)
print(str.replace("o","a"))                         #i am a cader
print(str.replace("coder","Programmer"))            #I am a Programmer
print(str)                                          #i am a coder

#find(word)
print(str.find("a"));                               #2
print(str.find("z"));                               #-1

#count("a")
print(str.count("a"));





