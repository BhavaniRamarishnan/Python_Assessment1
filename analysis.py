#!/usr/bin/env python
# coding: utf-8

# # week 1 
# simple analysis with NumPy, Pandas, Matplotlib

# In[3]:


get_ipython().run_line_magic('timeit', '[x * 2 for x in range(1000)]')


# # Numpy & Pandas summary

# In[7]:


import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

marks = np.array([78, 84, 90, 65])
print("Average mark:", np.mean(marks))
print("Grace marks (+5):", marks + 5)

df = pd.read_csv("employees.csv")
dept_avg = df.groupby("department")["salary"].mean()
print(dept_avg)

plt.bar(dept_avg.index, dept_avg.values, label="Avg Salary")
plt.title("Average Salary by Department")
plt.legend()
plt.savefig("dept_salary.png")
plt.clf()

