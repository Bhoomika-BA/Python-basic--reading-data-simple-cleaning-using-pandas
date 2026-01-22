import pandas as pd
import numpy as np

# STEP 1: Read dataset (CSV must be in same folder)
data = pd.read_csv("titanic.csv")

# STEP 2: Understand dataset
print("DATASET INFO:")
print(data.info())

print("\nMISSING VALUES BEFORE CLEANING:")
print(data.isnull().sum())

# STEP 3: Handle missing values
data['Age'] = data['Age'].fillna(data['Age'].mean())
data['Embarked'] = data['Embarked'].fillna(data['Embarked'].mode()[0])

# STEP 4: Drop irrelevant column
if 'Cabin' in data.columns:
    data = data.drop(columns=['Cabin'])

# STEP 5: Remove duplicate rows
print("\nSHAPE BEFORE DUPLICATES REMOVAL:", data.shape)
data = data.drop_duplicates()
print("SHAPE AFTER DUPLICATES REMOVAL:", data.shape)

# STEP 6: Datatype conversion
data['Survived'] = data['Survived'].astype(int)

# STEP 7: Create new column (Age Category)
def age_category(age):
    if age < 18:
        return "Child"
    elif age < 60:
        return "Adult"
    else:
        return "Senior"

data['Age_Category'] = data['Age'].apply(age_category)

# STEP 8: Final check
print("\nMISSING VALUES AFTER CLEANING:")
print(data.isnull().sum())

print("\nFIRST 5 ROWS OF CLEANED DATA:")
print(data.head())

# STEP 9: Save cleaned dataset
data.to_csv("cleaned_data.csv", index=False)

print("\nSUCCESS ✅")
print("Cleaned file saved as cleaned_data.csv")
