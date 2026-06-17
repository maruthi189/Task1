import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("age_data.csv")
plt.hist(data["Age"], bins=5, edgecolor='black')


plt.xlabel("Age")
plt.ylabel("Frequency")
plt.title("Age Distribution")

plt.show()