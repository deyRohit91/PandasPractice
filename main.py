# import pandas as pd;

# df = pd.read_csv("orders.csv")
# print(df)

import numpy as np 
# s = np.array([10,20,30,"40"])
# print(s)
# print(type(s))

# s = np.array([[1,2,3,4],[2,4,5]])
# print(s)

# s = np.array([1,2,3,4])
# print(s[3:])

# s = np.array([[1,2,3,4],[2,4,5,7],[7,9,1,3.2]])
# print(s[2,1:3])

# print(s.shape)
# print(s.reshape(2,6))
# print(s.size)
# print(s.ndim)
# print(s.dtype)
# print(s.__len__())
# print(s.astype(int))


# a=np.array([20,40,30,40,10,20])
# b=np.array_split(a,5)
# print(b)

# Adding and removing eliment in array------
# arr=np.array([1,2,3,4])
# new_arr=np.append(arr,5)
# new_arr=np.append(arr,[5,6,7])
# new_arr=np.insert(arr,2,10)
# new_arr=np.delete(arr,2)
# print(new_arr)

# arr = np.array([[1, 2], [3, 4]])

# new_arr = np.append(arr, [[5, 6]], axis=0)
# print(new_arr)

# arr = np.array([[1, 2], [3, 4]])

# new_arr = np.delete(arr, 0, axis=0)
# print(new_arr)

# arr = np.array([1, 2, 3, 4, 5])

# new_arr = arr[arr > 2]
# print(new_arr)

# salary = np.array([10000, 20000, 30000, 40000])

# # Remove low salary
# filtered = salary[salary > 20000]
# print(filtered)

# arr = np.array([3, 1, 5, 2])

# sorted_arr = np.sort(arr)[::-1]
# print(sorted_arr)

# arr = np.array([[3, 2], [7, 4]])

# sort=np.sort(arr)
# print(sort)

# arr = np.array([11, 20, 31, 40])

# filtered = arr[arr > 20]
# filtered= arr[(arr > 10) & (arr < 40)]
#print even numbers
# filtered = arr[arr % 2 == 0]
# print(filtered)

# arr = np.array([10, 20, 30, 40])

# index = np.where(arr > 30)
# print(index)

# arr = np.array([10, 20, 30, 40])

# index = np.searchsorted(arr, 35)
# print(index)

# salary = np.array([10000, 20000, 30000, 40000])

# Sort
# a=np.sort(salary)
# print(a)
# Filter high salary
# a=salary[salary > 25000]
# print(a)
# Find index of high salary
# a=np.where(salary > 25000)
# print(a)