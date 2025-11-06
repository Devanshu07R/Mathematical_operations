import numpy as np
arr = np.array([1,2,3,4,5,6,7,8,9,10])
                #0,1,2,3,4
arr1 = np.array([[1,2,3,4,5],[6,7,8,9,10]])            
print(arr[4:])
print(arr[1:5])
print(arr[:4])
print(arr[-3:-1])#slicing of the negative arrays..
print(arr[1:5:2])#STEP: Use the step value to determine the step of the slicing:
print(arr[::2])

#Slicing of the 2-D arrays...
print(arr1[1,1:4])
print(arr1[0:2, 2])
print(arr1[0:2, 1:4])