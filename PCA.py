import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
from sklearn.preprocessing import StandardScaler 
from sklearn.decomposition import PCA 
url = "https://media.geeksforgeeks.org/wp-content/uploads/Wine.csv" 
df = pd.read_csv(url) 
df.head() 
print("Shape of dataset:", df.shape) 
print("\nColumns:") 
print(df.columns) 
print("\nFirst 5 rows:") 
display(df.head()) 
X = df.drop("Customer_Segment", axis=1) 
y = df["Customer_Segment"] 
print("Features shape:", X.shape) 
print("Target shape:", y.shape) 
print("Missing values in each column:") 
print(X.isnull().sum()) 
scaler = StandardScaler() 
X_scaled = scaler.fit_transform(X) 
print("Standardized data:") 
display(pd.DataFrame(X_scaled, columns=X.columns).head()) 
pca = PCA(n_components=2) 
X_pca = pca.fit_transform(X_scaled) 
print("Original dimensions:", X.shape[1]) 
print("Reduced dimensions:", X_pca.shape[1]) 
pca_df = pd.DataFrame( 
X_pca, 
columns=["Principal Component 1", "Principal Component 2"] 
) 
pca_df["Customer_Segment"] = y.values 
display(pca_df.head()) 
print("Explained variance ratio:") 
print(pca.explained_variance_ratio_) 
print("\nTotal variance explained by 2 components:", 
pca.explained_variance_ratio_.sum()) 
components = pd.DataFrame( 
pca.components_, 
columns=X.columns, 
index=["PC1", "PC2"] 
) 
display(components) 
plt.figure(figsize=(9, 6)) 
for segment in sorted(pca_df["Customer_Segment"].unique()): 
data = pca_df[pca_df["Customer_Segment"] == segment] 
plt.scatter( 
data["Principal Component 1"], 
data["Principal Component 2"], 
label=f"Segment {segment}" 
) 
plt.xlabel("Principal Component 1") 
plt.ylabel("Principal Component 2") 
plt.title("PCA of Wine Dataset") 
plt.legend() 
plt.grid(True) 
plt.show() 
print("PCA Result") 
print("-" * 40) 
print(f"Original number of features: {X.shape[1]}") 
print(f"Reduced number of features: {X_pca.shape[1]}") 
print(f"\nPC1 variance: {pca.explained_variance_ratio_[0]:.2%}") 
print(f"PC2 variance: {pca.explained_variance_ratio_[1]:.2%}") 
print(f"Total variance retained: {pca.explained_variance_ratio_.sum():.2%}") 
print("\nConclusion:") 
print("PCA reduced the 13-dimensional wine data to 2 principal components.") 
print("The scatter plot can be used to inspect the separation of wine segments.")
