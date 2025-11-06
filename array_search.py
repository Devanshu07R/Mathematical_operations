#import numpy as np
#arr = np.array([1,2,3,4,6,4,7,8,5,7,4,4,8,9,4,10])

#x = np.where(arr==4)
#x = np.where(arr%2==0)
#x = np.where(arr%2==1)

#print(x)#

#import numpy as np
#arr = np.array([1,2,8,9,6,10])

#x = np.searchsorted(arr,9)
#print(x)

import numpy as np
arr = np.array([1,2,10,5,12,9])
x=np.searchsorted(arr,8,side='right')

print(x)
