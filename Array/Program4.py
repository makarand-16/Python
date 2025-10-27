
import array as arr

arrName = arr.array('i',[10,20,30,40,50])

for i in arrName:
    print(i)


# Internal Code of for-loop

'''it = iter(arrName)

    while True:
 
        try:
            i = next(it)
            print(i)
        except StopIteration:
            break               '''
