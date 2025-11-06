import numpy as np

arr = np.array([1,2,3,4,5,6,7,8,9,10])
arr1 = np.array(['apple','mango','orange','grapes', 'pomegranate'],dtype='S')
arr2 = np.array([1,2,3,4,5],dtype='S')
arr3 = np.array([1,2,3,4,5], dtype='i4')
arr4 = np.array([1.7,2.23,3.34,4.5,5.67])
newarr4 = arr4.astype('i')

arr5 = np.array([-1,0,1])
newarr5 = arr5.astype(bool)

#Checking the Data Type of an Array
print("array:",arr)
print("datatype:",arr.dtype)

#Creating Arrays With a Defined Data Type We use the array() function to create arrays, this function can take an optional argument: dtype that allows us to define the expected data type of the array elements:
print(arr1)
print(arr1.dtype)

#Creating Arrays With a Defined Data Type
print(arr2)
print(arr2.dtype)

print(arr3)
print(arr3.dtype)

print(newarr4)
print(newarr4.dtype)

print(newarr5)
print(newarr5.dtype)

print(arr5)
print(arr5.dtype)