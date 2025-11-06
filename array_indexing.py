import numpy as np
arr = np.array([1,2,3,4])
arr1 = np.array([[1,2,3,4,5], [6,7,8,9,10]])


print(arr[3])
print(arr[0])
print(arr[1])
print(arr[2])
print(arr[0]+arr[3])

print("Second element on 1st row:", arr1[0,1])
print("5th element on 2nd row:", arr1[1,4])
print("1st element on 1st row:", arr1[0,0])
print("last element from the second dimension:", arr1[1,-2])