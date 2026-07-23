import numpy as np


"""=>🟢 Level 1 (Basic Indexing)<="""

"""Q1"""
'''Select the element 30 from the vector.'''

arr = np.array([10, 20, 30, 40, 50])
# print(arr[2]) 

"""Q2"""
'''# Select the first element (5) from the vector.'''
arr = np.array([5, 15, 25, 35])
# print(arr[0])

"""Q3"""
'''# Select the last element from the vector.'''
arr = np.array([100, 200, 300, 400])
# print(arr[-1])

"""=>🟡 Level 2 (2D Indexing)<="""

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

"""Q4"""
'''Select the element 8 from the matrix.'''

# print(matrix[2,1])

"""Q5"""
'''Select the element 5 from the matrix.'''
# print(matrix[1,1])

"""Q6"""
'''Select the first row from the matrix.'''
# print(matrix[0])

"""Q7"""
'''Select the third column from the matrix.'''
# print(matrix[:,2])

"""=>🟠 Level 3 (Basic Slicing)<="""

"""Q8"""
'''Select the middle three elements [20, 30, 40] from the array.'''
arr = np.array([10, 20, 30, 40, 50])
# print(arr[1:4])

"""Q9"""
'''Select the first four elements from the vector.'''
arr = np.array([5, 10, 15, 20, 25, 30])
print(arr[:4])

"""Q10"""
'''Select the last three elements from the vector: [4 5 6]'''
arr = np.array([1, 2, 3, 4, 5, 6])
print(arr[3:])

"""=>🔴 Level 4 (2D Slicing)<="""

matrix = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

"""Q11"""
'''Select the first row from the matrix: [10 20 30]'''
# print(matrix[0])

"""Q12"""
'''Select the second column from the matrix:[20 50 80]'''
# print(matrix[:,1])

"""Q13"""
'''Select the following submatrix:[[10 20]
                                    [40 50]]'''
# print(matrix[:2,:2]) 

"""Q14"""
'''Select the following submatrix:[[50 60]
                                    [80 90]]'''
# print(matrix[1:,1:])

"""=>⭐ Challenge Question<="""

"""Q15"""
'''Select the following submatrix:[[2 3]
                                   [5 6]]'''

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

# print(matrix[0:2,1:])
