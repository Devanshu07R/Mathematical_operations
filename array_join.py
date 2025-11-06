import numpy as np

arr1 = np.array([3,6,8,9,10])
arr2 = np.array([12,13,7,9,16])

#join two 2-D arrays along rows (axis=1)
arr3 = np.array([[2,7],[9,2]])
arr4 = np.array([[4,7],[8,3]])

arr5 = np.array([1,2,3,4,5])
arr6 = np.array([6,7,8,9,10])

arr7 = np.array([100,200,300,400,500])
arr8 = np.array([-100,-200,-300,-400,-500])

arr9 = np.array([-1,2,9,4,8])
arr10 = np.array([-3,5,8,12,6])

arr11 = np.array([49,50,51])
arr12 = np.array([52,53,54])

#Joining NumPy Arrays
arr = np.concatenate((arr1,arr2))
arr1 = np.concatenate((arr3,arr4),axis=1)

#Joining Arrays Using Stack Functions
arr2 = np.stack((arr5,arr6),axis=1)

#stacking along rows hstack()
arr3 = np.hstack((arr7,arr8))

#Stacking Along Columns
arr4 = np.vstack((arr9,arr10))

#Stacking Along Height (depth)
arr5 = np.dstack((arr11,arr12))

print(arr)
print(arr1)
print(arr2)
print(arr3)
print(arr4)
print(arr5)

