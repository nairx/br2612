import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
data = {
    'Department': ['IT', 'HR', 'IT', 'HR', 'Finance',
                   'Finance', 'IT', 'HR', 'Finance', 'IT'],
    'Gender': ['M', 'F', 'M', 'F', 'M',
               'F', 'F', 'M', 'M', 'F'],
    'Salary': [50000, 30000, 60000, 35000, 45000,
               40000, 55000, 32000, 48000, 65000],
    'Experience': [5, 2, 7, 3, 4, 3, 6, 2, 5, 8]
}
df = pd.DataFrame(data)
print(df)
sns.scatterplot(data=df,x='Salary',y='Experience')
plt.show()