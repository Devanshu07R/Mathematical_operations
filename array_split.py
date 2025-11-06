# python -u "c:\Users\devan\Desktop\PYTHON\Python-Numpy\array_split.py"
import numpy as np
arr = np.array([1,2,3,4,5])

newarr1 = np.array_split(arr,1)
newarr2 = np.array_split(arr,2)
newarr3 = np.array_split(arr,3)
newarr4 = np.array_split(arr,4)
newarr5 = np.array_split(arr,5)

print("1 part:",newarr1)
print("2 part:",newarr2)
print("3 part:",newarr3)
print("4 part:",newarr4)
print("5 part:",newarr5,"\n")

#Split Into Arrays
print(newarr3[0])
print(newarr3[1])
print(newarr3[2])

arr1 = np.array([[1,2],[3,4],[5,6],[7,9]])

newarr6= np.array_split(arr1,2)

print(newarr6[3])