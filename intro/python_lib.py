import numpy as np

arr = np.array([10, 20, 30, 40, 50])
arr

# output
array([10, 20, 30, 40, 50])

np.mean(arr)
np.median(arr)
np.std(arr)
np.var(arr)

# output
Mean: 30.0
Median: 30.0
Std Dev: 14.14
Variance: 200.0

# NumPy with Dataset

import pandas as pd

df = pd.read_excel("/mnt/data/python_analytics_100_records.xlsx")

np.mean(df['Monthly_Salary'])
np.std(df['Monthly_Salary'])


# Scipy

from scipy import stats

group1 = [70, 72, 68, 75]
group2 = [65, 67, 66, 64]

t_stat, p_value = stats.ttest_ind(group1, group2)
print(t_stat, p_value)

# output
t-statistic: 4.3
p-value: 0.01

------------
import statsmodels.api as sm

X = df['Experience_Years']
y = df['Monthly_Salary']

X = sm.add_constant(X)  # Add intercept
model = sm.OLS(y, X).fit()

model.summary()

# output
R-squared
coefficients
p-values
confidence intervals

# Matplotlib


import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [10, 20, 25, 30]

plt.plot(x, y)
plt.xlabel("X values")
plt.ylabel("Y values")
plt.title("Simple Line Plot")
plt.show()


# Seaborn

import seaborn as sns
import matplotlib.pyplot as plt

data = [60, 70, 80, 90, 85, 75, 70]

sns.histplot(data, kde=True)
plt.show()

# Beautysoup

from bs4 import BeautifulSoup

html = """
<html>
  <body>
    <h1>Welcome</h1>
    <p>Python Web Scraping</p>
  </body>
</html>
"""

soup = BeautifulSoup(html, "html.parser")

print(soup.h1.text)
print(soup.p.text)

# output

Welcome
Python Web Scraping