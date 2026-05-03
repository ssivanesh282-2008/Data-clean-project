import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------
# 1. LOAD DATA
# ----------------------------
df = pd.read_csv("data.csv")

print("========== ORIGINAL DATA ==========")
print(df)
print("\nMissing Values:\n", df.isnull().sum())

# ----------------------------
# 2. DATA CLEANING
# ----------------------------

# Remove duplicates
df = df.drop_duplicates()

# Handle missing values
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Salary'] = df['Salary'].fillna(df['Salary'].mean())

# Convert datatype
df['Age'] = df['Age'].astype(int)

print("\n========== CLEANED DATA ==========")
print(df)

# ----------------------------
# 3. OUTLIER DETECTION & REMOVAL (IQR METHOD)
# ----------------------------

Q1 = df['Salary'].quantile(0.25)
Q3 = df['Salary'].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

df = df[(df['Salary'] >= lower_bound) & (df['Salary'] <= upper_bound)]

print("\n========== AFTER OUTLIER REMOVAL ==========")
print(df)

# ----------------------------
# 4. DATA ANALYSIS
# ----------------------------

avg_salary = df.groupby("Department")["Salary"].mean()

print("\n========== ANALYSIS ==========")
print("Average Salary by Department:\n", avg_salary)

# ----------------------------
# 5. VISUALIZATION
# ----------------------------

# Bar Chart
plt.figure()
avg_salary.plot(kind='bar', color='skyblue')
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Salary")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.show()

# Histogram
plt.figure()
sns.histplot(df['Salary'], bins=5, kde=True)
plt.title("Salary Distribution")
plt.tight_layout()
plt.savefig("histogram.png")
plt.show()

# Boxplot
plt.figure()
sns.boxplot(x=df['Salary'])
plt.title("Salary Boxplot")
plt.tight_layout()
plt.savefig("boxplot.png")
plt.show()

print("\n✅ Project Completed Successfully!")