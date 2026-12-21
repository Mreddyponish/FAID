# Data Cleaning and Manipulation with NumPy and Pandas (Titanic dataset)

import numpy as np
import pandas as pd
import time

# ---------- 1. Load the data ----------
df = pd.read_csv("titanic.csv")
print("First 5 rows:")
print(df.head())

# ---------- 2. Inspect the structure ----------
print("\nShape (rows, columns):", df.shape)
print("\nData types:")
print(df.dtypes)
print("\nMissing values:")
print(df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())

# ---------- 3. Clean the data ----------
# Remove duplicates
df = df.drop_duplicates()

# Fill missing Age with the median
df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill missing Embarked with the most common value
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

# Cabin has too many missing values, so drop it
df = df.drop(columns=["Cabin"])

# Correct the data types
df["Age"] = df["Age"].astype(int)
df["Pclass"] = df["Pclass"].astype("category")
df["Sex"] = df["Sex"].astype("category")

print("\nMissing values after cleaning:")
print(df.isnull().sum())

# ---------- 4. Filter ----------
print("\nFemale passengers in class 1 who survived (first 5):")
result = df[(df["Sex"] == "female") & (df["Pclass"] == 1) & (df["Survived"] == 1)]
print(result[["Name", "Age", "Fare"]].head())
print("Total:", len(result))

# ---------- 5. Sort ----------
print("\nTop 5 highest fares:")
print(df.sort_values("Fare", ascending=False)[["Name", "Fare"]].head())

# ---------- 6. Group and aggregate ----------
print("\nSurvival rate by class (%):")
print((df.groupby("Pclass", observed=True)["Survived"].mean() * 100).round(2))

print("\nSurvival rate by sex (%):")
print((df.groupby("Sex", observed=True)["Survived"].mean() * 100).round(2))

print("\nAverage age and fare by class:")
print(df.groupby("Pclass", observed=True)[["Age", "Fare"]].mean().round(2))

# ---------- 7. NumPy vectorised calculation vs Python loop ----------
# Task: add 10% tax to 1,000,000 fares
fares = np.tile(df["Fare"].to_numpy(), 1200)[:1000000]

start = time.time()
loop_result = []
for f in fares:
    loop_result.append(f * 1.10)
loop_time = time.time() - start

start = time.time()
numpy_result = fares * 1.10
numpy_time = time.time() - start

print("\nPython loop time:", round(loop_time, 4), "seconds")
print("NumPy time      :", round(numpy_time, 4), "seconds")
print("NumPy is about", round(loop_time / numpy_time), "times faster")

# ---------- 8. Save the cleaned data ----------
df.to_csv("titanic_cleaned.csv", index=False)
print("\nCleaned data saved to titanic_cleaned.csv")
