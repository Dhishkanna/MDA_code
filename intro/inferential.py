import pandas as pd

df = pd.read_excel("C:/Users/Admin/PycharmProjects/MDP/intro/nooruxel.xlsx")
                    # Probability an employee is from IT department
p_it = len(df[df['Department'] == 'IT']) / len(df)
print("P(IT):", p_it)





DISTRIBUTION

import pandas as pd
import numpy as np
from scipy.stats import norm

file_path = "C:/Users/Admin/PycharmProjects/MDP/intro/nooruxel.xlsx"
df = pd.read_excel(file_path)

mean_salary = df['Monthly_Salary'].mean()
std_salary = df['Monthly_Salary'].std()

df['Mean_Salary'] = mean_salary
df['Std_Salary'] = std_salary
df['Z_Score'] = (df['Monthly_Salary'] - mean_salary) / std_salary
df['Salary_PDF'] = norm.pdf(df['Monthly_Salary'], mean_salary, std_salary)

print(df[['Monthly_Salary', 'Mean_Salary', 'Std_Salary', 'Z_Score', 'Salary_PDF']].head())

output_path = "C:/Users/Admin/PycharmProjects/MDP/intro/salary_with_pdf.csv"
df.to_csv(output_path, index=False)
print(f"CSV file saved successfully at: {output_path}")





T- Test

import pandas as pd
from scipy.stats import ttest_ind

# Example dataset
data = {
    'Department': ['IT', 'IT', 'IT', 'IT', 'HR', 'HR', 'HR', 'HR'],
    'Monthly_Salary': [5000, 5200, 4800, 5100, 4500, 4700, 4600, 4550]
}

df = pd.DataFrame(data)

# Separate salaries by department
it_salary = df[df['Department'] == 'IT']['Monthly_Salary']
hr_salary = df[df['Department'] == 'HR']['Monthly_Salary']

# Perform Welch's t-test
t_stat, p_value = ttest_ind(it_salary, hr_salary, equal_var=False)
print("T-Statistic:", t_stat)
print("P-Value:", p_value)




Chi-Square Test (Categorical Data)

import pandas as pd
from scipy.stats import chi2_contingency

# Example dataset
data = {
    'Department': ['IT', 'IT', 'IT', 'IT', 'HR', 'HR', 'HR', 'HR', 'Finance', 'Finance'],
    'Attrition': ['Yes', 'No', 'No', 'No', 'Yes', 'No', 'Yes', 'No', 'No', 'Yes']
}

df = pd.DataFrame(data)

# Create contingency table
contingency = pd.crosstab(df['Department'], df['Attrition'])
print("Contingency Table:\n", contingency)

# Perform Chi-square test
chi2, p, dof, expected = chi2_contingency(contingency)
print("\nChi-square:", chi2)
print("P-Value:", p)
print("Degrees of Freedom:", dof)
print("Expected Frequencies:\n", expected)



# ANOVA

import pandas as pd
from scipy.stats import f_oneway

# Example dataset
data = {
    'Department': ['IT', 'IT', 'IT', 'IT',
                   'HR', 'HR', 'HR', 'HR',
                   'Finance', 'Finance', 'Finance', 'Finance',
                   'Sales', 'Sales', 'Sales', 'Sales'],
    'Monthly_Salary': [5000, 5200, 4800, 5100,   # IT
                       4500, 4700, 4600, 4550,   # HR
                       5500, 5300, 5600, 5400,   # Finance
                       4000, 4200, 4100, 4300]   # Sales
}

df = pd.DataFrame(data)

# Separate salaries by department
salary_it = df[df['Department'] == 'IT']['Monthly_Salary']
salary_hr = df[df['Department'] == 'HR']['Monthly_Salary']
salary_fin = df[df['Department'] == 'Finance']['Monthly_Salary']
salary_sales = df[df['Department'] == 'Sales']['Monthly_Salary']

# Perform one-way ANOVA
f_stat, p_value = f_oneway(salary_it, salary_hr, salary_fin, salary_sales)

print("F-Statistic:", f_stat)
print("P-Value:", p_value)













