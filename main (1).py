"""
#create 5*5 array with number 1-25,extract the middle number
import numpy as np
arr=np.array([[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15],[16,17,18,19,20],[21,22,23,24,25]])
print("the array is:\n",arr)
middle_block = arr[1:4, 1:4]
print("middle block:\n",middle_block)

#create array of 10 numbers, replace all even numbers with -1
import numpy as np
a = np.array([1,2,3,4,5,6,7,8,9,10])
a[a%2 == 0] = -1 
print(a)

#try broad casting:add[1,2,3,4] to a 4*4 array
import numpy as np
A=np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]])
B=np.array([1,2,3,4])
print("The broadcasting:\n",A+B)
"""