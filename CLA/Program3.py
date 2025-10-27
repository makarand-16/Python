
#Write a python script to take the two arguments from user which is charactor,string and check weather the charactor is present in that string.

import sys

args_list = sys.argv

if args_list[1] in args_list[2]:
    print("Found")
else:
    print("Not found")
