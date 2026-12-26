# Practical 26: Min-Max Scaling and Standardization
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

data = pd.DataFrame({"Age": [18, 22, 25, 30, 40],
                     "Salary": [15000, 25000, 32000, 50000, 80000]})

minmax = pd.DataFrame(MinMaxScaler().fit_transform(data), columns=data.columns)
standard = pd.DataFrame(StandardScaler().fit_transform(data), columns=data.columns)

print("Original data:\n", data)
print("\nMin-Max Scaled (0 to 1):\n", minmax.round(3))
print("\nStandardized (mean 0, std 1):\n", standard.round(3))
