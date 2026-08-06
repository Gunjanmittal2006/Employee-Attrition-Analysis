import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/HR_Employee_Attrition.csv")

print("="*50)
print("Data Loaded Successfully")
print("="*50)


# Display First 5 Rows Of The Dataset
print("\nFirst 5 Rows Of The Dataset")
print(df.head())

# Dataset Shape
print("\nShape of Dataset")
print(df.shape)

# Column Names 
print("\nColumn Names")
print(df.columns.tolist())

# Dataset Information
print("\nDataset Information")
print(df.info())

# Missing Values 
print("\nMissing Values")
print(df.isnull().sum())

# Duplicate Values
print("\nDuplicate Values")
print(df.duplicated().sum())

# Statistical Summary
print("\nStatistical Summary")
print(df.describe())

# Know Dataset Data Types 
print("\nDataset Data Types")
print(df.dtypes)

print("\nUnique Values in Attrition")
print(df["Attrition"].unique())

print("\nUnique Departments")
print(df["Department"].unique())

print("\nUnique Job Roles")
print(df["JobRole"].unique())

print("\nEmployee Attrition Count")
print(df["Attrition"].value_counts())


print("\nAttrition Percentage")
attrition_percent = (df["Attrition"].value_counts(normalize=True) * 100)
print(attrition_percent)

print("\nAverage Age")
print(df["Age"].mean())

print("\n Average Monthly Income")
print(df["MonthlyIncome"].mean())

print("\nAverage Years At Company")
print(df["YearsAtCompany"].mean())

print("\nGender Distribution")
print(df["Gender"].value_counts())

print("\nDepartment Distribution")
print(df["Department"].value_counts())

print("\nJob Role Distribution")
print(df["JobRole"].value_counts())

# Matplotlib and Seaborn Visualizations
# 1st Graph : Employee Attrition Count
plt.figure(figsize=(6,4))

sns.countplot(data=df, x="Attrition")

plt.title("Employee Attrition Count")
plt.xlabel("Attrition")
plt.ylabel("Number of Employees")

plt.show()

# 2nd Graph : Department Distribution

plt.figure(figsize=(8,5))

sns.countplot(data=df, x="Department")

plt.title("Department Distribution")
plt.xlabel("Department")
plt.ylabel("Number of Employees")

plt.show()

# 3rd Graph : Department-wise Attrition
plt.figure(figsize=(8,5))

sns.countplot(data=df , x = "Department" , hue = "Attrition")

plt.title("Department-Wise Employee Attrition")
plt.xlabel("Department")
plt.ylabel("Number of Employees")

plt.show()

# 4th Graph : Job Role-wise Attrition
plt.figure(figsize=(14,6))

sns.countplot(data=df, x="JobRole", hue="Attrition")

plt.title("Job Role-wise Employee Attrition")
plt.xlabel("Job Role")
plt.ylabel("Number of Employees")

plt.xticks(rotation=45)
plt.show()

# 5th Graph: Gender-wise Attrition
plt.figure(figsize=(6,4))

sns.countplot(data=df, x="Gender", hue="Attrition")

plt.title("Gender-wise Employee Attrition")
plt.xlabel("Gender")
plt.ylabel("Number of Employees")

plt.show()

# 6th Graph: Age Distribution of Employees
plt.figure(figsize=(8,5))

sns.histplot(df["Age"], bins=15, kde=True)

plt.title("Age Distribution of Employees")
plt.xlabel("Age")
plt.ylabel("Count")

plt.show()

# 7th Graph : Monthly Income Distribution of Employees
plt.figure(figsize=(8,5))

sns.boxplot(data=df, x="Attrition", y="MonthlyIncome")

plt.title("Monthly Income vs Attrition")
plt.xlabel("Attrition")
plt.ylabel("Monthly Income")

plt.show()

# 8th Graph: Job Satisfaction vs Attrition
plt.figure(figsize=(8,5))

sns.countplot(data=df, x="JobSatisfaction", hue="Attrition")

plt.title("Job Satisfaction vs Attrition")
plt.xlabel("Job Satisfaction")
plt.ylabel("Number of Employees")

plt.show()

# 9th Graph : Overtime vs Attrition
plt.figure(figsize=(6,4))

sns.countplot(data=df, x="OverTime", hue="Attrition")

plt.title("OverTime vs Attrition")
plt.xlabel("OverTime")
plt.ylabel("Number of Employees")

plt.show()

# 10th Graph : Marital Status vs Attrition
plt.figure(figsize=(7,5))

sns.countplot(data=df, x="MaritalStatus", hue="Attrition")

plt.title("Marital Status vs Attrition")
plt.xlabel("Marital Status")
plt.ylabel("Number of Employees")

plt.show()

# 11th Graph : Education Field vs Attrition
plt.figure(figsize=(12,5))

sns.countplot(data=df, x="EducationField", hue="Attrition")

plt.title("Education Field vs Attrition")
plt.xlabel("Education Field")
plt.ylabel("Number of Employees")

plt.xticks(rotation=30)

plt.show()

# 12th Graph : Correlation Heatmap
plt.figure(figsize=(16,10))

numeric_df = df.select_dtypes(include=["int64", "float64"])

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Heatmap")

plt.show()