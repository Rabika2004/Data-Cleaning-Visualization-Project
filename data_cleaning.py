import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('student_data.csv')

# Handle missing values
df['Score'] = df['Score'].fillna(df['Score'].mean())

# Remove duplicates
df = df.drop_duplicates()

print(df.head())

# Visualization
df['Gender'].value_counts().plot(kind='bar')
plt.title('Gender Distribution')
plt.savefig('gender_distribution.png')
plt.show()
