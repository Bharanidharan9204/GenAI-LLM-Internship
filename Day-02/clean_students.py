import pandas as pd
import numpy as np

df = pd.read_csv("students.csv")

#count before cleaning
before = len(df)
print(before)

#find missing values
print("\nMissing Values:")
print(df.isnull().sum())

#fill missing values
df['Age'] = df['Age'].fillna(df["Age"].mean())
df['Mark'] = df['Mark'].fillna(df["Mark"].mean())
df['Department'] = df['Department'].fillna(df["Department"].mode()[0])
df['Attendance'] = df['Attendance'].fillna(df["Attendance"].mean())

#check missing values after cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

#count after cleaning
after = len(df)

print("\nCount Before Cleaning:", before)
print("\nCount After Cleaning:", after)
