import numpy as np

"""Q1"""
arr = np.array([[10]])  #shape:- 1

print(arr.shape)  #shape:- (1,)
print(arr.ndim)   #ndim:- 2
# i can not solved its
print(arr.size)    #size:- (1,)

"""Q2"""
arr = np.array([1, 2, 3])  #shape:- (3,)
result = (arr + 5)
print(result)

# 1. [6,7,8] shape:- (3,)
# 2.yes 
# 3.(3,)
# 4. when numpy is compare

"""Q3"""
arr = np.array([
    [1,2,3],
    [4,5,6]
])

print(arr.shape) #shape:- (2,2)

# i can not find through code the row but i can predict #row:- 2
# i can not find through code the columns but i can predict #columns:- 2

print(arr[1,2])  #elements:- 5
print(arr[:,1]) # second columns

"""Q4"""

A = np.array([[1],
              [2],
              [3]])  #shape:- (3,1) -> 3 row and 1 columns

B = np.array([10,20,30])  #shape:- (3,) -> 3 row 1 columns
print(A + B)

"""1.(3,) 2.(3,) 3.yes"""

"""Q5"""
'''
| Shape     | Scalar / Vector / Matrix / Tensor | ndim |
| --------- | --------------------------------- | ---- |
| `()`      | Scaler                            | 0    |
| `(5,)`    | Vector                            | 1    |
| `(1,5)`   | Vector                            | 1    |
| `(5,1)`   | Matrix                            | 2    |
| `(2,3)`   | Matrix                            | 2    |
| `(2,2,3)` | Tensor                            |3 or more|

'''