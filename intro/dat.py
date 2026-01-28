# DATA MANIPULATION USING PYTHON
# Understanding Different Types of Data
# Explanation
#
# Data can be classified based on structure and values.
#
# Types of Data
# Category	Examples
# Numeric	               Age, Salary
# Categorical              	Gender, City
# Text	                    Comments
# Date/Time              	Order Date
# Structured	            Excel tables
# Semi-structured              	JSON
# Unstructured	            Images, PDFs


import pandas as pd

df = pd.read_excel("employees.xlsx")
print(df)
df.dtypes


