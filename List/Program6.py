
#Way3(Comprehension): Not Using a predefined datatype to create list.

'''numList = [for num in range(1,11)]
   print(numList)
   print(type(numList))'''

#Invalid Syantx

#Corrected Code

numList = [num for num in range(1,11)]
print(numList)
print(type(numList))
