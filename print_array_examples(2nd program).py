import numpy as np
arr = np.array([1,2,3], ndmin = 5)
arr1= np.array([1,10,100,1000,10000])
arr2 = np.array([[10,20,30,40,50],[100,200,300,400,500]])
arr3 = np.array([[["car","bike","cycle"],[1,2,3],[5,6,7]]])
zeros = np.zeros((2,3))
ones = np.ones((3,5))

print("Array\n", arr)
print("no.of dimensions:", arr.ndim)

print("\n1-D Array:\n", arr1)
print("no.of dimension:",arr1.ndim)

print("\n2-D Array:\n", arr2)
print("no.of dimension:", arr2.ndim)

print("\nMixed Array:\n", arr3)
print("no.of dimension:", arr3.ndim)

print("\nArray of Zeros:\n", zeros)
print("no.of dimension:", zeros.ndim)

print("\nArray of Ones:\n", ones)
print("no.of dimension:", ones.ndim)
