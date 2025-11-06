import numpy as np

arr = np.array([1, 2, 3, 4, 5])
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([100,200,300,400,500])

#COPY
x = arr.copy()
arr[0] = 200

#VIEW
x1 = arr1.view()
arr1[0] = 450

x2 = arr2.view()
x2[3] = 100000000

print("Array:",arr)
print("copy:",x)

print("Array:",arr1)
print("view:",x1)

print(arr2)
print(x2)
