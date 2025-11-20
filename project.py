import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

forestfires_df = pd.read_csv("/var/home/bantyraj/project/infoysis/forestfires.csv")



print(forestfires_df.head())

# Basic summary
print(forestfires_df.describe(include='all'))

# Set a simple style
sns.set(style='whitegrid')

# Histogram of burned area (log1p to handle many zeros and skew)
plt.figure(figsize=(6,4))
plt.hist((forestfires_df['area'] + 1).apply(lambda x: __import__('math').log(x)), bins=30, color='tab:red', edgecolor='black')
plt.xlabel('log(area + 1)')
plt.ylabel('Count')
plt.title('Distribution of Burned Area (log scale)')
plt.tight_layout()
plt.show()