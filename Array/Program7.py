
import array as arr

listData = [10,20,30,40,50]

arrData = arr.array('i',[100,200,300,400])
print(arrData)
arrData.fromlist(listData)
print(arrData)
