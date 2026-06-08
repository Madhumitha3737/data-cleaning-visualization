import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned data
df = pd.read_csv('data/cleaned_data.csv')

# ---- 1. Survival Count (Bar Chart) ----
plt.figure(figsize=(6,4))
df['survived'].value_counts().plot(kind='bar', color=['red','green'])
plt.title('Survival Count')
plt.xlabel('0 = Did Not Survive, 1 = Survived')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('output/survival_count.png')
plt.show()
print("✅ Chart 1 saved")

# ---- 2. Age Distribution (Histogram) ----
plt.figure(figsize=(6,4))
sns.histplot(df['age'], kde=True, color='blue')
plt.title('Age Distribution')
plt.xlabel('Age')
plt.tight_layout()
plt.savefig('output/age_distribution.png')
plt.show()
print("✅ Chart 2 saved")

# ---- 3. Survival by Gender (Count Plot) ----
plt.figure(figsize=(6,4))
sns.countplot(x='sex', hue='survived', data=df, palette='Set1')
plt.title('Survival by Gender')
plt.tight_layout()
plt.savefig('output/survival_by_gender.png')
plt.show()
print("✅ Chart 3 saved")

# ---- 4. Correlation Heatmap ----
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.savefig('output/heatmap.png')
plt.show()
print("✅ Chart 4 saved")

print("\n🎉 All charts saved to output/ folder!")