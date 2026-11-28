# -*- coding: utf-8 -*-
"""
Created on Mon Mar  2 16:04:57 2026

@author: YADNYESH
"""
#Test
02-03-26
def greet_decorator(func):
    def wrapper():
        print("Hello!")
        func()
    return wrapper

@greet_decorator
def say_name():
    
    print("My name is Python.")


say_name()
####################
class SquareIterator:
   
    def __init__(self, x):
        self.x = x
        self.current = 1  # Start from 1

    def __iter__(self):
        
        return self

    def __next__(self):
        
        if self.current > self.x:
            raise StopIteration
        else:
            result = self.current ** 2
            self.current += 1
            return result

# --- Usage Example ---
squares = SquareIterator(5)

print("Using a for loop:")
for square in squares:
    print(square)
########################
import copy
original_list=[[1,2,3],[4,5,6]]

shallow_copy =copy.copy(original_list)

deep_copy = copy.deepcopy(original_list)


print("--- After modifying an inner list element in the shallow copy ---")
print(f"Original list: {original_list}")
print(f"Shallow copy:  {shallow_copy}")
print(f"Deep copy:     {deep_copy}\n")

# --- Modify one element in an inner list of the deep copy ---
deep_copy[0][0] = 50

print("--- After modifying an inner list element in the deep copy ---")
print(f"Original list: {original_list}")
print(f"Shallow copy:  {shallow_copy}")
print(f"Deep copy:     {deep_copy}\n")
#######################        
###################
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display(self):
        print(f"Brand: {self.brand}, Model: {self.model}")
my_car = Car("Toyota", "Corolla")
my_car.display()
#######################
def compress_string(s):
    
    if not s:
        return ""

    compressed = []
    count = 1
    # Iterate from the second character to compare with the previous one
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            count += 1
        else:
            # Append the previous character and its count
            compressed.append(s[i-1])
            compressed.append(str(count))
            count = 1
            
    # Append the last character and its count after the loop finishes
    compressed.append(s[-1])
    compressed.append(str(count))

    return "".join(compressed)

# Example Usage:
print(f'compress_string("aaabbccdaa") -> "{compress_string("aaabbccdaa")}"')
print(f'compress_string("abcd") -> "{compress_string("abcd")}"')
print(f'compress_string("aaaaaaaaaa") -> "{compress_string("aaaaaaaaaa")}"')
##########################################################################################
import pandas as pd

# 1. Load the data correctly
data = {
    'Name': ['Amit', 'Priya', 'John'], 
    'Maths': [34, 67, 23], 
    'Science': [78, 29, 45]
}
df = pd.DataFrame(data)

cols = ['Maths', 'Science']

df[cols] = df[cols].mask(df[cols] < 40, 'Fail')

print(df)
##########################
import numpy as np

np.random.seed(42)

array1 = np.random.randint(1, 21, size=5)
array2 = np.random.randint(1, 21, size=5)

print("Array 1:", array1)
print("Array 2:", array2)

maximum_array = np.maximum(array1, array2)
print("Element-wise maximum:", maximum_array)

minimum_array = np.minimum(array1, array2)
print("Element-wise minimum:", minimum_array)
###################################
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

data = pd.DataFrame({ 
    'Subject': ['Maths', 'Science', 'English', 'Maths', 'Science', 'English'], 
    'Marks': [76, 89, 67, 45, 55, 91]
})

# Plot the boxplot
sns.boxplot(x='Subject', y='Marks', data=data)

# Optional: Add a title and labels
plt.title('Distribution of Marks by Subject')
plt.show()
#######################
import numpy as np
   
array_1d=np.array([10,20,30,40,50])
print("1D Array:",array_1d)    
print("Shape of 1D Array:",array_1d.shape)

# Corrected 2D array creation (2 rows, 3 columns)
array_2d = np.array([[1, 2, 3], [4, 5, 6]])
print("2D Array:\n", array_2d)
print("Shape:", array_2d.shape)

zero_matrix = np.zeros((3,3))
print("\n.Zero Matrix:\n",zero_matrix)

ones_matrix= np.ones([2,4])
print("\n.ones Matrix:\n",ones_matrix)

import numpy as np
arange_nums = np.arange(0, 21)
print("arange_nums:",arange_nums)
# Output: [0, 1, 2, ..., 20]
linspace_nums = np.linspace(0, 1, 10)
print("linspace_nums:",linspace_nums)
# Output: [0.0, 0.11111111, 0.22222222, ..., 1.0]
identity_matrix = np.eye(3)
print("Identity_Matrix:",identity_matrix)
# Output: 
# [[1., 0., 0.],
#  [0., 1., 0.],
#  [0., 0., 1.]]
################# 
