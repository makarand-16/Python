
# Escape Charactor Sequence = It is use to fommating the string.

str1 = "Welcome to \tcore2web \npune"
print(str1)

str2 = r"Welcome to \tcore2web \npune"          # 'r' stands for raw
print(str2)

''' The str2 is raw string because of the r prefix.In a raw string,escape sequence are treated as literal charactors.
    Therefore,when you print the raw string,it will display backslashes and the charactors immediattely following
    them without interpreting them as escape sequences. '''
