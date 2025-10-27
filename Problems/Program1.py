'''   Given an array nums of n integers where nums[i] is in the range [1, n], 
      * return an array of all the integers 
      * in the range [1, n] that do not appear in nums.  
      Example 1:  
        Input: nums = [4,3,2,7,8,2,3,1]  
        Output: [5,6]                               '''

#Code

import array as arr

arrName = arr.array('i',[])

my_arr = arr.array('i',[])

arrSize = int(input("Enter Array Size: "))

print("Enter Array Elements:")
for i in range(arrSize):
    value = int(input())
    arrName.append(value)

ele = 1

for i in range(arrSize):

    flag = 0

    for j in range(arrSize):
        if ele == arrName[j]:
            flag = 1

    if flag == 0:
            my_arr.append(ele)
            ele = ele + 1
    else:   
             ele = ele + 1


for i in my_arr:
     print(i,end=" ")

print()
