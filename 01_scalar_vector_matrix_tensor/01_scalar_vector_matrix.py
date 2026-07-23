import numpy as np

def array_analysis(array_type):

    return{
        "shape": array_type.shape,   # |return type:- Tuple
        "ndim": array_type.ndim,     # |return type:- int
        "size": array_type.size,     # |return type:- int
        "dtype": array_type.dtype,   # |return type:- dtype
        "itemsize": array_type.itemsize,     #|return type:- int
        "nbytes": array_type.nbytes      #|return type:- int

    }

# 1.for scaler
scalar = np.array(50)
result = array_analysis(scalar)
print(result)

'''perdition:- '''
"""1.object_type:- scaler, 2.shape:- (), 3.ndim:- 0, 4.size:- 1, 5.dtype:- int64, 6.itemsize:- 8btyes, 
7.nbytes:- 8"""

# 2.for vector
vector = np.array([50])
array_type = vector
result = array_analysis(array_type)
print(result)

'''perdition:- '''
"""1.object_type:- vector, 2.shape:- (1,), 3.ndim:- 1, 4.size:- 1, 5.dtype:- int64, 6.itemsize:- 8btyes, 
7.nbytes:- 8"""

# 3.for matrix
matrix = np.arange(1,31).reshape(5,6)
array_type = matrix
result = array_analysis(array_type)
print(result)

'''perdition:- '''
"""1.object_type:- matrix, 2.shape:- (5,6), 3.ndim:- 2, 4.size:- 30, 5.dtype:- int64, 6.itemsize:- 8btyes, 
7.nbytes:- 240"""

# 4.for tensor
tensor = np.arange(1,9).reshape(2,2,2)
array_type = tensor
result = array_analysis(array_type)
print(result)

'''perdition:- '''
"""1.object_type:- tensor, 2.shape:- (2,2,2), 3.ndim:- 3, 4.size:- 8, 5.dtype:- int64, 6.itemsize:- 8btyes, 
7.nbytes:- 64,"""