#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd

df = pd.read_csv("data/employees.csv")

print(df.head())

# # Employee Data Analysis
# 
# ## Dataset Overview
# 
# This notebook analyzes employee data, salaries,
# departments and city-wise employee distribution.

# 

# In[2]:


print("Total Employees:", len(df))

print("Average Salary:", df["salary"].mean())

print("Highest Salary:", df["salary"].max())

print("Department-wise Employee Count:")
print(df["department"].value_counts())

print("City-wise Employee Count:")
print(df["city"].value_counts())


# In[3]:


import timeit

elapsed = timeit.timeit(lambda: df["salary"].mean(), number=10000)
print("Average execution time:", elapsed / 10000, "seconds")
