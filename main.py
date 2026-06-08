import pandas as pd
import numpy as np

# Load the dataset
df = pd.read_csv('data/raw_data.csv')

print("=== ORIGINAL DATA ===")
print("Shape:", df.shape)

# ---- 1. Check Missing Values ----
print("\n=== MISSING VALUES ===")
print(df.isnull().sum())

# ---- 2. Fill Missing Values ----
df['age'].fillna(df['age'].median(), inplace=True)
df['embarked'].fillna(df['embarked'].mode()[0], inplace=True)
df.drop(columns=['deck'], inplace=True)  # too many missing, drop it

# ---- 3. Remove Duplicates ----
df.drop_duplicates(inplace=True)
print("\n=== AFTER REMOVING DUPLICATES ===")
print("Shape:", df.shape)

# ---- 4. Remove Outliers (Age column) ----
Q1 = df['age'].quantile(0.25)
Q3 = df['age'].quantile(0.75)
IQR = Q3 - Q1
df = df[(df['age'] >= Q1 - 1.5*IQR) & (df['age'] <= Q3 + 1.5*IQR)]

print("\n=== AFTER REMOVING OUTLIERS ===")
print("Shape:", df.shape)

# ---- 5. Save Cleaned Data ----
df.to_csv('data/cleaned_data.csv', index=False)
print("\n✅ Cleaned data saved to data/cleaned_data.csv")