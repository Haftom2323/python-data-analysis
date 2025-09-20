import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
import os

# Create output directory for saving plots
os.makedirs('plots', exist_ok=True)

# Set the style for better-looking plots
sns.set(style="whitegrid")

# Load the Iris dataset
print("Loading Iris dataset...")
iris = load_iris()
iris_df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
iris_df['species'] = iris.target_names[iris.target]

# Display basic information about the dataset
print("\n=== Dataset Information ===")
print(iris_df.info())

# Display the first few rows
print("\n=== First 5 Rows ===")
print(iris_df.head())

# Check for missing values
print("\n=== Missing Values ===")
print(iris_df.isnull().sum())

# Basic statistics
print("\n=== Basic Statistics ===")
print(iris_df.describe())

# Group by species and calculate mean for each feature
print("\n=== Mean Values by Species ===")
print(iris_df.groupby('species').mean())

# ===================================
# Data Visualization
# ===================================
print("\nGenerating visualizations...")

# 1. Line Chart - Petal Length Trend by Species
plt.figure(figsize=(12, 6))
for species in iris_df['species'].unique():
    species_data = iris_df[iris_df['species'] == species]
    plt.plot(species_data.index, species_data['petal length (cm)'], 
             label=f'Petal Length - {species}')
plt.title('Trend of Petal Length by Species')
plt.xlabel('Sample Index')
plt.ylabel('Petal Length (cm)')
plt.legend()
plt.tight_layout()
plt.savefig('plots/line_plot_petal_length.png')
plt.close()

# 2. Bar Chart - Average Sepal Length by Species
plt.figure(figsize=(10, 6))
avg_sepal_length = iris_df.groupby('species')['sepal length (cm)'].mean()
avg_sepal_length.plot(kind='bar', color=['skyblue', 'lightgreen', 'salmon'])
plt.title('Average Sepal Length by Species')
plt.xlabel('Species')
plt.ylabel('Average Sepal Length (cm)')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('plots/bar_plot_sepal_length.png')
plt.close()

# 3. Histogram - Distribution of Petal Width
plt.figure(figsize=(10, 6))
sns.histplot(data=iris_df, x='petal width (cm)', hue='species', 
             element='step', kde=True, palette='viridis')
plt.title('Distribution of Petal Width by Species')
plt.xlabel('Petal Width (cm)')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig('plots/histogram_petal_width.png')
plt.close()

# 4. Scatter Plot - Sepal Length vs Petal Length
plt.figure(figsize=(10, 6))
sns.scatterplot(data=iris_df, x='sepal length (cm)', y='petal length (cm)', 
                hue='species', style='species', s=100, palette='deep')
plt.title('Sepal Length vs Petal Length')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Petal Length (cm)')
plt.legend(title='Species')
plt.tight_layout()
plt.savefig('plots/scatter_plot_sepal_vs_petal.png')
plt.close()

# 5. Additional: Pairplot for all numerical features
plt.figure(figsize=(12, 8))
sns.pairplot(iris_df, hue='species', palette='deep', markers=['o', 's', 'D'])
plt.suptitle('Pairplot of Iris Dataset Features', y=1.02)
plt.tight_layout()
plt.savefig('plots/pairplot_all_features.png')
plt.close()

print("\nVisualizations have been saved to the 'plots' directory.")
print("\n=== Analysis Complete ===")
