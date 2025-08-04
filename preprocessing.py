import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("employee.csv")
print("Original Shape:", df.shape)

print("\nMissing values:\n", df.isnull().sum())
print("\nData types:\n", df.dtypes)

df['Gender'] = df['Gender'].map({'Male': 0, 'Female': 1})
df['EverBenched'] = df['EverBenched'].map({'No': 0, 'Yes': 1})

df = pd.get_dummies(df, columns=['Education', 'City'], drop_first=True)

scaler = StandardScaler()
df[['Age', 'ExperienceInCurrentDomain']] = scaler.fit_transform(
    df[['Age', 'ExperienceInCurrentDomain']]
)

sns.boxplot(x=df['Age'])
plt.title("Boxplot of Age (Standardized)")

import os
os.makedirs("Output_Screenshots", exist_ok=True)

plt.savefig('Output_Screenshots/age_boxplot.png')
plt.show()

def remove_outliers(df, column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    return df[(df[column] >= lower) & (df[column] <= upper)]

df = remove_outliers(df, 'Age')
df = remove_outliers(df, 'ExperienceInCurrentDomain')

df.to_csv("employee_cleaned.csv", index=False)
print("\nCleaned data saved as 'employee_cleaned.csv'")
print("Cleaned Shape:", df.shape)

print(df.info())
print(df.describe())

import seaborn as sns
import matplotlib.pyplot as plt

sns.boxplot(df['Age'])
plt.title('Check for Age Outliers')
plt.show()


